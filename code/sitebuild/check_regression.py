#!/usr/bin/env python3
"""check_regression.py — D-23 publication regression checks (pre-publish).

Runs the mechanically testable subset of the D-23 checklist against the
built site tree, so a previously corrected condition cannot silently return:

  1. Totals reconcile — the claim/corrections registers re-parse and
     validate (build_data_json.py's own fail-loud validation), and the
     on-disk data.json matches a fresh parse of the registers.
  2. Tracks match — the track IDs and the planned/active split in the
     generated data.json agree with reference/study-tracks.md.
  3. Corrected terminology does not return — stale-phrase sweep over the
     CURRENT-STATE presentation surfaces only (the four HTML pages +
     data.json). The ai/ library is the archive: corrections and
     cross-walks quote superseded wording by design (Rule 24) and are out
     of scope; recent.json is a dated historical feed and is likewise out
     of scope. Sweep list built from Cross-Walk 012's correction list.
  4. Required pages exist.
  5. Internal links resolve (delegates to check_links.py).
  6. No credential-shaped strings in public artefacts — pattern sweep over
     the site tree's text files, plus the specific CW012 regression (the
     generated data.json must carry no "token" reference). On a match this
     script prints the file, the pattern NAME, and the line number only —
     never the matched text.
  7. Public-file allowlist (Cross-Walk 015, S-05) — every file in the tree
     must fall inside the allowlisted classes below. Fail-closed: a new
     top-level file type, a disallowed extension, or a file under an
     unexpected directory FAILS the run. The classes describe the current
     published inventory's shape; extending them is a deliberate edit to
     this list, made when a cross-walk adopts a new class of file.
  8. Both hosts serve the intended revision, and the canonical host's
     security headers arrive — NOT RUN here: that check belongs to the
     publishing pass (Rule 38) and is reported SKIP. Its live variant is
     specified in the check's detail line so the publishing pass runs
     exactly it.
  9. Security fixture self-tests (Cross-Walk 016, S-10) — the shared
     security checks (allowlist, credential sweep, unsafe content,
     security configuration, data self-consistency, publication
     consistency) are run against isolated fabricated fixtures in
     tests/fixtures/, where each MUST fail, and against this tree, where
     each MUST pass. Delegates to fixture_tests.py; its results are
     reported separately from the tree results above. A check that
     cannot fail is not a check.
 10. Shared blocks match the D-39 templates (Cross-Walk 019) — every
     page's generated nav / crumbs / footer blocks are byte-compared
     against build_site.py's template output; hand-drift fails the run.
 11. Feed state machine, simulated execution (Cross-Walk 019) — the
     Node harness drives the real home.js under a stubbed fetch/DOM:
     failure/retry/recovery, malformed-feed rejection, duplicate
     suppression, the ENG-02 window known-answers, and ENG-01's
     loaded-after-render ordering. SIMULATED EXECUTION under Node —
     not rendered-browser testing (D-07/D-26 remain outstanding).
 12. Shared-marker discipline (Cross-Walk 020) — the D-39 generator
     must fail loudly, without modifying the defective page, on
     missing / duplicated / reversed shared markers. Delegates to
     tests/build_site_fixtures.py (temporary trees; the operative
     tree is never touched).
 13. Publication-verifier known-answers (Cross-Walk 020) — the real
     verify_publication.py, run against a local fixture server, must
     PASS an unmutated tree and REJECT a tampered manifest, stale
     publication metadata, a generic 200 page, and a missing
     canonical security header. Delegates to
     tests/verify_publication_fixtures.py. Fixture execution against
     localhost — not live-host verification (check 8's province).
 14. SVG text-extraction integrity (Cross-Walk 022, CG-D15) — delegates
     to tests/svg_text_check.py.
 15. Claim-accounting validator (Cross-Walk 023, CG-ACC-001) — delegates
     to tests/claim_accounting_check.py.
 16. Search index and fixtures (Cross-Walk 024, D-20) — the index must
     be current against ai/manifest.json (stale detection), and the
     CG-D09 fixture sets must pass on both implementations of the
     search logic (tests/search_fixtures.py for the Python builder,
     tests/search_harness.js for site/search.js under Node — simulated
     execution, not rendered-browser testing).
 17. Verification-log mirror-direction guard (Cross-Walk 026,
     ENG-R3-04) — delegates to tests/verification_log_guard.py.
 18. Social/sharing metadata (Cross-Walk 027, CG-D57/D60) — every
     page's generated OG/Twitter/canonical block is current and the
     share image matches its generator (build_meta.py --check).
     Metadata correctness only: platform preview rendering (class F)
     is not tested here and is not claimed.
 19. Sitemap + robots (Cross-Walk 027, discovery cluster) — the
     generated sitemap lists every public page and robots.txt
     references it (build_sitemap.py --check).
 20. What's new currency + homepage first screen (Cross-Walk 027,
     D-24/CG-D61 + CG-D56) — the generated ledger blocks match the
     filing feed (build_recent.py --check), and the homepage's static
     HTML carries the front-door statement, the featured titles, and
     the publication-state labels; the D-16 pilot studies carry their
     In plain terms blocks in the library mirrors.
 21. Two-tap path (Cross-Walk 027, CG-D56/D59) — a static link-graph
     walk from index.html reaches the featured readable pages in at
     most two taps. CG-D59's no-link rule bound the UNPUBLISHED state;
     since Study 014's filing (Cross-Walk 032) the check asserts the
     published state instead: the homepage links the Study 014 article
     page, and never the library copy as a reading route. Class A
     (source inspection): a link graph is not a rendered
     task-completion test (CG-D58's test half stays open).
 22. Navigation & sidebar structure (Cross-Walk 028) — static
     preconditions for TEST-SIDEBAR-01…10.
 23. Article claim/verdict fidelity (Cross-Walk 028) — delegates to
     tests/article_fidelity_check.py.
 24. Comms envelope validator fixtures (Cross-Walk 029, COMMS-CG) —
     the extended validate_message.py must pass its valid fixtures and
     reject every negative fixture from the COMMS-CG §8 table, with
     schema conformance and body integrity reported separately.
     Delegates to tests/comms_validator_fixtures.py. Fixture execution
     against synthetic temp-dir envelopes — not a live-channel check.
 25. Evidence pages & passage explorers (Cross-Walk 035, Round 5) —
     delegates to tests/evidence_pages_check.py.
 26. Homepage audit fixes (Cross-Walk 036) — the four Calvin-approved
     fixes from the Dec 21, 2026 homepage audit hold at source level:
     exactly one h1 on the homepage (the topbar brand), the skip link
     first-focusable with its main target on every shell page, the
     favicon link + theme-color in the homepage head, and the styled
     404.html present and unlisted. Delegates to
     tests/homepage_audit_check.py. Source-level (class A); the live
     serving of the 404 and the favicon is the publishing pass's
     verification, and the rendered focus behaviour belongs to the
     CG-GR-01B battery.
 27. HTML nesting (Cross-Walk 037) — every generated .html file in the
     tree parses under stack discipline with zero misnested closes,
     stray closes, or unclosed elements. Built for the verdict-chip
     defect (chipify emitted </span> over an open <strong>, 163 times
     across 13 study articles); the check FAILS on that tree with
     exactly that census. Delegates to tests/html_nesting_check.py.
     Source-level (class A); it verifies well-nesting only and is
     never evidence for rendered classes B-F.
 28. Published checker retrievability (Cross-Walk 039) — the
     standalone stack parser of check 27 must itself be retrievable
     from the published tree, at tests/html_nesting_check.py, byte-
     identical (SHA-256) to the operative tests/html_nesting_check.py
     it is a copy of. Filed after BP-MSG-20261222-903 §5 recorded
     that an independent party could read check 27's invocation in
     the published tree but could not execute the parser from
     published material. Presence + hash only (class A).

Read-only property: every check in this suite only reads. A failed
check blocks publication without touching the last verified version
because checking never writes — the only writes in the pipeline are
the explicit build scripts, which run before the checks, never after
a failure.

Scope honesty (Cross-Walk 014, adopting Design Review 003 §2): these checks
cover the arithmetic, schema, and publication-consistency layers of
validation. They do not and cannot establish SEMANTIC accuracy — that a
verdict or a status is *right* remains the work of cross-walk review.

Exit 0 = all run checks pass. Filed under MP-26 / Cross-Walk 014 (D-23).
"""
import importlib.util
import json
import os
import re
import subprocess
import sys

