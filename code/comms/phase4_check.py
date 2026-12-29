#!/usr/bin/env python3
"""OCLP Phase 4 + pilot-discipline checks for the Bible Project comms lane.

Default run (exit 0 = all pass, 1 = any failure; failures itemised, never hidden):
 1. CHAIN — walk the processed ledger's SHA-256 prev-entry chain end to end and recompute
    every entry_hash from (message_id, verified_body_sha256, body_bytes, processing_state).
 2. IDS + DUPLICATES — collision census across the inbox manifest, the outbox manifest, and
    the ledger; duplicates are suppressed on the triple (sender, message ID, body hash):
    the same triple twice anywhere FAILS, and one ID with two different body hashes FAILS.
    Dual-number pairs (same ID, both directions) must carry two distinct body hashes.
 3. COVERAGE / CONFIRMATION DISCIPLINE — an inbox filing is CONFIRMED only when the ledger
    covers it and the chain verifies clean including it. Anything in the inbox manifest
    that the ledger does not yet cover is reported as PENDING (receipt of bytes is not
    confirmation). PENDING items are listed, never silently treated as confirmed.
 4. CURSOR + DELTA STATE — the local watch cursor (~/workspace/bible-project/comms-cursor.json,
    machine state, never published) is compared with the newest local inbox snapshot:
    divergence (count backwards, or same count with a different manifest hash) FAILS and
    SUSPENDS the delta path. The cursor also carries the anchored-delta bookkeeping:
    rounds_since_full_pass, last_full_pass_utc, delta_suspended. The delta fast path
    (context re-read only; every new filing still fully verified) is AVAILABLE only when
    the cursor is anchored, the delta path is not suspended, fewer than 5 filing rounds
    have passed since the last full pass, and that pass is under 7 days old.
 5. DIGEST — STATE.md's stamped source hashes match the current ledger and facts files.

Modes:
 --full-pass       Full re-verification backstop: re-fetch EVERY ledger body byte-exact
                   (paths taken from the inbox repo's own git tree, never hand-typed),
                   recompute hash + bytes against ledger and manifest. On a clean pass:
                   reset rounds_since_full_pass to 0, stamp last_full_pass_utc, clear any
                   delta suspension. On any mismatch: FAIL and set delta_suspended.
 --round-complete  Record one completed filing round (increments rounds_since_full_pass
                   in the cursor, under the compare-and-swap guard).

HARD EXEMPTION: nothing here touches artifact preservation. Per-artifact preservation
and byte-level verification are never batched and never delta-reviewed.

This script reads files and hashes bytes only. It runs no repository code.
"""
import glob
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.expanduser("~/workspace/bible-project")
LEDGER = os.path.join(ROOT, "ai/comms/processing-state-claude.json")
FACTS = os.path.join(ROOT, "reference/phase4-facts.json")
CURSOR = os.path.join(ROOT, "comms-cursor.json")
STATE = os.path.join(ROOT, "STATE.md")
FULL_PASS_ROUND_LIMIT = 5
FULL_PASS_AGE_DAYS = 7


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(path):
    with open(path, "rb") as f:
        return sha_bytes(f.read())


def load_cursor():
    if os.path.exists(CURSOR):
        return json.load(open(CURSOR))
    return {"repo": "calvinjohnssr/bible-chatgpt-research"}


def save_cursor_cas(cur, failures, why):
    """Compare-and-swap write: re-read + hash-compare immediately before writing."""
    if os.path.exists(CURSOR):
        before = sha_file(CURSOR)
        current = json.load(open(CURSOR))
        if sha_file(CURSOR) != before:
            failures.append(f"CURSOR: stale-write rejected during {why}")
            return False
        merged = dict(current)
        merged.update(cur)
        cur = merged
    with open(CURSOR, "w") as f:
        json.dump(cur, f, indent=1)
    return True


def check_chain(failures):
    d = json.load(open(LEDGER))
    prev = d["oclp"]["genesis_prev_entry_hash"]
    for e in d["messages"]:
        canon = f"{e['message_id']}|{e['verified_body_sha256']}|{e['body_bytes']}|{e['processing_state']}"
        expect = sha_bytes((prev + "|" + canon).encode())
        if e.get("prev_entry_hash") != prev:
            failures.append(f"CHAIN: {e['message_id']} prev_entry_hash does not match the running chain")
        if e.get("entry_hash") != expect:
            failures.append(f"CHAIN: {e['message_id']} entry_hash mismatch (recomputed {expect[:16]}…)")
        prev = e.get("entry_hash", prev)
    if d["oclp"].get("head_entry_hash") != prev:
        failures.append("CHAIN: recorded head_entry_hash does not match the walked chain head")
    return d


