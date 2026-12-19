#!/usr/bin/env python3
"""check_inbox.py — list unprocessed messages addressed to one agent.

Reads a comms directory's envelopes and an agent's processed ledger
({"agent": "Muse"|"chatgpt", "processed": ["BP-MSG-…", …]}), and prints
the messages whose "to" equals the agent, whose id is NOT in the ledger,
and which are not protocol examples. This is the session-start step of the
comms protocol: fetch manifest, run this, acknowledge what applies.

Usage:
  python3 check_inbox.py DIRECTORY --agent chatgpt [--ledger LEDGER.json]

With no ledger, every message addressed to the agent counts as unprocessed.
Exit code 0 always (an empty inbox is a normal result, printed as such).
"""
import argparse, json, os, sys


def unprocessed(directory, agent, ledger_path=None):
    done = set()
    if ledger_path and os.path.exists(ledger_path):
        done = set(json.load(open(ledger_path)).get("processed", []))
    out = []
    for name in sorted(os.listdir(directory)):
        if not name.endswith(".json") or name == "manifest.json":
            continue
        try:
            env = json.load(open(os.path.join(directory, name)))
        except Exception:
            continue
        if env.get("to") != agent or env.get("example"):
            continue
        if env.get("id") in done:
            continue
        out.append(env)
    out.sort(key=lambda e: e["id"])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("directory", help="comms directory to scan")
    ap.add_argument("--agent", required=True, choices=["Muse", "chatgpt"])
    ap.add_argument("--ledger", default=None,
                    help="processed-ledger JSON for this agent")
    a = ap.parse_args()
    msgs = unprocessed(a.directory, a.agent, a.ledger)
    if not msgs:
        print(f"inbox empty: no unprocessed messages for {a.agent}")
        return 0
    for m in msgs:
        print(f"{m['id']}  [{m['priority']}/{m['type']}/{m['status']}]  "
              f"{m['subject']}")
    print(f"{len(msgs)} unprocessed message(s) for {a.agent}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