# The allowlist check (7) treats a stray __pycache__/*.pyc in the tree as a
# publication violation — correctly, since the tree is the docroot. This
# script must therefore not create one itself when check 1 imports the
# generator. A cache left behind by OTHER tooling still fails check 7,
# with deletion before publication as the remedy (Cross-Walk 015).
sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE))       # sitebuild -> code -> site/
ROOT = os.path.dirname(SITE)                       # bible-project/
RESULTS = []


def report(name, status, detail=""):
    RESULTS.append((name, status))
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))


def load_generator():
    spec = importlib.util.spec_from_file_location(
        "build_data_json", os.path.join(HERE, "build_data_json.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_totals():
    name = "1. Totals reconcile (registers re-validate; data.json matches)"
    try:
        gen = load_generator()
        claim_text = open(os.path.join(ROOT, "reference", "claim-register.md"),
                          encoding="utf-8").read()
        corr_text = open(os.path.join(ROOT, "reference", "corrections-register.md"),
                         encoding="utf-8").read()
        studies, reference, printed, corrected, ref_subtotal, restatements = \
            gen.parse_claim_register(claim_text)
        corrections = gen.parse_corrections(corr_text)
    except SystemExit as e:
        report(name, "FAIL", f"register validation failed (generator exit {e.code})")
        return
    except Exception as e:  # parse error of any other kind
        report(name, "FAIL", f"register parse error: {e}")
        return
    data = json.load(open(os.path.join(SITE, "data.json"), encoding="utf-8"))
    disk_sets = {c["set"] for c in data.get("claims", [])}
    fresh_sets = {s["set"] for s in studies} | {r["set"] for r in reference}
    disk_corr = {c["id"] for c in data.get("corrections", [])}
    fresh_corr = {c["id"] for c in corrections}
    totals = data.get("claim_totals", {})
    ok = (disk_sets == fresh_sets and disk_corr == fresh_corr
          and totals.get("studies_printed", {}).get("claims") == printed[0]
          and totals.get("studies_corrected", {}).get("claims") == corrected[0]
          and totals.get("reference_base_headline_sets", {}).get("claims") == ref_subtotal[0]
          and totals.get("flagged_restatements_excluded") == restatements
          and data.get("claims") and data.get("corrections"))
    if ok:
        report(name, "PASS",
               f"{len(fresh_sets)} claim sets ({printed[0]} printed / {corrected[0]} corrected), "
               f"reference {ref_subtotal[0]}, corrections {sorted(fresh_corr)}")
    else:
        report(name, "FAIL",
               f"disk vs fresh parse differ: sets {sorted(disk_sets ^ fresh_sets)}, "
               f"corrections {sorted(disk_corr ^ fresh_corr)}, totals {totals}")


def check_tracks():
    name = "2. Tracks match (data.json vs study-tracks.md)"
    tracks_md = open(os.path.join(ROOT, "reference", "study-tracks.md"),
                     encoding="utf-8").read()
    md_ids = re.findall(r"^## (T\d)\.", tracks_md, re.M)
    data = json.load(open(os.path.join(SITE, "data.json"), encoding="utf-8"))
    data_ids = [t["id"] for t in data.get("tracks", [])]
    planned = [t["id"] for t in data.get("tracks", [])
               if t.get("status", "").startswith("planned")]
    if md_ids == data_ids and planned == ["T3"]:
        report(name, "PASS", f"tracks {data_ids}; planned split: {planned} only")
    else:
        report(name, "FAIL",
               f"study-tracks.md {md_ids} vs data.json {data_ids}; planned {planned}")


STALE_PHRASES = [
    "19 claim",            # CW012: the founding-era ledger line
    "ledger is empty",     # CW012: corrections page claim
    "Empty at founding",   # CW012: docs.html ledger labels
    "43 rules",            # CW012: superseded rules count (now 44)
    "rules (43",           # CW012: ai.html variant
    "The 43 rules",        # CW012: docs.html variant
    "five study tracks",   # CW012: founding-era track count (now six, T1–T6)
    "four study tracks",   # CW012: founding-era variant
    '"claims": []',        # CW012: empty generated arrays
    '"corrections": []',
]
SWEEP_FILES = ["index.html", "overview.html", "docs.html", "ai.html", "security.html", "progress.html", "glossary.html", "giants.html", "data.json"]


def check_terminology():
    name = "3. Corrected terminology does not return (presentation surfaces)"
    hits = []
    for rel in SWEEP_FILES:
        text = open(os.path.join(SITE, rel), encoding="utf-8", errors="ignore").read()
        # The generated What's new blocks (D-24, Cross-Walk 027) render the
        # filed recent.json feed VERBATIM — dated historical record under
        # CG-D61 provenance, like the ai/ mirrors, which this sweep has never
        # covered. Editing history to satisfy a terminology sweep would
        # falsify the record; the sweep governs the pages' own prose, so the
        # marked generated blocks are excluded here (and only here).
        text = re.sub(r"<!-- BEGIN whatsnew -->.*?<!-- END whatsnew -->", "", text, flags=re.S)
        for phrase in STALE_PHRASES:
            if phrase in text:
                hits.append(f"{rel}: {phrase!r}")
    if hits:
        report(name, "FAIL", "; ".join(hits))
    else:
        report(name, "PASS", f"{len(STALE_PHRASES)} phrases x {len(SWEEP_FILES)} surfaces, none found")


REQUIRED = ["index.html", "overview.html", "docs.html", "ai.html", "security.html",
            "progress.html", "glossary.html", "search.html", "search.js",
            "search-index.json", "investigations/ch-001.html", "theme.css",
            "giants.html", "sitemap.xml", "robots.txt", "og-image.png",
            "data.json", "recent.json", "publication.json", "ai/manifest.json", "ai/QUEUE.md",
            # Cross-Walk 033 (APR-026): the licence pair and the citation
            # file at the published-tree root.
            "LICENSE", "LICENSE-CONTENT.md", "CITATION.cff",
            "ai/reference/claim-register.md", "ai/reference/corrections-register.md",
            "ai/reference/adversarial-challenge-register.md",
            # Round 4 Phase 2 (CW028): the drawer enhancement script and
            # the thirteen article pages.
            "nav.js",
            "studies/001-enoch-and-the-canon.html",
            "studies/002-conspiracy-starters.html",
            "studies/003-language-writing-abraham.html",
            "studies/004-jubilees-and-the-canon.html",
            "studies/005-jasher-lost-and-later.html",
            "studies/006-luke-22-43-44-dossier.html",
            "studies/007-abraham-ur-dossier.html",
            "studies/008-erasmus-johannine-comma.html",
            "studies/009-ending-of-mark.html",
            "studies/010-pericope-adulterae.html",
            "studies/011-canon-list-comparison.html",
            "studies/012-geneva-bible-1560.html",
            "studies/013-ethiopian-bible-81-books.html",
            # Round 5 (Cross-Walk 035): the D-17 evidence pages and
            # the D-21 passage explorers.
            "evidence/sinaiticus-1john5.html",
            "evidence/vaticanus-1john5.html",
            "evidence/vaticanus-mark16.html",
            "evidence/1john5-explorer.html",
            "evidence/mark16-explorer.html",
            # Homepage audit fixes (Cross-Walk 036): the styled error
            # page and the build-generated browser icon.
            "404.html", "favicon.png"]


def check_pages():
    name = "4. Required pages exist"
    missing = [r for r in REQUIRED if not os.path.exists(os.path.join(SITE, r))]
    if missing:
        report(name, "FAIL", f"missing: {missing}")
    else:
        report(name, "PASS", f"{len(REQUIRED)} required paths present")


def check_links():
    name = "5. Internal links resolve (check_links.py)"
    proc = subprocess.run([sys.executable, os.path.join(HERE, "check_links.py")],
                          capture_output=True, text=True)
    out = proc.stdout.strip()
    if proc.returncode == 0:
        report(name, "PASS", out)
    else:
        report(name, "FAIL", out)


CRED_PATTERNS = {
    "github-token (ghp_/gho_/ghu_/ghs_/ghr_)": re.compile(r"gh[opusr]_[A-Za-z0-9]{20,}"),
    "github fine-grained PAT": re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    "aws access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "bearer token": re.compile(r"Bearer [A-Za-z0-9._\-]{20,}"),
    "slack token": re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
}
TEXT_EXTS = (".html", ".md", ".json", ".css", ".txt", ".csv", ".py")


def check_credentials():
    name = "6. No credential-shaped strings in public artefacts"
    findings = []
    for root, _, names in os.walk(SITE):
        for n in names:
            if not n.endswith(TEXT_EXTS):
                continue
            p = os.path.join(root, n)
            rel = os.path.relpath(p, SITE)
            for i, line in enumerate(open(p, encoding="utf-8", errors="ignore"), 1):
                for label, pat in CRED_PATTERNS.items():
                    if pat.search(line):
                        # file + pattern name + line only; the matched
                        # text is never printed.
                        findings.append(f"{rel}:{i} [{label}]")
    data_text = open(os.path.join(SITE, "data.json"), encoding="utf-8").read()
    if "token" in data_text.lower():
        findings.append("data.json [CW012 regression: 'token' reference present]")
    if findings:
        report(name, "FAIL", "; ".join(findings))
    else:
        report(name, "PASS",
               f"{len(CRED_PATTERNS)} credential patterns swept over the site tree; "
               "data.json carries no 'token' reference")


# ".png" (the generated share image) and ".xml" (the generated sitemap)
# added deliberately at Cross-Walk 027 (Round 4 sharing/discovery
# clusters), with "sitemap.xml" and "robots.txt" as named files.
# "LICENSE" and "CITATION.cff" added deliberately at Cross-Walk 033
# (APR-026 licence application): the repo-root licence file carries no
# extension, and the citation file's .cff extension is its schema's own.
ALLOW_TOP_NAMES = {"_headers", ".nojekyll", "sitemap.xml", "robots.txt",
                   "LICENSE", "CITATION.cff"}
ALLOW_TOP_EXTS = {".html", ".css", ".js", ".json", ".md", ".png", ".xml"}
ALLOW_DIR_EXTS = {
    "ai": {".md", ".json", ".csv", ".jpg", ".jpeg", ".png"},
    # ".tmpl" added deliberately at Cross-Walk 019 (D-39): the shared
    # block templates live under code/sitebuild/templates/.
    "code": {".py", ".md", ".json", ".tmpl"},
    "docs": {".md"},
    # Deliberate extension at Cross-Walk 016 (D-36): reader-friendly
    # investigation pages live under investigations/ as .html only.
    "investigations": {".html"},
    # Deliberate extension at Cross-Walk 028 (Round 4 Phase 2): the
    # readable article pages live under studies/ as .html only.
    "studies": {".html"},
    # Deliberate extension at Cross-Walk 035 (Round 5): the D-17
    # evidence pages and D-21 passage explorers live under evidence/
    # as .html only.
    "evidence": {".html"},
    # Deliberate extension at Cross-Walk 039: the standalone check-27
    # parser is published under tests/ as .py so an independent party
    # can retrieve and execute it from the published tree (903 §5).
    "tests": {".py"},
    # Deliberate extension at the Dec 29, 2026 pilot-discipline adoption:
    # the comms tripwire workflow lives under .github/workflows/ as .yml
    # (tripwire only — it gates nothing). The check keys on the top
    # directory, so this admits .yml anywhere under .github/; the tree
    # carries exactly one such file and the regression count is watched.
    ".github": {".yml"},
}


def check_allowlist():
    name = "7. Public-file allowlist (fail-closed; Cross-Walk 015, S-05)"
    violations = []
    count = 0
    for root, _, names in os.walk(SITE):
        for n in names:
            p = os.path.join(root, n)
            rel = os.path.relpath(p, SITE)
            count += 1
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
    if violations:
        report(name, "FAIL", "; ".join(sorted(violations)))
    else:
        report(name, "PASS",
               f"{count} files, all inside the allowlisted classes "
               f"(top-level names {sorted(ALLOW_TOP_NAMES)}, top-level types "
               f"{sorted(ALLOW_TOP_EXTS)}, directories {sorted(ALLOW_DIR_EXTS)})")


def check_fixtures():
    name = "9. Security fixture self-tests (S-10; fabricated faults, reported separately)"
    proc = subprocess.run([sys.executable, os.path.join(HERE, "fixture_tests.py")],
                          capture_output=True, text=True)
    print("\n--- fixture self-test detail (fixture_tests.py) ---")
    print(proc.stdout.strip())
    if proc.stderr.strip():
        print(proc.stderr.strip())
    print("--- end fixture detail ---\n")
    if proc.returncode == 0:
        report(name, "PASS", "every fixture fault caught; every real-tree check clean")
    else:
        report(name, "FAIL", "a fixture fault was missed or the real tree failed a check "
                             "(see fixture detail above)")


def check_shared_blocks():
    name = "10. Shared blocks match the D-39 templates (build_site.py --check)"
    proc = subprocess.run([sys.executable, os.path.join(HERE, "build_site.py"),
                           "--check"], capture_output=True, text=True)
    out = proc.stdout.strip()
    if proc.returncode == 0:
        report(name, "PASS", out)
    else:
        report(name, "FAIL", out or proc.stderr.strip())


def check_feed_harness():
    name = ("11. Feed state machine — simulated execution "
            "(tests/feed_harness.js; NOT rendered testing)")
    node = subprocess.run(["which", "node"], capture_output=True, text=True)
    if node.returncode != 0:
        report(name, "SKIP", "node not available in this environment")
        return
    harness = os.path.join(ROOT, "tests", "feed_harness.js")
    proc = subprocess.run(["node", harness], capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", f"all scenarios pass ({summary})")
    else:
        report(name, "FAIL", f"harness exit {proc.returncode}: {summary}")


def check_build_site_fixtures():
    name = "12. Shared-marker discipline (tests/build_site_fixtures.py)"
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "build_site_fixtures.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"fixture exit {proc.returncode}: {summary}")


def check_verify_fixtures():
    name = "13. Publication-verifier known-answers (tests/verify_publication_fixtures.py)"
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "verify_publication_fixtures.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"fixture exit {proc.returncode}: {summary}")


def check_svg_text():
    name = "14. SVG text-extraction integrity — CG-D15 (tests/svg_text_check.py)"
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "svg_text_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"svg text exit {proc.returncode}: {summary}")


def check_claim_accounting():
    name = "15. Claim-accounting validator — CG-ACC-001/CG-D21 (tests/claim_accounting_check.py)"
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "claim_accounting_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"claim accounting exit {proc.returncode}: {summary}")


def check_search():
    name = "16. Search index + fixtures — D-20 (build_search_index.py --check; tests/search_fixtures.py; tests/search_harness.js)"
    problems = []
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "build_search_index.py"), "--check"],
        capture_output=True, text=True)
    if proc.returncode != 0:
        problems.append("index stale: " + (proc.stdout.strip().splitlines() or [""])[0])
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "search_fixtures.py")],
        capture_output=True, text=True)
    if proc.returncode != 0:
        tail = [l for l in proc.stdout.strip().splitlines() if "FAIL" in l]
        problems.append("python fixtures: " + "; ".join(tail[:3]))
    node = subprocess.run(["node", "--version"], capture_output=True, text=True)
    if node.returncode != 0:
        report(name, "SKIP" if not problems else "FAIL",
               "node unavailable for the JS harness" +
               ("; " + "; ".join(problems) if problems else ""))
        return
    proc = subprocess.run(
        ["node", os.path.join(ROOT, "tests", "search_harness.js")],
        capture_output=True, text=True)
    if proc.returncode != 0:
        tail = [l for l in proc.stdout.strip().splitlines() if "FAIL" in l]
        problems.append("node harness: " + "; ".join(tail[:3]))
    if problems:
        report(name, "FAIL", "; ".join(problems))
    else:
        report(name, "PASS", "index current vs manifest; CG-D09 fixtures pass "
                             "(python + node harness, simulated execution)")