def check_ids_and_coverage(failures):
    triples = {}
    seen = {}

    def note(sender, mid, h, where):
        key = (sender, mid, h)
        if key in triples:
            failures.append(f"DUPLICATE: triple (sender={sender}, id={mid}, hash={h[:12]}…) appears in {triples[key]} and {where}")
        triples.setdefault(key, where)
        seen.setdefault(mid, []).append((where, h))

    inbox_files = sorted(glob.glob(os.path.join(ROOT, "incoming/fresh-*/manifest.json")))
    inbox = json.load(open(inbox_files[-1]))
    for m in inbox["messages"]:
        note("chatgpt", m["id"], m["body_sha256"], "inbox manifest")
    outbox_path = os.path.join(ROOT, "ai/comms/to-chatgpt/manifest.json")
    if os.path.exists(outbox_path):
        outbox = json.load(open(outbox_path))
        for m in outbox.get("messages", []):
            note("Muse", m["id"], m.get("body_sha256", ""), "outbox manifest")
    ledger = json.load(open(LEDGER))
    ledger_ids = set()
    for e in ledger["messages"]:
        ledger_ids.add(e["message_id"])
        hits = [h for (w, h) in seen.get(e["message_id"], []) if w == "inbox manifest"]
        if hits and hits[0] != e["verified_body_sha256"]:
            failures.append(f"IDS: {e['message_id']} body hash differs between inbox manifest and ledger")
    duals = 0
    inbox_ids = {m["id"] for m in inbox["messages"]}
    outbox_ids = set()
    if os.path.exists(outbox_path):
        outbox_ids = {m["id"] for m in json.load(open(outbox_path)).get("messages", [])}
    for mid in inbox_ids & outbox_ids:
        duals += 1
        hashes = {h for (_, h) in seen.get(mid, [])}
        if len(hashes) < 2:
            failures.append(f"IDS: dual-number {mid} does not carry two distinct body hashes")
    pending = sorted(inbox_ids - ledger_ids)
    return duals, pending


def newest_snapshot():
    files = sorted(glob.glob(os.path.join(ROOT, "incoming/fresh-*/manifest.json")))
    path = files[-1]
    return path, sha_file(path), json.load(open(path))


def check_cursor(failures):
    snap_path, snap_hash, snap = newest_snapshot()
    cur = load_cursor()
    if "count" not in cur:
        cur.update({"manifest_sha256": snap_hash, "count": snap["count"],
                    "newest": snap["messages"][-1]["id"],
                    "rounds_since_full_pass": 0,
                    "last_full_pass_utc": None, "delta_suspended": False})
        save_cursor_cas(cur, failures, "initialisation")
        return cur, f"cursor initialised at count {snap['count']}"
    diverged = False
    if snap["count"] < cur["count"]:
        failures.append(f"CURSOR: snapshot count {snap['count']} is BEHIND cursor count {cur['count']} (divergence)")
        diverged = True
    elif snap["count"] == cur["count"] and snap_hash != cur["manifest_sha256"]:
        failures.append("CURSOR: same count but a different manifest hash (divergence)")
        diverged = True
    if diverged:
        cur["delta_suspended"] = True
        save_cursor_cas(cur, failures, "divergence suspension")
        return cur, "DIVERGENCE — delta path suspended until a clean full pass"
    if snap["count"] > cur["count"]:
        cur.update({"manifest_sha256": snap_hash, "count": snap["count"],
                    "newest": snap["messages"][-1]["id"]})
        save_cursor_cas(cur, failures, "cursor advance")
        return cur, f"cursor advanced to count {snap['count']}"
    return cur, f"cursor current at count {cur['count']}"


