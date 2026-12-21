#!/usr/bin/env python3
"""validate_message.py — validate one Bible Project comms message envelope.

Two kinds of validity are checked and reported SEPARATELY (Cross-Walk 029,
adopting ChatGPT's COMMS-CG §8 discipline): a body may be perfectly
hash-valid while its envelope violates the schema, and a structurally valid
envelope may reference a body whose bytes no longer match its declared
hash. Neither substitutes for the other.

  SCHEMA CONFORMANCE (against ai/comms/message-schema.json):
    * the envelope parses as a JSON object and carries every required
      field, and no property outside the schema;
    * every field carries the schema's type: id / created_utc / subject /
      body_file / body_sha256 are strings; references / depends_on /
      claims_touched / sources / commits are arrays; example, when
      present, is a boolean;
    * id matches BP-MSG-YYYYMMDD-NNN; from/to/priority/type/status are in
      their enums; sender differs from recipient;
    * created_utc is ISO 8601 UTC ending in Z, and the date encoded in the
      message ID EQUALS the UTC date of created_utc (the protocol's
      UTC-date convention — COMMS-CG-03);
    * subject length is 1..200 characters (schema maxLength — COMMS-CG-01);
    * every commits entry is an object {repo, sha} with a non-empty repo
      string and a 7..40 lowercase-hex sha (COMMS-CG-02);
    * references / depends_on entries are strings matching the ID
      pattern; sources entries are URI strings;
    * all patterns are applied with fullmatch: a trailing newline (or any
      extra byte) in a hash or ID is a conformance failure, never a pass.

  BODY INTEGRITY:
    * body_sha256 is exactly 64 lowercase hex chars;
    * the body file exists and its SHA-256 equals body_sha256;
    * the id does not already appear in the directory manifest under a
      different file (duplicate-processing prevention), and a manifest
      entry for the same id AND file must carry the same body_sha256
      (envelope/body/manifest binding);
    * when the body cannot be checked at all (body_file or body_sha256
      missing or unusable), the channel reports NOT TESTED — never PASS.
      A NOT TESTED integrity channel makes the message invalid for
      processing, exactly as a FAIL does.

Malformed input of any shape produces controlled channel errors, never an
exception: the validator is run against untrusted envelopes by design.

Hardening history: Cross-Walk 031 adopted ChatGPT's independently
reproduced defect set CG-COMMS-04–07 (filed in BP-MSG-20261220-047,
reproduced exactly by Muse before repair): typed-field false accepts
(claims_touched / sources / example / depends_on), an uncontrolled
TypeError on references = null, an early return that let a tampered body
report integrity PASS when a required field was missing, `$`-anchor
trailing-newline acceptance, and manifest linkage that never compared
body hashes. All are closed above and covered by fixtures in
tests/comms_validator_fixtures.py.

Cross-Walk 034 executed ChatGPT's seventeen proposed adversarial
fixtures (relayed with its CW031 response) against this validator
before repair and confirmed a second defect set, CG-COMMS-08–11,
reproduced first and then closed here:

  CG-COMMS-08 — an enum field carrying an unhashable value (a list or
    object for from / to / priority / type / status) raised TypeError
    out of validate() instead of reporting a conformance failure. Enum
    membership is now tested only for string values; anything else is
    a controlled conformance error.
  CG-COMMS-09 — a body_file naming a directory (or an otherwise
    unreadable body path) raised OSError out of the integrity channel.
    The body read is now guarded: an unreadable body is a controlled
    integrity failure, never an exception.
  CG-COMMS-10 — manifest binding gaps: an id listed twice in a
    supplied manifest under the same file passed silently; an
    envelope absent from a supplied manifest passed silently (the
    binding sub-check now reports NOT TESTED in that case — an absent
    manifest FILE remains the deliberate pre-filing mode and runs no
    binding at all); the envelope's from/to direction was never
    compared with its manifest entry; and the envelope's own filename
    was never compared with its id. All four are now checked: the
    filename convention (envelope file named <id>.json) is a
    conformance rule of this channel's filing discipline, and the
    manifest checks are integrity rules.
  CG-COMMS-11 — body canonical form was unchecked: an empty body, a
    body that is not valid UTF-8, a body carrying a UTF-8 BOM, and a
    body with CRLF line endings all passed when self-hashed. Bodies
    on this channel are Markdown text filed byte-exactly by both
    sides' tooling; the integrity channel now requires a non-empty
    body that decodes as UTF-8, carries no BOM, and uses LF endings.
    (Verified at adoption: all 55 filed bodies — 33 to-chatgpt,
    22 to-claude — already satisfy the canonical form, so no filed
    message's result changes.)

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
1 = any failure or NOT TESTED channel (reasons printed, grouped by
channel).
"""
import argparse, hashlib, json, os, re, sys
from datetime import datetime
from urllib.parse import urlparse

