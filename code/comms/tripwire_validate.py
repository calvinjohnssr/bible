#!/usr/bin/env python3
"""Tripwire validation for the Bible Project comms record (Dec 29, 2026).

Runs on a plain checkout of the operative repo (locally: the site/ tree; in GitHub
Actions: the repository root). It is a TRIPWIRE ONLY: it gates nothing, protects no
branch, and wakes nobody. A red run is a signal for the lane to investigate at its
next working pass; a green run is reported-only evidence, never a substitute for
the lane's own verification.

Checks:
 1. The processed ledger's SHA-256 prev-entry chain (ai/comms/processing-state-claude.json)
    recomputes end to end: every entry_hash, the recorded genesis, and the head.
 2. Every sealed outbox envelope (ai/comms/to-chatgpt/BP-MSG-*.json, examples
    excluded): its body file must hash to the envelope's stated body_sha256
    (integrity — hard check, no exceptions), and schema conformance is checked
    with the project's own validator (code/comms/validate_message.py).
    Conformance failures are a hard failure ONLY for envelopes outside the
    recorded historical baseline (KNOWN_NONCONFORMING below): the sealed
    pre-conformance envelopes are immutable, their defects are the filed
    census (Cross-Walk 040 §10; message 070 for 064), and a tripwire that is
    red forever on recorded history would be ignored. Any NEW nonconforming
    envelope turns the tripwire red.

Exit 0 = all pass; 1 = any failure (itemised). Standard library only.
"""
import glob
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LEDGER = os.path.join(ROOT, "ai", "comms", "processing-state-claude.json")
OUTBOX = os.path.join(ROOT, "ai", "comms", "to-chatgpt")
VALIDATOR = os.path.join(ROOT, "code", "comms", "validate_message.py")


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main():
    failures = []
    d = json.load(open(LEDGER))
    prev = d["oclp"]["genesis_prev_entry_hash"]
    for e in d["messages"]:
        canon = f"{e['message_id']}|{e['verified_body_sha256']}|{e['body_bytes']}|{e['processing_state']}"
        expect = sha_bytes((prev + "|" + canon).encode())
        if e.get("prev_entry_hash") != prev or e.get("entry_hash") != expect:
            failures.append(f"CHAIN: {e['message_id']} does not recompute")
        prev = e.get("entry_hash", prev)
    if d["oclp"].get("head_entry_hash") != prev:
        failures.append("CHAIN: head_entry_hash mismatch")
    print(f"chain: {len(d['messages'])} entries recomputed")

    # Sealed historical envelopes whose schema nonconformance is already of
    # record (census at Cross-Walk 040 §10; 064 per message 070). Integrity is
    # still hard-checked for every one of them; only conformance is baselined.
    KNOWN_NONCONFORMING = {
        "BP-MSG-20261219-009", "BP-MSG-20261219-011", "BP-MSG-20261219-014",
        "BP-MSG-20261219-016", "BP-MSG-20261219-017", "BP-MSG-20261219-018",
        "BP-MSG-20261219-019", "BP-MSG-20261219-020", "BP-MSG-20261219-021",
        "BP-MSG-20261219-022", "BP-MSG-20261219-023", "BP-MSG-20261219-024",
        "BP-MSG-20261219-025", "BP-MSG-20261219-026", "BP-MSG-20261219-027",
        "BP-MSG-20261219-028", "BP-MSG-20261219-029", "BP-MSG-20261219-030",
        "BP-MSG-20261219-031", "BP-MSG-20261219-032", "BP-MSG-20261222-064",
    }
    checked = known = 0
    for env_path in sorted(glob.glob(os.path.join(OUTBOX, "BP-MSG-*.json"))):
        env = json.load(open(env_path))
        if env.get("example"):
            continue
        body = os.path.join(OUTBOX, env.get("body_file", ""))
        if not os.path.exists(body):
            failures.append(f"BODY: {env.get('id')} body file missing")
            continue
        h = sha_bytes(open(body, "rb").read())
        if h != env.get("body_sha256"):
            failures.append(f"BODY: {env.get('id')} body hash mismatch")
        r = subprocess.run([sys.executable, VALIDATOR, env_path],
                           capture_output=True, text=True)
        if "BODY INTEGRITY: PASS" not in r.stdout:
            failures.append(f"INTEGRITY: {env.get('id')} fails the validator's body-integrity check")
        if "SCHEMA CONFORMANCE: FAIL" in r.stdout:
            if env.get("id") in KNOWN_NONCONFORMING:
                known += 1
            else:
                failures.append(f"CONFORMANCE: {env.get('id')} is newly nonconforming (not in the recorded baseline)")
        checked += 1
    print(f"envelopes: {checked} sealed outbox messages integrity-checked; "
          f"{known} known-baseline conformance exceptions (of record)")

    if failures:
        print(f"TRIPWIRE: FAIL ({len(failures)})")
        for f in failures:
            print(" -", f)
        return 1
    print("TRIPWIRE: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
