#!/usr/bin/env python3
"""verify_publication.py — ENG-03 post-deployment verification (Cross-Walk 019).

Run BY THE PUBLISHING PASS after each deployment (Rule 38; it is the
live variant of check_regression.py's check 8). For each host it:

  * fetches the required routes and records their HTTP status AND
    their redirect chain (a redirect is reported, never silently
    absorbed: the chain is printed with the route's result);
  * checks CONTENT IDENTITY per route (Cross-Walk 020): a 200 must
    contain the route's expected content needle, and .json routes must
    parse as JSON — a generic or foreign 200 page FAILS, however
    healthy its status;
  * fetches a sample of ai/ library files and SHA-256-compares them
    against the LOCAL ai/manifest.json (the source revision);
  * fetches the host's own ai/manifest.json and compares its digest to
    publication.json's source_revision (the deployed bundle is the
    intended bundle);
  * fetches the host's own publication.json and compares its source
    revision and build stamp against the LOCAL publication.json — a
    divergent host record is a stale or foreign publication and FAILS;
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
                                [--label TEXT] [--full]
Defaults: the two production hosts. For a dry run, point both hosts at
a local server and pass a --label beginning "DEMONSTRATION".

--full replaces the three-file sample with a complete
manifest-to-publication integrity check: every file in the local
manifest is fetched from the host and SHA-256-compared (Cross-Walk
020, answering the standing sampled-vs-exhaustive distinction: the
default run is a SAMPLE and is always described as one; --full is
the periodic complete check).
"""
import argparse
import hashlib
import json
import sys
import urllib.error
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

# Content-identity needles (Cross-Walk 020): the exact strings a route's
# body must contain for its 200 to count as the intended page. Derived
# from the pages' own titles/headings at filing; a redesign that changes
# a heading must update the needle in the same pass, or this check fails
# loudly rather than passing a stranger's page.
NEEDLES = {
    "": ["The Bible Project"],
    "overview.html": ["The Project at a Glance"],
    "docs.html": ["Document Library"],
    "ai.html": ["For AI Readers"],
    "security.html": ["Security &amp; Integrity"],
    "progress.html": ["Project Progress"],
    "investigations/ch-001.html": ["Investigation CH-001"],
    "ai/QUEUE.md": ["MP-01"],
}
JSON_ROUTES = {"data.json", "recent.json", "publication.json", "ai/manifest.json"}