def check_log_guard():
    name = "17. Verification-log mirror-direction guard — ENG-R3-04 (tests/verification_log_guard.py)"
    proc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tests", "verification_log_guard.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"guard exit {proc.returncode}: {summary}")


def _delegate(script, *args):
    proc = subprocess.run([sys.executable, os.path.join(HERE, script), *args],
                          capture_output=True, text=True)
    out = (proc.stdout.strip().splitlines() or [""])[-1]
    return proc.returncode, out


def check_meta():
    name = "18. Social/sharing metadata — CG-D57/D60 (build_meta.py --check)"
    rc, out = _delegate("build_meta.py", "--check")
    if rc == 0:
        report(name, "PASS", out)
    else:
        report(name, "FAIL", out)


def check_sitemap():
    name = "19. Sitemap + robots — discovery cluster (build_sitemap.py --check)"
    rc, out = _delegate("build_sitemap.py", "--check")
    if rc == 0:
        report(name, "PASS", out)
    else:
        report(name, "FAIL", out)


def check_frontdoor():
    name = ("20. What's new currency + homepage first screen — D-24/CG-D61, "
            "CG-D56 (build_recent.py --check; static content)")
    problems = []
    rc, out = _delegate("build_recent.py", "--check")
    if rc != 0:
        problems.append("ledger drift: " + out)
    index = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    for needle in ("This project checks what the Bible's oldest manuscripts "
                   "actually say",
                   "The Book of Giants — what survives of a lost book",
                   "The Ethiopian Bible and the 81-Book Canon",
                   "The 1560 Geneva Bible",
                   "The Torah and Its Witnesses",
                   # Cross-Walk 032: Study 014 is filed — the card's
                   # state needle is its filed verdict line, replacing
                   # the pre-filing "Forthcoming" needle.
                   "18 claims graded — 7 hold up, 3 partly hold, "
                   "8 don't hold, 0 can't verify",
                   "Start here"):
        if needle not in index:
            problems.append(f"homepage missing: {needle[:50]!r}")
    for study in ("001-enoch-and-the-canon", "012-geneva-bible-1560",
                  "013-ethiopian-bible-81-books"):
        text = open(os.path.join(SITE, "ai", "studies", study + ".md"),
                    encoding="utf-8").read()
        if "In plain terms" not in text:
            problems.append(f"D-16 block missing in ai/studies/{study}.md")
    # Round 4 Phase 2 (CW028): D-16 extended to ALL thirteen studies —
    # every article page carries its plain-terms block. Study 014
    # (Cross-Walk 032) joins the list: fourteen studies.
    for slug in ("001-enoch-and-the-canon", "002-conspiracy-starters",
                 "003-language-writing-abraham", "004-jubilees-and-the-canon",
                 "005-jasher-lost-and-later", "006-luke-22-43-44-dossier",
                 "007-abraham-ur-dossier", "008-erasmus-johannine-comma",
                 "009-ending-of-mark", "010-pericope-adulterae",
                 "011-canon-list-comparison", "012-geneva-bible-1560",
                 "013-ethiopian-bible-81-books",
                 "014-torah-five-books-witnesses"):
        text = open(os.path.join(SITE, "studies", slug + ".html"),
                    encoding="utf-8").read()
        if 'id="plain-terms"' not in text:
            problems.append(f"D-16 plain-terms block missing in "
                            f"studies/{slug}.html")
    if problems:
        report(name, "FAIL", "; ".join(problems))
    else:
        report(name, "PASS", "ledger blocks match the feed; the static "
                             "homepage carries the front door; D-16 pilot "
                             "blocks present in all three study mirrors")


