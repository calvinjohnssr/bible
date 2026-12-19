#!/usr/bin/env python3
"""security_checks.py — tree-parameterised security checks (S-10).

The check functions the S-10 fixture suite exercises. Each takes the
root of a site tree (or a file path) and returns (ok, detail): the same
functions run against the isolated fabricated fixtures under
tests/fixtures/ (where each MUST fail) and against the real site tree
(where each MUST pass) — see fixture_tests.py.

The allowlist classes and credential patterns are imported from
check_regression.py so the fixture suite can never drift from the gate
it tests. Scope honesty, as in check_regression.py: these are
arithmetic / schema / publication-consistency checks. They cannot
establish semantic accuracy.

Every function is READ-ONLY: nothing here writes to any tree. That is
the property that lets a failed check block publication without
touching the last verified version — the suite inspects; only the
explicit build scripts (build_data_json.py, build_publication.py,
build_ai_library.py) ever write, and the publishing pass runs them
before, never after, the checks.
"""
import hashlib
import importlib.util
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def _load_regression():
    spec = importlib.util.spec_from_file_location(
        "check_regression", os.path.join(HERE, "check_regression.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_REG = _load_regression()
CRED_PATTERNS = _REG.CRED_PATTERNS
ALLOW_TOP_NAMES = _REG.ALLOW_TOP_NAMES
ALLOW_TOP_EXTS = _REG.ALLOW_TOP_EXTS
ALLOW_DIR_EXTS = _REG.ALLOW_DIR_EXTS
TEXT_EXTS = _REG.TEXT_EXTS


def allowlist_violations(root):
    """Files under root outside the allowlisted classes (check 7's logic,
    parameterised). Returns a list of violation strings."""
    violations = []
    for r, _, names in os.walk(root):
        for n in names:
            rel = os.path.relpath(os.path.join(r, n), root)
            parts = rel.split(os.sep)
            ext = os.path.splitext(n)[1].lower()
            if len(parts) == 1:
                if n not in ALLOW_TOP_NAMES and ext not in ALLOW_TOP_EXTS:
                    violations.append(f"{rel} [top-level type not allowlisted]")
            elif parts[0] in ALLOW_DIR_EXTS:
                if ext not in ALLOW_DIR_EXTS[parts[0]]:
                    violations.append(f"{rel} [extension not allowlisted under {parts[0]}/]")
            else:
                violations.append(f"{rel} [unexpected directory {parts[0]}/]")
    return violations


def credential_findings(root):
    """Credential-shaped strings under root. Reports file, pattern NAME,
    and line number only — never the matched text (SR-2)."""
    findings = []
    for r, _, names in os.walk(root):
        for n in names:
            if not n.endswith(TEXT_EXTS):
                continue
            p = os.path.join(r, n)
            rel = os.path.relpath(p, root)
            for i, line in enumerate(open(p, encoding="utf-8", errors="ignore"), 1):
                for label, pat in CRED_PATTERNS.items():
                    if pat.search(line):
                        findings.append(f"{rel}:{i} [{label}]")
    return findings


_INLINE_SCRIPT = re.compile(r"<script(?![^>]*\bsrc\s*=)[^>]*>", re.I)
_JS_COMMENT = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
_UNSAFE_JS = [
    ("innerHTML assignment", re.compile(r"\.innerHTML\s*=")),
    ("insertAdjacentHTML call", re.compile(r"\.insertAdjacentHTML\s*\(")),
    ("document.write call", re.compile(r"document\.write\s*\(")),
]


def unsafe_content_findings(root):
    """Unsafe content-handling patterns (SR-1): inline <script> blocks in
    HTML (the CSP forbids them; the site's one script is external), and
    innerHTML-style insertion in JS, comments stripped first (a comment
    naming the forbidden pattern is not a use of it)."""
    findings = []
    for r, _, names in os.walk(root):
        for n in names:
            p = os.path.join(r, n)
            rel = os.path.relpath(p, root)
            if n.endswith(".html"):
                text = open(p, encoding="utf-8", errors="ignore").read()
                for m in _INLINE_SCRIPT.finditer(text):
                    line = text[:m.start()].count("\n") + 1
                    findings.append(f"{rel}:{line} [inline <script> block]")
            elif n.endswith(".js"):
                raw = open(p, encoding="utf-8", errors="ignore").read()
                code = _JS_COMMENT.sub("", raw)
                for label, pat in _UNSAFE_JS:
                    if pat.search(code):
                        findings.append(f"{rel} [{label}]")
    return findings


VERDICT_KEYS = ("holds_up", "partly_holds", "doesnt_hold", "cant_verify")


def data_self_consistency(data_path):
    """Internal-consistency identities of a generated data.json: per-set
    rows must sum to the printed totals; printed minus flagged
    restatements must equal the corrected total; every set's tally must
    sum to its claim count. Returns a list of failures ([] = consistent).
    This is an arithmetic check only (§6.3 of the claim register:
    reconciliation verifies no verdict)."""
    failures = []
    try:
        d = json.load(open(data_path, encoding="utf-8"))
        claims, ct = d["claims"], d["claim_totals"]
    except Exception as e:
        return [f"data.json missing/malformed: {e}"]
    studies = [c for c in claims if c.get("kind") == "study"]
    refs = [c for c in claims if c.get("kind") != "study"]

    def tsum(sets):
        return {k: sum(c["tally"][k] for c in sets) for k in VERDICT_KEYS}

    if sum(c["claims"] for c in studies) != ct["studies_printed"]["claims"]:
        failures.append("study sets do not sum to the printed total")
    if tsum(studies) != ct["studies_printed"]["tally"]:
        failures.append("study tallies do not sum to the printed tally")
    if sum(c["claims"] for c in refs) != ct["reference_base_headline_sets"]["claims"]:
        failures.append("reference sets do not sum to the reference headline")
    if tsum(refs) != ct["reference_base_headline_sets"]["tally"]:
        failures.append("reference tallies do not sum to the reference tally")
    if (ct["studies_printed"]["claims"] - ct["flagged_restatements_excluded"]
            != ct["studies_corrected"]["claims"]):
        failures.append("printed minus restatements != corrected total")
    for c in claims:
        if sum(c["tally"].values()) != c["claims"]:
            failures.append(f"set {c.get('set')}: tally does not sum to its claim count")
    return failures


def publication_consistency(site_root):
    """S-09/D-35 consistency: publication.json must agree with the
    data.json it was built from and with the current ai/manifest.json.
    Returns a list of failures ([] = consistent)."""
    failures = []
    try:
        pub = json.load(open(os.path.join(site_root, "publication.json"), encoding="utf-8"))
        data = json.load(open(os.path.join(site_root, "data.json"), encoding="utf-8"))
        manifest_bytes = open(os.path.join(site_root, "ai", "manifest.json"), "rb").read()
        manifest = json.loads(manifest_bytes)
    except Exception as e:
        return [f"publication record inputs missing/malformed: {e}"]
    if pub.get("research_data_generated_utc") != data["generated"]["generated_utc"]:
        failures.append("publication.json research-data time != data.json generated stamp (STALE)")
    if pub.get("research_data_sources") != data["generated"]["sources"]:
        failures.append("publication.json source hashes != data.json generated sources (STALE)")
    sr = pub.get("source_revision", {})
    if sr.get("manifest_sha256") != hashlib.sha256(manifest_bytes).hexdigest():
        failures.append("publication.json manifest digest != current ai/manifest.json (STALE)")
    if sr.get("manifest_file_count") != manifest["count"]:
        failures.append("publication.json manifest file count != ai/manifest.json count (STALE)")
    if pub.get("deployment_verified_utc") is not None:
        failures.append("deployment_verified_utc is set in a build artefact — "
                        "that time belongs to the publishing pass, never the build")
    return failures


REQUIRED_HEADER_DIRECTIVES = [
    "Content-Security-Policy",
    "base-uri 'none'",
    "form-action 'none'",
    "frame-ancestors 'none'",
    "Strict-Transport-Security",
    "X-Frame-Options",
]


def security_config_findings(root):
    """The canonical host's security configuration (_headers) must exist
    at the tree root and carry the required directives. Returns a list of
    failures ([] = present and complete)."""
    p = os.path.join(root, "_headers")
    if not os.path.exists(p):
        return ["_headers MISSING at tree root"]
    text = open(p, encoding="utf-8", errors="ignore").read()
    return [f"_headers lacks required directive: {d}"
            for d in REQUIRED_HEADER_DIRECTIVES if d not in text]