class _RecordingRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Records every redirect hop so the chain is reported, not absorbed."""

    def __init__(self):
        self.hops = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.hops.append(code)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url):
    """Returns (status, headers, body, redirect_codes)."""
    handler = _RecordingRedirectHandler()
    opener = urllib.request.build_opener(handler)
    req = urllib.request.Request(url, headers={"User-Agent": "bp-verify/1.0"})
    try:
        with opener.open(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read(), handler.hops
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), b"", handler.hops
    except Exception as e:
        return None, {}, f"ERROR: {e}".encode(), handler.hops


def expected_headers():
    text = (SITE / "_headers").read_text(encoding="utf-8")
    out = {}
    for line in text.splitlines():
        line = line.strip()
        if ":" in line and not line.startswith(("/*", "#")):
            k, v = line.split(":", 1)
            out[k.strip().lower()] = v.strip()
    return out


def verify_host(name, base, manifest, pub, want_headers, full=False):
    base = base.rstrip("/")
    lines, ok = [], True
    host_pub_body = None
    for route in ROUTES:
        status, _, body, hops = fetch(f"{base}/{route}" if route else base + "/")
        good = status == 200
        detail = f"route /{route or ''} -> {status}"
        if hops:
            detail += f" (redirects followed: {' -> '.join(map(str, hops))})"
        if good and route in NEEDLES:
            text = body.decode("utf-8", errors="replace")
            for needle in NEEDLES[route]:
                if needle not in text:
                    good = False
                    detail += f" but content needle MISSING ({needle!r})"
        if good and route in JSON_ROUTES:
            try:
                json.loads(body.decode("utf-8"))
            except Exception:
                good = False
                detail += " but body is not valid JSON"
        if route == "publication.json" and status == 200:
            host_pub_body = body
        ok = ok and good
        lines.append(detail)
    # Host publication record must be THIS publication (CW020): a host
    # serving an older or foreign publication.json is stale, however
    # healthy its routes look.
    if host_pub_body is not None:
        try:
            host_pub = json.loads(host_pub_body.decode("utf-8"))
            same = (host_pub.get("source_revision", {}).get("manifest_sha256")
                    == pub["source_revision"]["manifest_sha256"]
                    and host_pub.get("publication_built_utc")
                    == pub["publication_built_utc"])
        except Exception:
            same = False
        ok = ok and same
        lines.append("host publication.json "
                     + ("MATCHES local publication record"
                        if same else
                        "DIVERGES from local publication record "
                        "(stale or foreign publication metadata)"))
    else:
        ok = False
        lines.append("host publication.json unavailable for comparison")
    sample = manifest["files"] if full else [
        f for f in manifest["files"]
        if "ai/" + f["path"] in SAMPLE_FILES]
    mismatches = []
    compared = 0
    for entry in sample:
        rel = "ai/" + entry["path"]
        status, _, body, _ = fetch(f"{base}/{rel}")
        if status != 200:
            ok = False
            mismatches.append(f"{rel} -> {status}")
            continue
        compared += 1
        if hashlib.sha256(body).hexdigest() != entry["sha256"]:
            ok = False
            mismatches.append(f"{rel} sha256 MISMATCH vs manifest")
    if full:
        lines.append(f"FULL manifest check: {compared}/{len(sample)} files "
                     f"fetched and hash-compared"
                     + (f"; failures: {'; '.join(mismatches)}" if mismatches
                        else "; all MATCH"))
    else:
        for rel in SAMPLE_FILES:
            bad = [m for m in mismatches if m.startswith(rel)]
            if bad:
                lines.append(bad[0] if "->" in bad[0] else
                             f"{rel} sha256 MISMATCH vs manifest")
            elif any("ai/" + f["path"] == rel for f in sample):
                lines.append(f"{rel} sha256 MATCH vs manifest")
            else:
                ok = False
                lines.append(f"{rel} (no comparison possible)")
    status, _, body, _ = fetch(f"{base}/ai/manifest.json")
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
        _, headers, _, _ = fetch(base + "/")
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
    ap.add_argument("--full", action="store_true",
                    help="complete manifest-to-publication check "
                         "(every manifest file), not the 3-file sample")
    args = ap.parse_args()

    manifest = json.loads((SITE / "ai" / "manifest.json").read_text(encoding="utf-8"))
    pub = json.loads((SITE / "publication.json").read_text(encoding="utf-8"))
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    results = {}
    for name, base, headers in (("Cloudflare Pages (canonical)", args.cf, True),
                                ("GitHub Pages (mirror)", args.gh, False)):
        ok, lines = verify_host(name, base, manifest, pub, headers, args.full)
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
                   "verify_publication.py (route status with redirect "
                   "chains reported; per-route content needles and JSON "
                   "validity; SHA-256 of sampled library files vs the "
                   "local manifest; host manifest digest and host "
                   "publication.json vs the local publication record; "
                   "canonical-host response headers vs site/_headers).")
        out.append("- **Outstanding limitations:** rendered-browser testing "
                   "not performed (D-07/D-26 outstanding); "
                   + ("complete manifest check run (--full): every "
                      "manifest file hash-compared; "
                      if args.full else
                      "sampled files only, not the full library; ")
                   + "header comparison covers "
                   "the canonical host — the mirror cannot set response "
                   "headers (platform limit, Audit 001).")
        out.append("")
        with log.open("a", encoding="utf-8") as f:
            f.write("\n".join(out))
        print(f"\nentry {n} appended to {log}")
    return 0 if all(ok for _, ok, _ in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