HREF = re.compile(r'href="([^"#]+)(?:#[^"]*)?"')


def _local_links(rel):
    p = os.path.join(SITE, rel)
    if not os.path.exists(p) or not rel.endswith((".html", ".md")):
        return []
    text = open(p, encoding="utf-8", errors="ignore").read()
    if rel.endswith(".md"):
        raw = re.findall(r"\]\(([^)\s]+)\)", text) + HREF.findall(text)
    else:
        raw = HREF.findall(text)
    out = []
    base = os.path.dirname(rel)
    for h in raw:
        if h.startswith(("http://", "https://", "mailto:", "//")):
            continue
        t = os.path.normpath(os.path.join(base, h)) if base else h
        out.append(t)
    return out


def check_two_tap():
    name = ("21. Two-tap path — CG-D56/D59 (static link graph; class A, "
            "not a rendered task test)")
    targets = {"giants.html": None,
               # Round 4 Phase 2 (CW028): the two-tap rule now
               # terminates at a real article page.
               "studies/001-enoch-and-the-canon.html": None,
               "studies/012-geneva-bible-1560.html": None,
               "studies/013-ethiopian-bible-81-books.html": None,
               # Study 014 filed (Cross-Walk 032): its article page
               # joins the two-tap targets.
               "studies/014-torah-five-books-witnesses.html": None,
               # Round 5 (CW035): the evidence entry point on the
               # homepage puts the D-17/D-21 pages within two taps.
               "evidence/vaticanus-mark16.html": None,
               "evidence/1john5-explorer.html": None,
               "ai/studies/001-enoch-and-the-canon.md": None}
    frontier = {"index.html": 0}
    seen = dict(frontier)
    for depth in (1, 2):
        nxt = {}
        for node in [n for n, d in seen.items() if d == depth - 1]:
            for t in _local_links(node):
                if t not in seen and os.path.exists(os.path.join(SITE, t)):
                    nxt[t] = depth
        seen.update(nxt)
    problems = []
    for t in targets:
        if t not in seen:
            problems.append(f"not reachable in ≤2 taps: {t}")
    index = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    # CG-D59, published-state form (Cross-Walk 032): Study 014 is
    # filed, so the homepage must link its ARTICLE page; a link to the
    # library copy (ai/studies/014…) as the reading route still fails.
    if "studies/014-torah-five-books-witnesses.html" not in index:
        problems.append("homepage does not link the PUBLISHED Study 014 "
                        "article page (CG-D59 published-state violation)")
    if "ai/studies/014" in index:
        problems.append("homepage links the Study 014 library copy "
                        "instead of its article page (CG-D59 violation)")
    if problems:
        report(name, "FAIL", "; ".join(problems))
    else:
        report(name, "PASS", "giants + the Study 001/012/013/014 ARTICLE "
                             "pages (and the 001 library copy) reachable "
                             "in ≤2 taps from the homepage's static links; "
                             "Study 014 linked in its published state")


