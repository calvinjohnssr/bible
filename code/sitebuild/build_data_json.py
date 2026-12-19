#!/usr/bin/env python3
"""build_data_json.py — generate site/data.json from ONE authoritative snapshot.

Authoritative sources (project record):
  - reference/claim-register.md      (claim sets, tallies, totals)
  - reference/corrections-register.md (correction entries)
Prose blocks (project / repos / sites / reference base / tracks) come from the
checked snapshot beside this script: data_snapshot.json.

Validation is fail-loud: the per-set rows parsed from the claim register must
sum to the register's own printed Total line; the register's Corrected-total
line must equal the printed total minus the flagged restatements; the
reference-base rows must sum to the register's stated subtotal; every
correction entry heading must carry a CORR- ID and vice versa. Any mismatch
exits 1 and data.json is NOT written.

Filed under MP-26 / Cross-Walk 012 (D-01: authoritative data synchronization).
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]                 # site/
ROOT = SITE.parent                     # bible-project/
CLAIM_REG = ROOT / "reference" / "claim-register.md"
CORR_REG = ROOT / "reference" / "corrections-register.md"
SNAPSHOT = HERE / "data_snapshot.json"
OUT = SITE / "data.json"

VERDICTS = ("holds_up", "partly_holds", "doesnt_hold", "cant_verify")


def fail(msg):
    print(f"build_data_json: ERROR — {msg}", file=sys.stderr)
    sys.exit(1)


def tally(s):
    parts = [int(x) for x in re.findall(r"\d+", s)]
    if len(parts) != 4:
        fail(f"tally does not have 4 numbers: {s!r}")
    return dict(zip(VERDICTS, parts))


def tsum(t):
    return sum(t.values())


def tadd(a, b):
    return {k: a[k] + b[k] for k in VERDICTS}


def parse_claim_register(text):
    studies, reference = [], []
    section = None
    printed = corrected = ref_subtotal = None
    for line in text.splitlines():
        if line.startswith("## 1."):
            section = "studies"
            continue
        if line.startswith("## 2."):
            section = "reference"
            continue
        if line.startswith("## 3."):
            section = None
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if section == "studies":
            if cells[0].startswith("**Total**"):
                printed = (int(cells[2].strip("*")), tally(cells[3]))
            elif cells[0].startswith("**Corrected total**"):
                corrected = (int(cells[2].strip("*")), tally(cells[3]))
            elif re.fullmatch(r"0\d{2}|011", cells[0]):
                studies.append({
                    "set": f"S{cells[0]}",
                    "kind": "study",
                    "title": cells[1],
                    "claims": int(cells[2]),
                    "tally": tally(cells[3]),
                    "file": cells[4].strip("`"),
                })
        elif section == "reference":
            if re.match(r"^(2\.[123]|Foundations)", cells[0]):
                reference.append({
                    "set": cells[0],
                    "kind": "reference-base",
                    "title": cells[1],
                    "claims": int(re.search(r"\d+", cells[2]).group()),
                    "tally": tally(cells[3]),
                    "file": cells[4].strip("`"),
                })
    m = re.search(r"\*\*Reference-base headline sets:\*\* (\d+) graded headline claims/cases — (\d+) / (\d+) / (\d+) / (\d+)", text)
    if m:
        ref_subtotal = (int(m.group(1)), dict(zip(VERDICTS, (int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))))))
    if not studies or printed is None or corrected is None:
        fail("claim register: study rows or totals not found")
    if not reference or ref_subtotal is None:
        fail("claim register: reference rows or subtotal not found")
    # --- validation -------------------------------------------------------
    s_claims = sum(s["claims"] for s in studies)
    s_tally = {"holds_up": 0, "partly_holds": 0, "doesnt_hold": 0, "cant_verify": 0}
    for s in studies:
        if tsum(s["tally"]) != s["claims"]:
            fail(f"study {s['set']}: tally {s['tally']} does not sum to {s['claims']}")
        s_tally = tadd(s_tally, s["tally"])
    if (s_claims, s_tally) != printed:
        fail(f"study rows sum to {(s_claims, s_tally)}, register Total line says {printed}")
    restatements = printed[0] - corrected[0]
    if restatements != 8:
        fail(f"expected 8 flagged restatements (printed - corrected), got {restatements}")
    r_claims = sum(r["claims"] for r in reference)
    r_tally = {"holds_up": 0, "partly_holds": 0, "doesnt_hold": 0, "cant_verify": 0}
    for r in reference:
        if tsum(r["tally"]) != r["claims"]:
            fail(f"reference set {r['set']}: tally does not sum to {r['claims']}")
        r_tally = tadd(r_tally, r["tally"])
    if (r_claims, r_tally) != ref_subtotal:
        fail(f"reference rows sum to {(r_claims, r_tally)}, register subtotal says {ref_subtotal}")
    return studies, reference, printed, corrected, ref_subtotal, restatements


def parse_corrections(text):
    entries = []
    for m in re.finditer(r"^## Entry \d+ — (.+)$", text, re.M):
        title = m.group(1).strip()
        tail = text[m.end():m.end() + 1200]
        cid = re.search(r"Correction ID:\*\* (CORR-\d+)", tail)
        if not cid:
            fail(f"corrections register: entry {title!r} has no CORR- ID")
        entries.append({"id": cid.group(1), "title": title})
    ids_in_text = set(re.findall(r"\*\*Correction ID:\*\* (CORR-\d+)", text))
    if {e["id"] for e in entries} != ids_in_text:
        fail("corrections register: heading/ID mismatch")
    if not entries:
        fail("corrections register: no entries parsed")
    return entries


def main():
    claim_text = CLAIM_REG.read_text(encoding="utf-8")
    corr_text = CORR_REG.read_text(encoding="utf-8")
    studies, reference, printed, corrected, ref_subtotal, restatements = parse_claim_register(claim_text)
    corrections = parse_corrections(corr_text)
    snap = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    snap = {k: v for k, v in snap.items() if not k.startswith("_")}

    data = {
        "claims": studies + reference,
        "claim_totals": {
            "studies_printed": {"claims": printed[0], "tally": printed[1]},
            "studies_corrected": {"claims": corrected[0], "tally": corrected[1]},
            "flagged_restatements_excluded": restatements,
            "reference_base_headline_sets": {"claims": ref_subtotal[0], "tally": ref_subtotal[1]},
            "note": ("Corrected total counts the flagged restatements in Studies 008–010 once only. "
                     "Semantic deduplication is pending (MP-13): the corrected total is the register's "
                     "counting-rule total, not an exhaustively deduplicated project-wide total. "
                     "Arithmetic reconciliation verifies no verdict (claim register §6.3)."),
        },
        "corrections": corrections,
        "predictions": [],
        "project": snap["project"],
        "reference_base": snap["reference_base"],
        "repos": snap["repos"],
        "sites": snap["sites"],
        "tracks": snap["tracks"],
        "generated": {
            "by": "site/code/sitebuild/build_data_json.py",
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "sources": {
                "reference/claim-register.md": hashlib.sha256(claim_text.encode()).hexdigest(),
                "reference/corrections-register.md": hashlib.sha256(corr_text.encode()).hexdigest(),
                "site/code/sitebuild/data_snapshot.json": hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest(),
            },
        },
    }
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(f"build_data_json: OK — {len(studies)} study sets ({printed[0]} printed / {corrected[0]} corrected), "
          f"{len(reference)} reference sets ({ref_subtotal[0]}), {len(corrections)} corrections → {OUT}")


if __name__ == "__main__":
    main()
