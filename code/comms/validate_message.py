#!/usr/bin/env python3
"""validate_message.py — validate one Bible Project comms message envelope.

Checks, using only the Python standard library:
  * the envelope parses as JSON and carries every required field;
  * id matches BP-MSG-YYYYMMDD-NNN; from/to/priority/type/status are in
    their enums; created_utc is ISO 8601 ending in Z;
  * body_sha256 equals the SHA-256 of the body file's exact bytes;
  * the id does not already appear in the directory manifest under a
    different file (duplicate-processing prevention).

Usage:
  python3 validate_message.py MESSAGE.json [--manifest MANIFEST.json]

Exit code 0 = valid, 1 = invalid (reasons printed, one per line).
"""
import argparse, hashlib, json, os, re, sys

ID_RE = re.compile(r"^BP-MSG-\d{8}-\d{3}$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
REQUIRED = ["id", "from", "to", "created_utc", "priority", "type", "subject",
            "body_file", "body_sha256", "references", "depends_on",
            "claims_touched", "sources", "commits", "status"]
ENUMS = {
    "from": {"Muse", "chatgpt"},
    "to": {"Muse", "chatgpt"},
    "priority": {"routine", "priority", "urgent"},
    "type": {"assignment", "report", "response", "ack", "review",
             "approval-request", "blocker", "correction", "notice"},
    "status": {"filed", "acknowledged", "in-progress", "answered",
               "completed", "cross-walked", "blocked", "pending-calvin",
               "superseded"},
}


def validate(path, manifest_path=None):
    errors = []
    try:
        env = json.load(open(path))
    except Exception as e:
        return [f"envelope does not parse: {e}"]
    for f in REQUIRED:
        if f not in env:
            errors.append(f"missing required field: {f}")
    if errors:
        return errors
    if not ID_RE.match(env["id"]):
        errors.append(f"id fails pattern BP-MSG-YYYYMMDD-NNN: {env['id']}")
    for f, allowed in ENUMS.items():
        if env[f] not in allowed:
            errors.append(f"{f} not in {sorted(allowed)}: {env[f]!r}")
    if env["from"] == env["to"]:
        errors.append("from and to are the same agent")
    if not str(env["created_utc"]).endswith("Z"):
        errors.append("created_utc must be ISO 8601 UTC ending in Z")
    if not SHA_RE.match(env["body_sha256"]):
        errors.append("body_sha256 is not 64 lowercase hex chars")
    body = os.path.join(os.path.dirname(os.path.abspath(path)), env["body_file"])
    if not os.path.exists(body):
        errors.append(f"body file not found: {env['body_file']}")
    else:
        actual = hashlib.sha256(open(body, "rb").read()).hexdigest()
        if actual != env["body_sha256"]:
            errors.append(f"body hash mismatch: envelope {env['body_sha256'][:12]}… "
                          f"actual {actual[:12]}…")
    for lst in ("references", "depends_on"):
        for mid in env[lst]:
            if not ID_RE.match(mid):
                errors.append(f"{lst} entry fails ID pattern: {mid}")
    if manifest_path and os.path.exists(manifest_path):
        man = json.load(open(manifest_path))
        for entry in man.get("messages", []):
            if entry.get("id") == env["id"] and \
               entry.get("file") != os.path.basename(path):
                errors.append(f"duplicate id in manifest under another "
                                f"file: {entry.get('file')}")
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("message", help="path to the message envelope JSON")
    ap.add_argument("--manifest", default=None,
                    help="manifest.json to check ID uniqueness against "
                         "(default: manifest.json beside the message)")
    a = ap.parse_args()
    man = a.manifest or os.path.join(
        os.path.dirname(os.path.abspath(a.message)), "manifest.json")
    errors = validate(a.message, man)
    if errors:
        print("INVALID", a.message)
        for e in errors:
            print(" -", e)
        return 1
    print("VALID", a.message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