# Round 4 Phase 2 (CW028) — the navigation structure the Phase 1 build
# lacked. These are STATIC (class A) preconditions for the sidebar
# battery TEST-SIDEBAR-01…10, which ChatGPT executes reproducibly
# under CG-GR-01A; nothing here is a rendered-behaviour pass.
ARTICLE_SLUGS = ["001-enoch-and-the-canon", "002-conspiracy-starters",
                 "003-language-writing-abraham",
                 "004-jubilees-and-the-canon", "005-jasher-lost-and-later",
                 "006-luke-22-43-44-dossier", "007-abraham-ur-dossier",
                 "008-erasmus-johannine-comma", "009-ending-of-mark",
                 "010-pericope-adulterae", "011-canon-list-comparison",
                 "012-geneva-bible-1560", "013-ethiopian-bible-81-books",
                 "014-torah-five-books-witnesses"]
ALL_PAGES = (["index.html", "overview.html", "docs.html", "ai.html",
              "security.html", "progress.html", "glossary.html",
              "search.html", "giants.html", "investigations/ch-001.html",
              # Round 5 (Cross-Walk 035): D-17 evidence pages + D-21
              # passage explorers carry the same shell discipline.
              "evidence/sinaiticus-1john5.html",
              "evidence/vaticanus-1john5.html",
              "evidence/vaticanus-mark16.html",
              "evidence/1john5-explorer.html",
              "evidence/mark16-explorer.html"]
             + [f"studies/{s}.html" for s in ARTICLE_SLUGS])
