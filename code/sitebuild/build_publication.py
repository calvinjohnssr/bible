#!/usr/bin/env python3
"""build_publication.py — ONE publication record for the whole site.

Emits site/publication.json and stamps the pages that display revision
metadata with values from that same record, so the displayed stamps can
never drift from the structured data again (S-09 + D-35, Cross-Walk 016 —
ChatGPT's Security Review 002 §3 and Design Review 005).

Three times, kept distinct and labelled, on the page and in the JSON:

  * research_data_generated_utc — when build_data_json.py generated
    site/data.json from the registers. Read from data.json's own
    `generated` block; never re-derived or re-stamped here.
  * source_revision — the ai/ library's manifest digest: the SHA-256 of
    site/ai/manifest.json itself, with its file count. (The manifest is
    unsigned and same-origin — Audit 001 §8.2: a fingerprint for
    consistency checking, not authentication.)
  * publication_built_utc — when this script ran.

Deployment-verification time is NOT a build value and is never stamped
here: the publishing pass records it at publication (Rule 38;
check_regression.py check 8's live variant). publication.json carries
the field as null with that note, permanently.

Run order: AFTER build_ai_library.py (the manifest must be final) and
after build_data_json.py. Stamping is idempotent: pages carrying the
<!--PUBLICATION-STAMP--> ... <!--/PUBLICATION-STAMP--> markers have the
marked block replaced. Fail-loud: a missing or malformed data.json or
manifest exits 1 and NOTHING is written — neither the JSON nor any page.
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]                 # site/
DATA = SITE / "data.json"
MANIFEST = SITE / "ai" / "manifest.json"
OUT = SITE / "publication.json"
STAMP_PAGES = ["security.html", "progress.html"]
MARK_START = "<!--PUBLICATION-STAMP-->"
MARK_END = "<!--/PUBLICATION-STAMP-->"


def fail(msg):
    print(f"build_publication: ERROR — {msg}", file=sys.stderr)
    sys.exit(1)


def short(h):
    return h[:8] + "…"


def main():
    # ---- read and validate the two authoritative inputs (fail-loud) ----
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
        generated = data["generated"]
        research_generated = generated["generated_utc"]
        sources = generated["sources"]
        claim_hash = sources["reference/claim-register.md"]
        corr_hash = sources["reference/corrections-register.md"]
    except Exception as e:
        fail(f"data.json or its generated block is missing/malformed: {e}")
    try:
        manifest_bytes = MANIFEST.read_bytes()
        manifest = json.loads(manifest_bytes)
        file_count = manifest["count"]
        if file_count != len(manifest["files"]):
            fail("ai/manifest.json count disagrees with its file list")
    except SystemExit:
        raise
    except Exception as e:
        fail(f"ai/manifest.json is missing/malformed: {e}")
    manifest_sha = hashlib.sha256(manifest_bytes).hexdigest()
    built = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    record = {
        "record": "Bible Project publication record — one record for the "
                  "structured data and every displayed revision stamp "
                  "(S-09/D-35, Cross-Walk 016).",
        "research_data_generated_utc": research_generated,
        "research_data_sources": sources,
        "source_revision": {
            "kind": "ai-library manifest digest (SHA-256 of ai/manifest.json; "
                    "a consistency fingerprint, not authentication — "
                    "Audit 001 §8.2)",
            "manifest_file": "ai/manifest.json",
            "manifest_sha256": manifest_sha,
            "manifest_file_count": file_count,
        },
        "publication_built_utc": built,
        "deployment_verified_utc": None,
        "deployment_verification_note": "Recorded by the publishing pass at "
                                        "publication (Rule 38; check_regression "
                                        "check 8 live variant). Not a build-time "
                                        "value; never stamped by this script.",
    }

    stamp_block = (
        f"{MARK_START}\n"
        f"<p><strong>Research data generated:</strong> {research_generated} — "
        f"<code>data.json</code>'s own generation stamp, read from the file "
        f"itself (claim register <code>{short(claim_hash)}</code>, corrections "
        f"register <code>{short(corr_hash)}</code>; full values in "
        f"<code>data.json</code> and <a href=\"publication.json\">publication.json</a>). "
        f"<strong>Source revision:</strong> the library manifest digest "
        f"<code>{short(manifest_sha)}</code> over {file_count} files "
        f"(<code>ai/manifest.json</code>). "
        f"<strong>Publication built:</strong> {built}. "
        f"<strong>Deployment verification</strong> is recorded by the publishing "
        f"pass at publication, not at build — the three times are never "
        f"conflated. All four stand in one record: "
        f"<a href=\"publication.json\">publication.json</a>, generated from the "
        f"same snapshot this page was stamped from.</p>\n"
        f"{MARK_END}"
    )

    # ---- validate every stamp page BEFORE writing anything ----
    stamped = {}
    for rel in STAMP_PAGES:
        p = SITE / rel
        try:
            text = p.read_text(encoding="utf-8")
        except Exception as e:
            fail(f"stamp page {rel} unreadable: {e}")
        if text.count(MARK_START) != 1 or text.count(MARK_END) != 1:
            fail(f"stamp page {rel} must carry exactly one {MARK_START} block")
        head, rest = text.split(MARK_START, 1)
        _, tail = rest.split(MARK_END, 1)
        stamped[rel] = head + stamp_block + tail

    # ---- write ----
    OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    for rel, text in stamped.items():
        (SITE / rel).write_text(text, encoding="utf-8")
    print(f"publication.json written: research data {research_generated}; "
          f"source revision {short(manifest_sha)} over {file_count} files; "
          f"built {built}; stamped {', '.join(STAMP_PAGES)}")


if __name__ == "__main__":
    main()
