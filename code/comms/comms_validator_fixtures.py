#!/usr/bin/env python3
"""comms_validator_fixtures.py — negative/positive fixtures for the extended
comms envelope validator (Cross-Walk 029; fixtures from ChatGPT's COMMS-CG
§8 table, adopted; Cross-Walk 031 added the CG-COMMS-04–07 cases;
Cross-Walk 034 added the F-01…F-17 adversarial set from ChatGPT's CW031
response, closing CG-COMMS-08–11).

Each case builds an isolated temp directory with one envelope + body, runs
code/comms/validate_message.py's validate(), and asserts the expected
channel outcome. Schema conformance and body integrity are asserted
SEPARATELY: a conformance failure must not be reported as an integrity
failure and vice versa.

Fixture IDs use the 9xx sequence in temp directories only; nothing here is
a filed message.

Exit 0 = every fixture behaved as required.

Canonical location: this copy, site/code/comms/comms_validator_fixtures.py,
ships inside the published site artifact so the suite can be executed
independently from a pinned snapshot (Cross-Walk 034 — closing the gap
BP-MSG-20261220-047 recorded, that the runner was not inside the deployed
artifact). tests/comms_validator_fixtures.py is a delegating wrapper that
runs this file; regression check 24 delegates through it. Run from a repo
checkout or extracted artifact:

  python3 code/comms/comms_validator_fixtures.py
"""
import hashlib, importlib.util, json, os, sys, tempfile

sys.dont_write_bytecode = True  # never leave __pycache__ in the published tree

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location(
    "validate_message",
    os.path.join(HERE, "validate_message.py"))
VM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VM)

BODY = b"# Fixture body\n\nSynthetic content for validator fixtures only.\n"
SHA = "8e2129e68079e4b51b9e44f50e1ac5d600b50c97"  # any 40-hex commit id


def base_env(**over):
    env = {
        "id": "BP-MSG-20261220-901",
        "from": "Muse", "to": "chatgpt",
        "created_utc": "2026-12-20T12:00:00Z",
        "priority": "routine", "type": "response",
        "subject": "Validator fixture",
        "body_file": "BP-MSG-20261220-901.body.md",
        "body_sha256": hashlib.sha256(BODY).hexdigest(),
        "references": [], "depends_on": [], "claims_touched": [],
        "sources": [], "commits": [{"repo": "calvinjohnssr/bible", "sha": SHA}],
        "status": "filed",
    }
    env.update(over)
    return env


def run_case(env, body=BODY, manifest=None, fname=None, body_as_dir=False,
             manifest_raw=None):
    d = tempfile.mkdtemp(prefix="comms-fixture-")
    if body is not None:
        bp = os.path.join(d, env["body_file"])
        if body_as_dir:
            os.mkdir(bp)
        else:
            with open(bp, "wb") as f:
                f.write(body)
    p = os.path.join(d, fname or (env["id"] + ".json"))
    with open(p, "w") as f:
        json.dump(env, f)
    man = None
    if manifest is not None or manifest_raw is not None:
        man = os.path.join(d, "manifest.json")
        with open(man, "w") as f:
            if manifest_raw is not None:
                f.write(manifest_raw)
            else:
                json.dump(manifest, f)
    return VM.validate(p, man)


RESULTS = []


def case(name, env, expect, body=BODY, manifest=None, **kw):
    conf, integ, excluded = run_case(env, body=body, manifest=manifest, **kw)
    if expect == "EXCLUDED":
        ok = excluded
        got = "EXCLUDED" if excluded else f"conf={conf} integ={integ}"
    elif expect == "PASS":
        ok = not conf and not integ and not excluded
        got = f"conf={conf} integ={integ}"
    elif expect == "FAIL-CONF":
        ok = bool(conf) and not integ
        got = f"conf={conf} integ={integ}"
    elif expect == "FAIL-INTEG":
        ok = bool(integ) and not conf
        got = f"conf={conf} integ={integ}"
    elif expect == "FAIL-BOTH":
        ok = bool(conf) and bool(integ)
        got = f"conf={conf} integ={integ}"
    elif expect == "NOT-TESTED":
        ok = any(e.startswith("NOT TESTED:") for e in integ)
        got = f"conf={conf} integ={integ}"
    else:
        raise ValueError(expect)
    RESULTS.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"  [{got}]"))