# First-heading budget: measured on the built tree at CW028 — the worst
# page (index.html) reaches its first heading (h1–h3) at element 8 of
# <main>; articles at 5; most pages at 2. Budget 12 leaves headroom
# without letting navigation creep back into the content flow. The
# drawer is position:fixed (out of flow, zero content space when
# closed), so the count runs over <main>'s own elements only.
FIRST_HEADING_BUDGET = 12
TAG_RE = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)[^>]*?(/?)>")


def check_nav_sidebar():
    name = ("22. Navigation & sidebar structure — Cycle 18 / CG-D86–D88 "
            "(static preconditions for TEST-SIDEBAR-01…10; class A)")
    problems = []
    for rel in ALL_PAGES:
        text = open(os.path.join(SITE, rel), encoding="utf-8").read()
        body = text[text.index("<body>"):]
        if body.count('class="topbar"') != 1:
            problems.append(f"{rel}: topbar count != 1")
        if body.count('class="drawer"') != 1:
            problems.append(f"{rel}: drawer count != 1")
        if 'nav class="main"' in body:
            problems.append(f"{rel}: legacy nav.main still present")
        if 'header class="site"' in body:
            problems.append(f"{rel}: masthead still present")
        if 'class="main views-nav"' in body:
            problems.append(f"{rel}: legacy tab bar still present")
        if not (body.index('class="topbar"') < body.index("<main")):
            problems.append(f"{rel}: topbar does not precede main")
        for m in re.finditer(r'<details class="dgroup"([^>]*)>', body):
            if " open" in m.group(1) or m.group(1).strip() == "open":
                problems.append(f"{rel}: a catalogue group is open "
                                "by default")
        seg = body[body.index("<main"):]
        count, first = 0, None
        for m in TAG_RE.finditer(seg):
            if m.group(1):
                continue
            count += 1
            if m.group(2).lower() in ("h1", "h2", "h3"):
                first = count
                break
        if first is None or first > FIRST_HEADING_BUDGET:
            problems.append(f"{rel}: first heading at element {first} "
                            f"(budget {FIRST_HEADING_BUDGET})")
        # every legacy catalogue destination survives in the drawer
        drawer = body[body.index('class="drawer"'):]
        for dest in ("overview.html", "docs.html", "search.html",
                     "glossary.html", "giants.html", "progress.html",
                     "ai.html", "security.html", "ai/README.md",
                     "ai/QUEUE.md", "investigations/ch-001.html",
                     "studies/001-enoch-and-the-canon.html",
                     "studies/013-ethiopian-bible-81-books.html",
                     "evidence/sinaiticus-1john5.html",
                     "evidence/vaticanus-1john5.html",
                     "evidence/vaticanus-mark16.html",
                     "evidence/1john5-explorer.html",
                     "evidence/mark16-explorer.html"):
            if dest not in drawer:
                problems.append(f"{rel}: drawer missing destination "
                                f"{dest}")
    if problems:
        report(name, "FAIL", "; ".join(problems[:8]))
    else:
        report(name, "PASS", "one slim topbar before main on all 28 "
                             "pages; the full catalogue sits inside the "
                             "closed-by-default drawer; no legacy nav or "
                             "masthead remains; first heading within "
                             f"{FIRST_HEADING_BUDGET} elements of main "
                             "on every page")


