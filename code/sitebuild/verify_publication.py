#!/usr/bin/env python3
"""verify_publication.py — ENG-03 post-deployment verification (Cross-Walk 019).

Run BY THE PUBLISHING PASS after each deployment (Rule 38; it is the
live variant of check_regression.py's check 8). For each host it:

  * fetches the required routes and records their HTTP status;
  * fetches a sample of ai/ library files and SHA-256-compares them
    against the LOCAL ai/manifest.json (the source revision);
  * fetches the host's own ai/manifest.json and compares its digest to
    publication.json's source_revision (the deployed bundle is the
    intended bundle);
  * on the canonical host, compares the security response headers
    against site/_headers.

With --append it appends ONE immutable entry to the publication
verification log (reference/publication-verification-log.md). Entries
are never edited after the fact: a failed or incomplete verification
stays visible, and a re-verification is a new entry. The build-time
artifact publication.json is NEVER modified by this script —
deployment_verified_utc stays null there by design (S-09/D-35); the
verification lives here, in the log, where a later fact belongs.

Usage:
  python3 verify_publication.py [--cf URL] [--gh URL]
                                [--site DIR] [--log PATH] [--append]
                                [--label TEXT]
Defaults: the two production hosts. For a dry run, point both hosts at
a local server and pass a --label beginning "DEMONSTRATION".
"""
import argparse
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
ROOT = SITE.parent

ROUTES = ["", "overview.html", "docs.html", "ai.html", "security.html",
          "progress.html", "investigations/ch-001.html",
          "data.json", "publication.json", "recent.json",
          "ai/manifest.json", "ai/QUEUE.md"]
SAMPLE_FILES = ["ai/reference/claim-register.md",
                "ai/reference/corrections-register.md",
                "ai/reference/adversarial-challenge-register.md"]
HEADER_KEYS = ["content-security-policy", "strict-transport-security",
               "x-frame-options", "x-content-type-options", "referrer-policy"]


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bp-verify/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), b""
    except Exception as e:
        return None, {}, f"ERROR: {e}".encode()


def expected_headers():
    text = (SITE / "_headers").read_text(encoding="utf-8")
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if ":" in line and not line.startswith(("/*", "#")):
            k, v = line.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def verify_host(name, base, manifest, pub, want_headers):
    base = base.rstrip("/")
    lines, ok = [], True
    for route in ROUTES:
        status, _, _ = fetch(f"{base}/{route}" if route else base + "/")
        good = status == 200
        ok = ok and good
        lines.append(f"route /{route or ''} -> {status}")
    for rel in SAMPLE_FILES:
        status, _, body = fetch(f"{base}/{rel}")
        entry = next((f for f in manifest["files"] if f["path"] == rel[len('ai/'):]), None)
        if status != 200 or entry is None:
            ok = False
            lines.append(f"{rel} -> {status} (no comparison possible)")
            continue
        digest = hashlib.sha256(body).hexdigest()
        good = digest == entry["sha256"]
        ok = ok and good
        lines.append(f"{rel} sha256 {'MATCH' if good else 'MISMATCH'} vs manifest")
    status, _, body = fetch(f"{base}/ai/manifest.json")
    if status == 200:
        digest = hashlib.sha256(body).hexdigest()
        good = digest == pub["source_revision"]["manifest_sha256"]
        ok = ok and good
        lines.append(f"host manifest digest {'MATCH' if good else 'MISMATCH'} "
                     f"vs publication.json source_revision")
    else:
        ok = False
        lines.append(f"host ai/manifest.json -> {status}")
    if want_headers:
        _, headers, _ = fetch(base + "/")
        lower = {k.lower(): v for k, v in headers.items()}
        exp = expected_headers()
        for k in HEADER_KEYS:
            got = lower.get(k)
            want = exp.get(k)
            if want is None:
                lines.append(f"header {k}: not in _headers (skipped)")
            elif got is None:
                ok = False
                lines.append(f"header {k}: ABSENT on host")
            else:
                good = got.strip() == want
                ok = ok and good
                lines.append(f"header {k}: {'MATCH' if good else 'DIFFERS'}")
    return ok, lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cf", default="https://bible-project-ahh.pages.dev")
    ap.add_argument("--gh", default="https://calvinjohnssr.github.io/bible")
    ap.add_argument("--log", default=str(ROOT / "reference" / "publication-verification-log.md"))
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--label", default="")
    args = ap.parse_args()

    manifest = json.loads((SITE / "ai" / "manifest.json").read_text(encoding="utf-8"))
    pub = json.loads((SITE / "publication.json").read_text(encoding="utf-8"))
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    results = {}
    for name, base, headers in (("Cloudflare Pages (canonical)", args.cf, True),
                                ("GitHub Pages (mirror)", args.gh, False)):
        ok, lines = verify_host(name, base, manifest, pub, headers)
        results[name] = (base, ok, lines)
        print(f"== {name} ({base}): {'PASS' if ok else 'FAIL'}")
        for ln in lines:
            print("   " + ln)

    if args.append:
        log = Path(args.log)
        existing = log.read_text(encoding="utf-8") if log.exists() else ""
        n = existing.count("\n## Entry ") + (1 if existing.startswith("## Entry ") else 0) + 1
        out = [f"\n## Entry {n} — {stamp}" + (f" — {args.label}" if args.label else ""), ""]
        out.append(f"- **Source revision:** ai-library manifest SHA-256 "
                   f"`{pub['source_revision']['manifest_sha256']}` over "
                   f"{pub['source_revision']['manifest_file_count']} files.")
        out.append(f"- **Publication revision:** built {pub['publication_built_utc']} "
                   f"(publication.json); research data generated "
                   f"{pub['research_data_generated_utc']}.")
        for name, (base, ok, lines) in results.items():
            out.append(f"- **Host verified:** {name} — {base}")
            out.append(f"- **Result:** {'PASS' if ok else 'FAIL'}")
            out.append("- **Files / routes checked:** " + "; ".join(lines))
        out.append("- **Verification method:** live HTTP retrieval by "
                   "verify_publication.py (route status; SHA-256 of sampled "
                   "library files vs the local manifest; host manifest digest "
                   "vs publication.json; canonical-host response headers vs "
                   "site/_headers).")
        out.append("- **Outstanding limitations:** rendered-browser testing "
                   "not performed (D-07/D-26 outstanding); sampled files "
                   "only, not the full library; header comparison covers "
                   "the canonical host — the mirror cannot set response "
                   "headers (platform limit, Audit 001).")
        out.append("")
        with log.open("a", encoding="utf-8") as f:
            f.write("\n".join(out))
        print(f"\nentry {n} appended to {log}")
    return 0 if all(ok for _, ok, _ in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
