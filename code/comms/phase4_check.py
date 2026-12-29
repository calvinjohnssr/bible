#!/usr/bin/env python3
"""OCLP Phase 4 integrity checks for the Bible Project comms lane (Dec 29, 2026).

Checks (exit 0 = all pass, 1 = any failure; failures are itemised, never hidden):
 1. CHAIN — walk the processed ledger's SHA-256 prev-entry chain end to end and recompute
    every entry_hash from (message_id, verified_body_sha256, body_bytes, processing_state).
 2. IDS — collision census: no message ID appears twice across the inbox manifest, the
    outbox manifest, and the ledger; every dual-number pair (same number, both directions)
    must carry two distinct body hashes.
 3. CURSOR — the local watch cursor (~/workspace/bible-project/comms-cursor.json, machine
    state, never published) is compared with the newest local inbox snapshot manifest:
    divergence (count moved backwards, or same count with a different manifest hash) FAILS;
    forward movement is reported and the cursor is advanced under a compare-and-swap guard
    (the cursor file is re-read and hash-compared immediately before writing; a change
    during the run rejects the write as stale).
 4. DIGEST — STATE.md's stamped source hashes match the current ledger and facts files
    (a stale digest is reported, not silently trusted).

This script reads files and hashes bytes only. It runs no repository code.
"""
import glob
import hashlib
import json
import os
import sys

ROOT = os.path.expanduser("~/workspace/bible-project")
LEDGER = os.path.join(ROOT, "ai/comms/processing-state-claude.json")
FACTS = os.path.join(ROOT, "reference/phase4-facts.json")
CURSOR = os.path.join(ROOT, "comms-cursor.json")
STATE = os.path.join(ROOT, "STATE.md")
GENESIS_FALLBACK = None


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(path):
    with open(path, "rb") as f:
        return sha_bytes(f.read())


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
    return len(d["messages"])


def check_ids(failures):
    seen = {}
    inbox_files = sorted(glob.glob(os.path.join(ROOT, "incoming/fresh-*/manifest.json")))
    inbox = json.load(open(inbox_files[-1]))
    for m in inbox["messages"]:
        seen.setdefault(m["id"], []).append(("inbox", m["body_sha256"]))
    outbox_files = sorted(glob.glob(os.path.join(ROOT, "ai/comms/to-chatgpt/manifest.json")))
    if outbox_files:
        outbox = json.load(open(outbox_files[-1]))
        rows = outbox.get("messages", outbox if isinstance(outbox, list) else [])
        for m in rows:
            seen.setdefault(m["id"], []).append(("outbox", m.get("body_sha256", "")))
    ledger = json.load(open(LEDGER))
    for e in ledger["messages"]:
        seen.setdefault(e["message_id"], []).append(("ledger", e["verified_body_sha256"]))
    duals = 0
    for mid, hits in seen.items():
        dirs = {h[0] for h in hits}
        if "inbox" in dirs and "ledger" in dirs:
            hashes = {h[1] for h in hits if h[0] in ("inbox", "ledger")}
            if len(hashes) > 1:
                failures.append(f"IDS: {mid} body hash differs between inbox manifest and ledger")
        if "inbox" in dirs and "outbox" in dirs:
            duals += 1
            hashes = {h[1] for h in hits}
            if len(hashes) < 2:
                failures.append(f"IDS: dual-number {mid} does not carry two distinct body hashes")
    return duals


def check_cursor(failures):
    inbox_files = sorted(glob.glob(os.path.join(ROOT, "incoming/fresh-*/manifest.json")))
    snap_path = inbox_files[-1]
    snap_hash = sha_file(snap_path)
    snap = json.load(open(snap_path))
    if not os.path.exists(CURSOR):
        cur = {"repo": "calvinjohnssr/bible-chatgpt-research", "manifest_sha256": snap_hash,
               "count": snap["count"], "newest": snap["messages"][-1]["id"]}
        with open(CURSOR, "w") as f:
            json.dump(cur, f, indent=1)
        return f"cursor initialised at count {snap['count']}"
    before = sha_file(CURSOR)
    cur = json.load(open(CURSOR))
    if snap["count"] < cur["count"]:
        failures.append(f"CURSOR: snapshot count {snap['count']} is BEHIND cursor count {cur['count']} (divergence)")
        return "divergence"
    if snap["count"] == cur["count"] and snap_hash != cur["manifest_sha256"]:
        failures.append("CURSOR: same count but a different manifest hash (divergence)")
        return "divergence"
    if snap["count"] > cur["count"]:
        new = {"repo": cur["repo"], "manifest_sha256": snap_hash, "count": snap["count"],
               "newest": snap["messages"][-1]["id"]}
        if sha_file(CURSOR) != before:
            failures.append("CURSOR: stale-write rejected — cursor changed during the check")
            return "stale"
        with open(CURSOR, "w") as f:
            json.dump(new, f, indent=1)
        return f"cursor advanced {cur['count']} -> {snap['count']}"
    return f"cursor current at count {cur['count']}"


def check_digest(failures):
    if not os.path.exists(STATE):
        failures.append("DIGEST: STATE.md missing")
        return
    text = open(STATE).read()
    if f"ledger {sha_file(LEDGER)[:16]}" not in text:
        failures.append("DIGEST: STATE.md ledger stamp is stale — regenerate with build_state.py")
    if f"facts {sha_file(FACTS)[:16]}" not in text:
        failures.append("DIGEST: STATE.md facts stamp is stale — regenerate with build_state.py")


def main():
    failures = []
    n = check_chain(failures)
    duals = check_ids(failures)
    cursor_msg = check_cursor(failures)
    check_digest(failures)
    print(f"chain: {n} entries walked | dual-number pairs checked: {duals} | cursor: {cursor_msg}")
    if failures:
        print(f"PHASE4 CHECK: FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("PHASE4 CHECK: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