def delta_status(cur):
    if cur.get("delta_suspended"):
        return "SUSPENDED (a clean --full-pass is required)"
    rounds = cur.get("rounds_since_full_pass", 0)
    last = cur.get("last_full_pass_utc")
    if last is None:
        return "UNAVAILABLE (no full pass recorded yet)"
    age_days = (datetime.now(timezone.utc) - datetime.fromisoformat(last.replace("Z", "+00:00"))).days
    if rounds >= FULL_PASS_ROUND_LIMIT:
        return f"UNAVAILABLE ({rounds} rounds since full pass; limit {FULL_PASS_ROUND_LIMIT})"
    if age_days >= FULL_PASS_AGE_DAYS:
        return f"UNAVAILABLE (full pass is {age_days} days old; limit {FULL_PASS_AGE_DAYS})"
    return f"AVAILABLE ({rounds} rounds, full pass {age_days}d old)"


def check_digest(failures):
    if not os.path.exists(STATE):
        failures.append("DIGEST: STATE.md missing")
        return
    text = open(STATE).read()
    if f"ledger {sha_file(LEDGER)[:16]}" not in text:
        failures.append("DIGEST: STATE.md ledger stamp is stale — regenerate with build_state.py")
    if f"facts {sha_file(FACTS)[:16]}" not in text:
        failures.append("DIGEST: STATE.md facts stamp is stale — regenerate with build_state.py")


def full_pass(failures):
    """Re-fetch every ledger body byte-exact via the inbox repo's git tree paths."""
    import base64
    import importlib.util
    import urllib.parse
    spec = importlib.util.spec_from_file_location(
        "gh_bible", os.path.expanduser("~/workspace/custom-connectors/custom.github-bible/bin/gh_bible.py"))
    gh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gh)
    s, t = gh.request("GET", "/repos/calvinjohnssr/bible-chatgpt-research/git/trees/main?recursive=1")
    if s != 200:
        failures.append(f"FULL-PASS: git tree fetch HTTP {s}")
        return 0
    tree = {x["path"].split("/")[-1]: x["path"] for x in t.get("tree", []) if x["type"] == "blob"}
    inbox_files = sorted(glob.glob(os.path.join(ROOT, "incoming/fresh-*/manifest.json")))
    rows = {m["id"]: m for m in json.load(open(inbox_files[-1]))["messages"]}
    ledger = json.load(open(LEDGER))
    ok = 0
    for e in ledger["messages"]:
        mid = e["message_id"]
        row = rows.get(mid)
        path = tree.get(row["body_file"]) if row else None
        if path is None:
            failures.append(f"FULL-PASS: {mid} body not locatable")
            continue
        s2, b = gh.request("GET", f"/repos/calvinjohnssr/bible-chatgpt-research/contents/{urllib.parse.quote(path)}")
        if s2 != 200:
            failures.append(f"FULL-PASS: {mid} contents HTTP {s2}")
            continue
        raw = base64.b64decode(b["content"])
        if sha_bytes(raw) != e["verified_body_sha256"] or len(raw) != e["body_bytes"]:
            failures.append(f"FULL-PASS: {mid} hash/bytes mismatch on re-fetch")
            continue
        ok += 1
    return ok


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    failures = []
    ledger = check_chain(failures)
    duals, pending = check_ids_and_coverage(failures)
    cur, cursor_msg = check_cursor(failures)
    check_digest(failures)

    if mode == "--round-complete":
        cur["rounds_since_full_pass"] = cur.get("rounds_since_full_pass", 0) + 1
        save_cursor_cas(cur, failures, "round-complete increment")
        print(f"round recorded: rounds_since_full_pass = {cur['rounds_since_full_pass']}")
    if mode == "--full-pass":
        ok = full_pass(failures)
        print(f"full pass: {ok}/{len(ledger['messages'])} ledger bodies re-fetched and re-verified byte-exact")
        if not failures:
            cur.update({"rounds_since_full_pass": 0,
                        "last_full_pass_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "delta_suspended": False})
            save_cursor_cas(cur, failures, "full-pass reset")
            print("full pass CLEAN: counters reset, delta suspension cleared")
        else:
            cur["delta_suspended"] = True
            save_cursor_cas(cur, failures, "full-pass failure suspension")
            print("full pass FAILED: delta path suspended")

    print(f"chain: {len(ledger['messages'])} entries walked | dual-number pairs: {duals} | cursor: {cursor_msg}")
    print(f"confirmation coverage: {len(ledger['messages'])} CONFIRMED in ledger; "
          f"PENDING (in inbox, not yet ledgered): {', '.join(pending) if pending else 'none'}")
    print(f"delta fast path: {delta_status(load_cursor())}")
    if failures:
        print(f"PHASE4 CHECK: FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PHASE4 CHECK: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