def check_article_fidelity():
    name = ("23. Article claim/verdict fidelity — Cycle 18 "
            "(tests/article_fidelity_check.py; class A)")
    proc = subprocess.run(
        [sys.executable,
         os.path.join(ROOT, "tests", "article_fidelity_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL",
               f"article fidelity exit {proc.returncode}: {summary}")


def check_comms_validator():
    name = ("24. Comms envelope validator fixtures — CW029 / COMMS-CG "
            "(tests/comms_validator_fixtures.py)")
    proc = subprocess.run(
        [sys.executable,
         os.path.join(ROOT, "tests", "comms_validator_fixtures.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL", f"validator fixtures exit {proc.returncode}: {summary}")


def check_evidence_pages():
    name = ("25. Evidence pages & passage explorers — Round 5 / CW035 "
            "(tests/evidence_pages_check.py; class A)")
    proc = subprocess.run(
        [sys.executable,
         os.path.join(ROOT, "tests", "evidence_pages_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL",
               f"evidence pages exit {proc.returncode}: {summary}")


def check_homepage_audit():
    name = ("26. Homepage audit fixes — Cross-Walk 036 "
            "(tests/homepage_audit_check.py; class A)")
    proc = subprocess.run(
        [sys.executable,
         os.path.join(ROOT, "tests", "homepage_audit_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL",
               f"homepage audit exit {proc.returncode}: {summary}")


def check_html_nesting():
    name = ("27. HTML nesting — Cross-Walk 037 "
            "(tests/html_nesting_check.py; class A)")
    proc = subprocess.run(
        [sys.executable,
         os.path.join(ROOT, "tests", "html_nesting_check.py")],
        capture_output=True, text=True)
    tail = proc.stdout.strip().splitlines()
    summary = tail[-1] if tail else ""
    if proc.returncode == 0:
        report(name, "PASS", summary)
    else:
        report(name, "FAIL",
               f"html nesting exit {proc.returncode}: {summary}")


def check_published_checker():
    name = ("28. Published checker retrievability — Cross-Walk 039 "
            "(site/tests/html_nesting_check.py byte-identical to the "
            "operative parser; class A)")
    operative = os.path.join(ROOT, "tests", "html_nesting_check.py")
    published = os.path.join(SITE, "tests", "html_nesting_check.py")
    if not os.path.isfile(published):
        report(name, "FAIL", "site/tests/html_nesting_check.py missing "
                             "from the published tree")
        return
    import hashlib
    def digest(p):
        return hashlib.sha256(open(p, "rb").read()).hexdigest()
    op, pub = digest(operative), digest(published)
    if op == pub:
        report(name, "PASS", f"published copy present, SHA-256 {pub} "
                             f"MATCHES the operative parser")
    else:
        report(name, "FAIL", f"published copy SHA-256 {pub} != operative "
                             f"{op} — the retrievable parser has drifted "
                             f"from the one check 27 runs")


def main():
    print("D-23 PRE-PUBLISH REGRESSION CHECKS — mechanically testable subset")
    print("(semantic accuracy is not machine-checkable; it stays with cross-walk review)\n")
    check_totals()
    check_tracks()
    check_terminology()
    check_pages()
    check_links()
    check_credentials()
    check_allowlist()
    report("8. Both hosts serve the intended revision; canonical-host headers arrive", "SKIP",
           "publishing-pass check under Rule 38; not runnable from the source tree. "
           "Live variant (run by the publishing pass after deploy): fetch one ai/ file "
           "from each host and compare its SHA-256 to ai/manifest.json; curl -sI the "
           "canonical host and compare Content-Security-Policy, Strict-Transport-Security, "
           "X-Frame-Options, X-Content-Type-Options and Referrer-Policy against site/_headers")
    check_fixtures()
    check_shared_blocks()
    check_feed_harness()
    check_build_site_fixtures()
    check_verify_fixtures()
    check_svg_text()
    check_claim_accounting()
    check_search()
    check_log_guard()
    check_meta()
    check_sitemap()
    check_frontdoor()
    check_two_tap()
    check_nav_sidebar()
    check_article_fidelity()
    check_comms_validator()
    check_evidence_pages()
    check_homepage_audit()
    check_html_nesting()
    check_published_checker()
    failed = [n for n, s in RESULTS if s == "FAIL"]
    print(f"\nSummary: {sum(1 for _, s in RESULTS if s == 'PASS')} PASS, "
          f"{len(failed)} FAIL, {sum(1 for _, s in RESULTS if s == 'SKIP')} SKIP")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
