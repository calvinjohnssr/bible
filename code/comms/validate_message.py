#!/usr/bin/env python3
"""validate_message.py — validate one Bible Project comms message envelope.

Two kinds of validity are checked and reported SEPARATELY (Cross-Walk 029,
adopting ChatGPT's COMMS-CG §8 discipline): a body may be perfectly
hash-valid while its envelope violates the schema, and a structurally valid
envelope may reference a body whose bytes no longer match its declared
hash. Neither substitutes for the other.

  SCHEMA CONFORMANCE (against ai/comms/message-schema.json):
    * the envelope parses as JSON and carries every required field, and no
      property outside the schema;
    * id matches BP-MSG-YYYYMMDD-NNN; from/to/priority/type/status are in
      their enums; sender differs from recipient;
    * created_utc is ISO 8601 UTC ending in Z, and the date encoded in the
      message ID EQUALS the UTC date of created_utc (the protocol's
      UTC-date convention — COMMS-CG-03);
    * subject length is 1..200 characters (schema maxLength — COMMS-CG-01);
    * every commits entry is an object {repo, sha} with a non-empty repo
      string and a 7..40 lowercase-hex sha (COMMS-CG-02);
    * references / depends_on entries match the ID pattern.

  BODY INTEGRITY:
    * body_sha256 is 64 lowercase hex chars;
    * the body file exists and its SHA-256 equals body_sha256;
    * the id does not already appear in the directory manifest under a
      different file (duplicate-processing prevention).

An envelope with "example": true is reported EXCLUDED and never validated
for processing (schema: examples are never processed as real messages).

Historical note (Cross-Walk 029): envelopes BP-MSG-20261219-031 and -032
violate subject length, commits structure and the ID-date convention while
remaining hash-valid. They are preserved unrewritten; this validator now
fails them on conformance, as it should. Any tolerance of a condition by
this tool, if ever introduced, must be documented here as tolerance —
never described as strict schema validation.

Usage:
  python3 validate_message.py MESSAGE.json [--manifest MANIFEST.json]

Exit code 0 = conforming + integrity-valid (or EXCLUDED example),
1 = any failure (reasons printed, grouped by channel).
"""
import argparse, hashlib, json, os, re, sys
from datetime import datetime

ID_RE = re.compile(r"^BP-MSG-(\d{8})-\d{3}$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
COMMIT_SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
REQUIRED = ["id", "from", "to", "created_utc", "priority", "type", "subject",
            "body_file", "body_sha256", "references", "depends_on",
            "claims_touched", "sources", "commits", "status"]
ALLOWED = set(REQUIRED) | {"example"}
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
SUBJECT_MAX = 200


def validate(path, manifest_path=None):
    """Return (conformance_errors, integrity_errors, excluded)."""
    conf, integ = [], []
    try:
        env = json.load(open(path))
    except Exception as e:
        return [f"envelope does not parse: {e}"], [], False
    if env.get("example") is True:
        return [], [], True
    for f in REQUIRED:
        if f not in env:
            conf.append(f"missing required field: {f}")
    for f in env:
        if f not in ALLOWED:
            conf.append(f"property not in schema: {f}")
    if conf:
        return conf, integ, False
    m = ID_RE.match(env["id"])
    if not m:
        conf.append(f"id fails pattern BP-MSG-YYYYMMDD-NNN: {env['id']}")
    for f, allowed in ENUMS.items():
        if env[f] not in allowed:
            conf.append(f"{f} not in {sorted(allowed)}: {env[f]!r}")
    if env["from"] == env["to"]:
        conf.append("from and to are the same agent (sender equals recipient)")
    created = str(env["created_utc"])
    parsed = None
    if not created.endswith("Z"):
        conf.append("created_utc must be ISO 8601 UTC ending in Z")
    else:
        try:
            parsed = datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            conf.append(f"created_utc is not a valid ISO 8601 UTC timestamp: {created}")
    if m and parsed is not None:
        id_date = m.group(1)
        utc_date = parsed.strftime("%Y%m%d")
        if id_date != utc_date:
            conf.append(
                f"ID date {id_date} does not equal the UTC date of "
                f"created_utc ({utc_date}) — protocol conformance failure "
                f"(COMMS-CG-03)")
    subj = env["subject"]
    if not isinstance(subj, str) or not (1 <= len(subj) <= SUBJECT_MAX):
        conf.append(f"subject length must be 1..{SUBJECT_MAX} characters: "
                    f"{len(subj) if isinstance(subj, str) else 'non-string'}")
    commits = env["commits"]
    if not isinstance(commits, list):
        conf.append("commits is not an array")
    else:
        for i, c in enumerate(commits):
            if not isinstance(c, dict):
                conf.append(f"commits[{i}] is not an object {{repo, sha}}: {c!r}")
                continue
            if set(c) - {"repo", "sha"}:
                conf.append(f"commits[{i}] has properties outside the schema: "
                            f"{sorted(set(c) - {'repo', 'sha'})}")
            if not isinstance(c.get("repo"), str) or not c.get("repo"):
                conf.append(f"commits[{i}] is missing a non-empty repo string")
            if not isinstance(c.get("sha"), str) or \
                    not COMMIT_SHA_RE.match(c.get("sha", "")):
                conf.append(f"commits[{i}].sha is not 7..40 lowercase hex: "
                            f"{c.get('sha')!r}")
    for lst in ("references", "depends_on"):
        for mid in env[lst]:
            if not ID_RE.match(mid):
                conf.append(f"{lst} entry fails ID pattern: {mid}")
    # ---- body integrity channel ----
    if not SHA_RE.match(env["body_sha256"]):
        integ.append("body_sha256 is not 64 lowercase hex chars")
    body = os.path.join(os.path.dirname(os.path.abspath(path)), env["body_file"])
    if not os.path.exists(body):
        integ.append(f"body file not found: {env['body_file']}")
    elif SHA_RE.match(env["body_sha256"]):
        actual = hashlib.sha256(open(body, "rb").read()).hexdigest()
        if actual != env["body_sha256"]:
            integ.append(f"body hash mismatch: envelope {env['body_sha256'][:12]}… "
                         f"actual {actual[:12]}…")
    if manifest_path and os.path.exists(manifest_path):
        man = json.load(open(manifest_path))
        for entry in man.get("messages", []):
            if entry.get("id") == env["id"] and \
               entry.get("file") != os.path.basename(path):
                integ.append(f"duplicate id in manifest under another "
                             f"file: {entry.get('file')}")
    return conf, integ, False


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("message", help="path to the message envelope JSON")
    ap.add_argument("--manifest", default=None,
                    help="manifest.json to check ID uniqueness against "
                         "(default: manifest.json beside the message)")
    a = ap.parse_args()
    man = a.manifest or os.path.join(
        os.path.dirname(os.path.abspath(a.message)), "manifest.json")
    conf, integ, excluded = validate(a.message, man)
    if excluded:
        print("EXCLUDED (example message — never processed)", a.message)
        return 0
    print(f"SCHEMA CONFORMANCE: {'FAIL' if conf else 'PASS'}")
    for e in conf:
        print(" -", e)
    print(f"BODY INTEGRITY: {'FAIL' if integ else 'PASS'}")
    for e in integ:
        print(" -", e)
    if conf or integ:
        print("INVALID", a.message)
        return 1
    print("VALID", a.message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
