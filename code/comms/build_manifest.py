#!/usr/bin/env python3
"""build_manifest.py — (re)build manifest.json for a comms directory.

Scans a directory for message envelopes (*.json other than manifest.json),
reads each envelope, recomputes the SHA-256 of its body file from disk, and
writes manifest.json: {generated_utc, count, messages:[{id, file, body_file,
body_sha256, body_hash_verified, from, to, type, priority, status,
created_utc, references, example}]}. Entries are sorted by id. A body whose
bytes no longer match its envelope hash is flagged body_hash_verified=false
— the manifest never silently "fixes" a hash; a mismatch is evidence.

Usage:
  python3 build_manifest.py DIRECTORY [--out MANIFEST.json]

Exit code 0 on success, 1 if any envelope fails to parse.
"""
import argparse, hashlib, json, os, sys
from datetime import datetime, timezone


def build(directory):
    entries, bad = [], []
    for name in sorted(os.listdir(directory)):
        if not name.endswith(".json") or name == "manifest.json":
            continue
        p = os.path.join(directory, name)
        try:
            env = json.load(open(p))
        except Exception as e:
            bad.append(f"{name}: {e}")
            continue
        if "id" not in env or "body_file" not in env:
            continue  # not a message envelope (e.g. a schema or ledger)
        body = os.path.join(directory, env["body_file"])
        actual = None
        if os.path.exists(body):
            actual = hashlib.sha256(open(body, "rb").read()).hexdigest()
        entries.append({
            "id": env["id"], "file": name, "body_file": env["body_file"],
            "body_sha256": env.get("body_sha256"),
            "body_hash_verified": actual == env.get("body_sha256"),
            "from": env.get("from"), "to": env.get("to"),
            "type": env.get("type"), "priority": env.get("priority"),
            "status": env.get("status"), "created_utc": env.get("created_utc"),
            "references": env.get("references", []),
            "example": env.get("example", False),
        })
    entries.sort(key=lambda e: e["id"])
    return {"generated_utc": datetime.now(timezone.utc).strftime(
                "%Y-%m-%dT%H:%M:%SZ"),
            "count": len(entries), "messages": entries}, bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("directory", help="comms directory to scan")
    ap.add_argument("--out", default=None,
                    help="manifest path (default: DIRECTORY/manifest.json)")
    a = ap.parse_args()
    manifest, bad = build(a.directory)
    if bad:
        for b in bad:
            print("UNPARSEABLE:", b)
        return 1
    out = a.out or os.path.join(a.directory, "manifest.json")
    json.dump(manifest, open(out, "w"), indent=2)
    print(f"manifest: {manifest['count']} messages -> {out}")
    for e in manifest["messages"]:
        if not e["body_hash_verified"]:
            print(f"WARNING hash mismatch: {e['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