ID_RE = re.compile(r"BP-MSG-(\d{8})-\d{3}")
SHA_RE = re.compile(r"[0-9a-f]{64}")
COMMIT_SHA_RE = re.compile(r"[0-9a-f]{7,40}")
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
NOT_TESTED = "NOT TESTED: "


def _is_uri(s):
    if not isinstance(s, str) or not s or any(c.isspace() for c in s):
        return False
    try:
        p = urlparse(s)
    except Exception:
        return False
    return bool(p.scheme)


def validate(path, manifest_path=None):
    """Return (conformance_errors, integrity_errors, excluded).

    An integrity error beginning with NOT_TESTED means the body channel
    could not be executed (missing/unusable body_file or body_sha256);
    it is reported as NOT TESTED, never as PASS.
    """
    conf, integ = [], []
    try:
        env = json.load(open(path))
    except Exception as e:
        return [f"envelope does not parse: {e}"], [], False
    if not isinstance(env, dict):
        return ["envelope is not a JSON object"], \
               [NOT_TESTED + "envelope is not an object; body not checked"], \
               False
    if "example" in env and not isinstance(env["example"], bool):
        conf.append(f"example must be a boolean: {env['example']!r}")
    if env.get("example") is True:
        return [], [], True
    for f in REQUIRED:
        if f not in env:
            conf.append(f"missing required field: {f}")
    for f in env:
        if f not in ALLOWED:
            conf.append(f"property not in schema: {f}")
    # ---- conformance: guarded per-field checks (no early return, so the
    # integrity channel below always runs or reports NOT TESTED) ----
    mid = env.get("id")
    m = ID_RE.fullmatch(mid) if isinstance(mid, str) else None
    if "id" in env and not m:
        conf.append(f"id fails pattern BP-MSG-YYYYMMDD-NNN: {mid!r}")
    for f, allowed in ENUMS.items():
        if f in env and not (isinstance(env[f], str) and env[f] in allowed):
            conf.append(f"{f} not in {sorted(allowed)}: {env[f]!r}")
    if isinstance(mid, str) and m:
        base = os.path.basename(path)
        if base != mid + ".json":
            conf.append(f"envelope filename {base!r} does not equal "
                        f"<id>.json ({mid}.json) — channel filing "
                        f"convention (CG-COMMS-10)")
    if env.get("from") is not None and env.get("from") == env.get("to"):
        conf.append("from and to are the same agent (sender equals recipient)")
    parsed = None
    created = env.get("created_utc")
    if "created_utc" in env:
        if not isinstance(created, str) or not created.endswith("Z"):
            conf.append("created_utc must be ISO 8601 UTC ending in Z")
        else:
            try:
                parsed = datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ")
            except ValueError:
                conf.append(f"created_utc is not a valid ISO 8601 UTC "
                            f"timestamp: {created}")
    if m and parsed is not None:
        id_date = m.group(1)
        utc_date = parsed.strftime("%Y%m%d")
        if id_date != utc_date:
            conf.append(
                f"ID date {id_date} does not equal the UTC date of "
                f"created_utc ({utc_date}) — protocol conformance failure "
                f"(COMMS-CG-03)")
    if "subject" in env:
        subj = env["subject"]
        if not isinstance(subj, str) or not (1 <= len(subj) <= SUBJECT_MAX):
            conf.append(f"subject length must be 1..{SUBJECT_MAX} characters: "
                        f"{len(subj) if isinstance(subj, str) else 'non-string'}")
    if "commits" in env:
        commits = env["commits"]
        if not isinstance(commits, list):
            conf.append("commits is not an array")
        else:
            for i, c in enumerate(commits):
                if not isinstance(c, dict):
                    conf.append(f"commits[{i}] is not an object "
                                f"{{repo, sha}}: {c!r}")
                    continue
                if set(c) - {"repo", "sha"}:
                    conf.append(f"commits[{i}] has properties outside the "
                                f"schema: {sorted(set(c) - {'repo', 'sha'})}")
                if not isinstance(c.get("repo"), str) or not c.get("repo"):
                    conf.append(f"commits[{i}] is missing a non-empty repo string")
                if not isinstance(c.get("sha"), str) or \
                        not COMMIT_SHA_RE.fullmatch(c.get("sha", "")):
                    conf.append(f"commits[{i}].sha is not 7..40 lowercase "
                                f"hex: {c.get('sha')!r}")
    for lst in ("references", "depends_on"):
        if lst not in env:
            continue
        v = env[lst]
        if not isinstance(v, list):
            conf.append(f"{lst} is not an array: {v!r}")
            continue
        for entry in v:
            if not isinstance(entry, str) or not ID_RE.fullmatch(entry):
                conf.append(f"{lst} entry fails ID pattern: {entry!r}")
    if "claims_touched" in env:
        v = env["claims_touched"]
        if not isinstance(v, list) or \
                any(not isinstance(x, str) for x in v):
            conf.append(f"claims_touched is not an array of strings: {v!r}")
    if "sources" in env:
        v = env["sources"]
        if not isinstance(v, list):
            conf.append(f"sources is not an array: {v!r}")
        else:
            for entry in v:
                if not _is_uri(entry):
                    conf.append(f"sources entry is not a URI string: "
                                f"{entry!r}")
    # ---- body integrity channel ----
    bsha = env.get("body_sha256")
    bfile = env.get("body_file")
    if not isinstance(bsha, str) or not isinstance(bfile, str):
        integ.append(NOT_TESTED + "body_file or body_sha256 missing or "
                                  "not a string; body not checked")
    else:
        if not SHA_RE.fullmatch(bsha):
            integ.append("body_sha256 is not 64 lowercase hex chars")
        body = os.path.join(os.path.dirname(os.path.abspath(path)), bfile)
        if not os.path.exists(body):
            integ.append(f"body file not found: {bfile}")
        else:
            try:
                raw = open(body, "rb").read()
            except Exception as e:
                integ.append(f"body file unreadable: {bfile} ({e})")
                raw = None
            if raw is not None:
                if SHA_RE.fullmatch(bsha):
                    actual = hashlib.sha256(raw).hexdigest()
                    if actual != bsha:
                        integ.append(f"body hash mismatch: envelope "
                                     f"{bsha[:12]}… actual {actual[:12]}…")
                # canonical form (CG-COMMS-11): a filed body is
                # non-empty UTF-8 Markdown text, no BOM, LF endings.
                if len(raw) == 0:
                    integ.append("body file is empty (canonical-form "
                                 "failure, CG-COMMS-11)")
                else:
                    if raw.startswith(b"\xef\xbb\xbf"):
                        integ.append("body carries a UTF-8 BOM "
                                     "(canonical-form failure, CG-COMMS-11)")
                    try:
                        raw.decode("utf-8")
                    except UnicodeDecodeError:
                        integ.append("body is not valid UTF-8 "
                                     "(canonical-form failure, CG-COMMS-11)")
                    if b"\r\n" in raw:
                        integ.append("body contains CRLF line endings; "
                                     "this channel files LF bodies "
                                     "(canonical-form failure, CG-COMMS-11)")
    if manifest_path and os.path.exists(manifest_path):
        try:
            man = json.load(open(manifest_path))
        except Exception as e:
            integ.append(f"manifest does not parse: {e}")
            man = None
        if isinstance(man, dict) and isinstance(mid, str):
            entries = man.get("messages", [])
            matches = [e for e in entries if isinstance(e, dict)
                       and e.get("id") == mid] \
                if isinstance(entries, list) else []
            if isinstance(entries, list) and not matches:
                integ.append(NOT_TESTED + "id absent from the supplied "
                                          "manifest; envelope/manifest "
                                          "binding not tested (CG-COMMS-10)")
            if len(matches) > 1:
                integ.append(f"duplicate id in manifest: {len(matches)} "
                             f"entries carry this id (CG-COMMS-10)")
            for entry in matches:
                if entry.get("file") != os.path.basename(path):
                    integ.append(f"duplicate id in manifest under another "
                                 f"file: {entry.get('file')}")
                elif isinstance(bsha, str) and \
                        entry.get("body_sha256") is not None and \
                        entry.get("body_sha256") != bsha:
                    integ.append("manifest body_sha256 does not match the "
                                 "envelope for this id/file (envelope/body/"
                                 "manifest binding failure)")
                for df in ("from", "to"):
                    if entry.get(df) is not None and \
                            env.get(df) is not None and \
                            entry.get(df) != env.get(df):
                        integ.append(f"manifest {df} ({entry.get(df)!r}) "
                                     f"does not match the envelope "
                                     f"({env.get(df)!r}) for this id/file "
                                     f"(direction binding failure, "
                                     f"CG-COMMS-10)")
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
    not_tested = [e for e in integ if e.startswith(NOT_TESTED)]
    real_integ = [e for e in integ if not e.startswith(NOT_TESTED)]
    if not_tested and not real_integ:
        print("BODY INTEGRITY: NOT TESTED")
    else:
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