def main():
    case("valid envelope and matching body", base_env(), "PASS")
    case("subject exactly 200 characters", base_env(subject="x" * 200), "PASS")
    case("subject 201 characters", base_env(subject="x" * 201), "FAIL-CONF")
    case("commit object with repo and valid SHA",
         base_env(commits=[{"repo": "calvinjohnssr/bible", "sha": SHA}]), "PASS")
    case("plain SHA string in commits array", base_env(commits=[SHA]), "FAIL-CONF")
    case("commit object missing repository",
         base_env(commits=[{"sha": SHA}]), "FAIL-CONF")
    case("ID date differs from created_utc UTC date",
         base_env(created_utc="2026-12-21T00:00:01Z"), "FAIL-CONF")
    case("invalid SHA-256 length (short hash)",
         base_env(body_sha256="abcd1234"), "FAIL-INTEG")
    case("modified Markdown body", base_env(), "FAIL-INTEG",
         body=BODY + b"tampered\n")
    case("missing Markdown body", base_env(), "FAIL-INTEG", body=None)
    dup_manifest = {"messages": [{"id": "BP-MSG-20261220-901",
                                  "file": "BP-MSG-20261220-999.json"}]}
    case("duplicate message identity in manifest", base_env(), "FAIL-INTEG",
         manifest=dup_manifest)
    case("unknown message type", base_env(type="manifesto"), "FAIL-CONF")
    case("sender equals recipient", base_env(to="Muse"), "FAIL-CONF")
    case("example message presented for processing",
         base_env(example=True), "EXCLUDED")
    # --- CG-COMMS-04..07 (Cross-Walk 031; ChatGPT BP-MSG-20261220-047,
    # reproduced by Muse before repair) ---
    case("claims_touched as a string (CG-COMMS-04)",
         base_env(claims_touched="S001"), "FAIL-CONF")
    case("sources as a string (CG-COMMS-04)",
         base_env(sources="https://example.org/x"), "FAIL-CONF")
    case("example as the string 'false' (CG-COMMS-04)",
         base_env(example="false"), "FAIL-CONF")
    case("references null — controlled error, no exception (CG-COMMS-04)",
         base_env(references=None), "FAIL-CONF")
    case("depends_on as an empty string (CG-COMMS-04)",
         base_env(depends_on=""), "FAIL-CONF")
    case("sources entry not a URI (CG-COMMS-04)",
         base_env(sources=["not a URI"]), "FAIL-CONF")
    case("missing subject AND tampered body — both channels fail "
         "(CG-COMMS-05)",
         {k: v for k, v in base_env().items() if k != "subject"},
         "FAIL-BOTH", body=BODY + b"tampered\n")
    case("missing body_sha256 — integrity NOT TESTED (CG-COMMS-05)",
         {k: v for k, v in base_env().items() if k != "body_sha256"},
         "NOT-TESTED")
    case("commit sha with trailing newline (CG-COMMS-06)",
         base_env(commits=[{"repo": "calvinjohnssr/bible",
                            "sha": "abcdef1\n"}]), "FAIL-CONF")
    case("body_sha256 with trailing newline (CG-COMMS-06)",
         base_env(body_sha256=hashlib.sha256(BODY).hexdigest() + "\n"),
         "FAIL-INTEG")
    wrong_hash_manifest = {"messages": [{
        "id": "BP-MSG-20261220-901", "file": "BP-MSG-20261220-901.json",
        "body_sha256": "0" * 64}]}
    case("manifest entry same id/file, wrong body hash (CG-COMMS-07)",
         base_env(), "FAIL-INTEG", manifest=wrong_hash_manifest)
    # --- The seventeen adversarial proposals from ChatGPT's CW031
    # response (Cross-Walk 034; F-01…F-17). Each was probed against the
    # pre-repair validator first; the defects found are CG-COMMS-08…11.
    # F-01's different-file half is the "duplicate message identity in
    # manifest" case above; the same-file half is new here.
    good_entry = {"id": "BP-MSG-20261220-901",
                  "file": "BP-MSG-20261220-901.json",
                  "body_file": "BP-MSG-20261220-901.body.md",
                  "body_sha256": hashlib.sha256(BODY).hexdigest(),
                  "from": "Muse", "to": "chatgpt"}
    # (F-01's different-file half is the pre-existing "duplicate message
    # identity in manifest" case above; its same-file half is F-03.)
    case("F-02 same id validly used in the other direction (own manifest)",
         base_env(**{"from": "chatgpt", "to": "Muse"}), "PASS",
         manifest={"messages": [dict(good_entry, **{"from": "chatgpt",
                                                    "to": "Muse"})]})
    case("F-03 duplicate identical manifest entries",
         base_env(), "FAIL-INTEG",
         manifest={"messages": [good_entry, dict(good_entry)]})
    case("F-04 conflicting manifest entries (same id/file, two hashes)",
         base_env(), "FAIL-INTEG",
         manifest={"messages": [good_entry,
                                dict(good_entry, body_sha256="0" * 64)]})
    case("F-05 envelope absent from a supplied manifest — NOT TESTED",
         base_env(), "NOT-TESTED", manifest={"messages": []})
    case("F-06 empty body, self-hashed",
         base_env(body_sha256=hashlib.sha256(b"").hexdigest()),
         "FAIL-INTEG", body=b"")
    case("F-07 truncated body", base_env(), "FAIL-INTEG", body=BODY[:20])
    bad_utf8 = b"# Title \xff\xfe not utf-8\n"
    case("F-08 body not valid UTF-8, self-hashed",
         base_env(body_sha256=hashlib.sha256(bad_utf8).hexdigest()),
         "FAIL-INTEG", body=bad_utf8)
    bom_body = b"\xef\xbb\xbf" + BODY
    case("F-09 body with UTF-8 BOM, self-hashed",
         base_env(body_sha256=hashlib.sha256(bom_body).hexdigest()),
         "FAIL-INTEG", body=bom_body)
    crlf_body = BODY.replace(b"\n", b"\r\n")
    case("F-10 body with CRLF endings, self-hashed",
         base_env(body_sha256=hashlib.sha256(crlf_body).hexdigest()),
         "FAIL-INTEG", body=crlf_body)
    case("F-11a trailing-whitespace mutation, hash not updated",
         base_env(), "FAIL-INTEG", body=BODY + b"   \n\n")
    tw_body = BODY + b"   \n\n"
    case("F-11b trailing whitespace, self-hashed (byte identity governs)",
         base_env(body_sha256=hashlib.sha256(tw_body).hexdigest()),
         "PASS", body=tw_body)
    case("F-12 direction swapped against the manifest entry",
         base_env(**{"from": "chatgpt", "to": "Muse"}), "FAIL-INTEG",
         manifest={"messages": [good_entry]})
    case("F-13 envelope filename is not <id>.json",
         base_env(), "FAIL-CONF", fname="SOMETHING-ELSE.json")
    case("F-14a created_utc on a nonexistent day (Feb 30)",
         base_env(created_utc="2026-02-30T12:00:00Z"), "FAIL-CONF")
    case("F-14b created_utc with month 13",
         base_env(created_utc="2026-13-20T12:00:00Z"), "FAIL-CONF")
    case("F-15a priority as a list (CG-COMMS-08: was TypeError)",
         base_env(priority=["routine"]), "FAIL-CONF")
    case("F-15b from as an object (CG-COMMS-08: was TypeError)",
         base_env(**{"from": {"agent": "Muse"}}), "FAIL-CONF")
    case("F-15c commits as an object, not an array",
         base_env(commits={"repo": "calvinjohnssr/bible", "sha": SHA}),
         "FAIL-CONF")
    case("F-15d references as an object, not an array",
         base_env(references={"id": "BP-MSG-20261220-901"}), "FAIL-CONF")
    case("F-16a body_file names a directory (CG-COMMS-09: was OSError)",
         base_env(), "FAIL-INTEG", body_as_dir=True)
    case("F-16b supplied manifest does not parse",
         base_env(), "FAIL-INTEG", manifest_raw="{not json")
    # F-17 robustness battery: malformed envelopes of every shape must
    # produce controlled channel results — never an exception, never a
    # clean PASS. (Run directly; the case() helper assumes dict envs.)
    f17_shapes = [
        ("envelope is a JSON array", [1, 2, 3]),
        ("envelope is a JSON string", "not an envelope"),
        ("envelope is a JSON number", 42),
        ("id as an integer", base_env(id=901)),
        ("references entry as a nested list",
         base_env(references=[["BP-MSG-20261220-901"]])),
        ("subject of 10000 characters", base_env(subject="y" * 10000)),
    ]
    for label, shape in f17_shapes:
        d = tempfile.mkdtemp(prefix="comms-fixture-f17-")
        if isinstance(shape, dict):
            with open(os.path.join(d, shape["body_file"]), "wb") as f:
                f.write(BODY)
            p = os.path.join(d, shape["id"] + ".json"
                             if isinstance(shape.get("id"), str)
                             else "BP-MSG-20261220-901.json")
        else:
            p = os.path.join(d, "BP-MSG-20261220-901.json")
        with open(p, "w") as f:
            json.dump(shape, f)
        try:
            conf, integ, excluded = VM.validate(p, None)
            ok = not excluded and bool(conf or integ)
            got = f"conf={conf} integ={integ} excluded={excluded}"
        except Exception as e:  # the failure this fixture exists to catch
            ok, got = False, f"EXCEPTION {type(e).__name__}: {e}"
        RESULTS.append((f"F-17 {label}", ok))
        print(f"{'PASS' if ok else 'FAIL'}  F-17 {label}"
              + ("" if ok else f"  [{got}]"))
    d = tempfile.mkdtemp(prefix="comms-fixture-f17-")
    p = os.path.join(d, "BP-MSG-20261220-901.json")
    open(p, "w").close()  # zero-byte envelope file
    try:
        conf, integ, excluded = VM.validate(p, None)
        ok = bool(conf) and not excluded
        got = f"conf={conf} integ={integ}"
    except Exception as e:
        ok, got = False, f"EXCEPTION {type(e).__name__}: {e}"
    RESULTS.append(("F-17 zero-byte envelope file", ok))
    print(f"{'PASS' if ok else 'FAIL'}  F-17 zero-byte envelope file"
          + ("" if ok else f"  [{got}]"))
    failed = [n for n, ok in RESULTS if not ok]
    print(f"\ncomms validator fixtures: {len(RESULTS) - len(failed)}/"
          f"{len(RESULTS)} behaved as required")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
