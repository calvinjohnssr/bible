#!/usr/bin/env python3
"""fixture_tests.py — S-10 known-answer tests for the security checks.

Runs the shared checks in security_checks.py twice over:

  * against the isolated fabricated fixtures in tests/fixtures/ — every
    fixture carries exactly one invented fault, and its check MUST fail
    there (a check that cannot fail is not a check);
  * against the real site tree — every check MUST pass there.

Fixture results are reported separately from tree results. All values in
the fixtures are fabricated; no real credential or personal information
is used (Security Review 002 §4). Everything here is read-only.

Usage: python3 fixture_tests.py   (exit 0 = all expectations met)
Wired into check_regression.py as its check 9 (Cross-Walk 016).
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE))       # sitebuild -> code -> site/
ROOT = os.path.dirname(SITE)                        # bible-project/
FIXTURES = os.path.join(ROOT, "tests", "fixtures")

spec = importlib.util.spec_from_file_location(
    "security_checks", os.path.join(HERE, "security_checks.py"))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)

RESULTS = []


def expect(name, findings, want_fail, where):
    """findings: list of problem strings. want_fail: the check MUST find
    problems (fixture) or MUST find none (real tree)."""
    got_fail = len(findings) > 0
    ok = got_fail == want_fail
    RESULTS.append(ok)
    verdict = "PASS" if ok else "FAIL"
    if want_fail:
        detail = (f"check caught the fault: {findings[0]}" if got_fail
                  else "check MISSED the fixture fault")
    else:
        detail = ("clean" if not got_fail
                  else f"unexpected findings: {'; '.join(findings[:3])}")
    print(f"[{verdict}] {name} @ {where} — {detail}")


def main():
    print("S-10 FIXTURE SELF-TESTS — fabricated faults; fixture results are "
          "reported separately from tree results\n")
    cases = [
        ("allowlist", "unexpected-file",
         lambda root: sc.allowlist_violations(root)),
        ("credential sweep", "credential-string",
         lambda root: sc.credential_findings(root)),
        ("unsafe content (SR-1)", "unsafe-html",
         lambda root: sc.unsafe_content_findings(root)),
        ("security configuration", "missing-security-config",
         lambda root: sc.security_config_findings(root)),
    ]
    for label, dirname, fn in cases:
        expect(label, fn(os.path.join(FIXTURES, dirname)), True, f"fixture {dirname}/")
        expect(label, fn(SITE), False, "real site tree")
    # Data-file cases take a path / a whole mini-tree of their own shape.
    expect("data self-consistency",
           sc.data_self_consistency(os.path.join(FIXTURES, "malformed-data", "data.json")),
           True, "fixture malformed-data/")
    expect("data self-consistency",
           sc.data_self_consistency(os.path.join(SITE, "data.json")),
           False, "real site tree")
    expect("publication consistency",
           sc.publication_consistency(os.path.join(FIXTURES, "stale-metadata")),
           True, "fixture stale-metadata/")
    expect("publication consistency",
           sc.publication_consistency(SITE),
           False, "real site tree")
    bad = RESULTS.count(False)
    print(f"\nFixture self-tests: {len(RESULTS) - bad}/{len(RESULTS)} expectations met")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
