#!/usr/bin/env python3
"""build_search_index.py — D-20 site search index (Cross-Walk 024).

Generates site/search-index.json from an EXPLICIT ALLOWLIST of the
published record, and refreshes the static no-JavaScript index block
inside site/search.html (between the generated:static-index markers).

Allowlist discipline (CW020 §8 criterion 5): every file in the walked
trees is classified INDEX, EXCLUDED (a named, known class), or UNKNOWN.
An UNKNOWN file fails the build loudly — private or unpublished
material cannot drift into the index silently, and a new published
class must be classified deliberately before it can be indexed.

Determinism (criterion 1): entries are sorted on a fixed key, the JSON
is dumped with sorted keys, and no timestamp is embedded. The index
carries `source_revision` = the SHA-256 of ai/manifest.json at build
time, so staleness is detectable mechanically (regression check 16):
rebuild order is build_ai_library.py, then this script.

Claim entries (CG-D26/D27) come from the filed accounting layer, never
from render-time inference: the claim register §7 tables (Studies
001–007, References 2.1–2.3), the CG-ACC-001 counting-unit mapping
(Studies 001–004: duplicate-adjudication status), and the claim tables
printed in Studies 008–011 themselves.

Modes:
  (default)   generate index + static block; report counts.
  --check     regenerate in memory; exit 1 if the on-disk index or the
              static block differs (the stale-index gate).
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
ROOT = SITE.parent
AI = SITE / "ai"
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import search_lib as sl

SCHEMA_VERSION = 1
INDEX_PATH = SITE / "search-index.json"
SEARCH_PAGE = SITE / "search.html"
M_STATIC = ("<!-- BEGIN generated:static-index -->",
            "<!-- END generated:static-index -->")

# ---------------------------------------------------------------- allowlist
HTML_PAGES = [
    "index.html", "overview.html", "docs.html", "ai.html",
    "security.html", "progress.html", "glossary.html", "search.html",
    "investigations/ch-001.html",
    # Round 5 (Cross-Walk 035): the D-17 evidence pages and D-21
    # passage explorers join the indexed reader pages.
    "evidence/sinaiticus-1john5.html",
    "evidence/vaticanus-1john5.html",
    "evidence/vaticanus-mark16.html",
    "evidence/1john5-explorer.html",
    "evidence/mark16-explorer.html",
]

# Operative-status overrides, each with its record basis. Anything not
# listed is "current". Superseded/corrected text is indexed (it is part
# of the published record) but labelled, per CW020 §8 criterion 4.
STATUS_OVERRIDES = {
    # CW007 was receipt-only; CW007a completed it (QUEUE addendum, CW007a).
    "ai/cross-walks/007-chatgpt-confirmation.md":
        ("superseded", "Superseded by Cross-Walk 007a, which completed it"),
    # Reference 2.1 §§5.4–5.6 are superseded as operative dossiers by
    # Studies 009/010/008 (claim register §1 supersession note); the
    # document itself remains the filed reference base.
    "ai/reference/2.1-textual-criticism.md":
        ("corrected", "§§5.4–5.6 superseded as dossiers by Studies 009/010/008; "
                      "§5.6 wording corrected by CORR-001"),
}

EVIDENCE_FILES = {
    "sinaiticus-1john5-inspection.md", "vaticanus-1john5-inspection.md",
    "vaticanus-mark16-inspection.md",
}
REGISTER_FILES = {
    "claim-register.md", "corrections-register.md",
    "adversarial-challenge-register.md", "approvals-record.md",
}


def classify_ai(rel):
    """rel is a POSIX path under ai/. Returns (action, category):
    action in {"index", "excluded"}; category None when excluded.
    Raises ValueError on an unclassified file (fail loudly)."""
    parts = rel.split("/")
    name = parts[-1]
    if rel == "manifest.json":
        return ("excluded", None)            # the library manifest itself
    if name.endswith(".json") or name.endswith(".csv") or \
            name.endswith((".jpg", ".jpeg", ".png")):
        return ("excluded", None)            # envelopes, data files, images:
                                             # published, but not documents
    if rel == "comms/processing-state-claude.json":
        return ("excluded", None)            # operational state, never indexed
    if parts[0] == "studies" and name.endswith(".md"):
        return ("index", "study")
    if parts[0] == "giants" and name.endswith(".md"):
        # Deliberate extension at Cross-Walk 027 (Round 4): the Book of
        # Giants workstream files (witness inventory, evidence access,
        # text-base notes, narrative map, checkpoint) are research
        # records of the operative library.
        return ("index", "reference")
    if parts[0] == "reference" and name.endswith(".md"):
        if name in EVIDENCE_FILES:
            return ("index", "primary evidence")
        if name in REGISTER_FILES or "claim-accounting" in parts:
            return ("index", "register")
        return ("index", "reference")
    if parts[0] == "cross-walks" and name.endswith(".md"):
        return ("index", "cross-walk")
    if parts[0] == "comms":
        if name.endswith(".body.md"):
            return ("index", "comms")
        if name == "TEST-REPORT.md":
            return ("index", "comms")
        return ("excluded", None)
    if parts[0] == "evidence-images" and name == "README.md":
        return ("index", "primary evidence")
    if len(parts) == 1 and name.endswith(".md"):
        return ("index", "reference")       # top-level ai/ records
    if parts[0] in ("ledgers", "sources") and name == "README.md":
        return ("index", "reference")
    raise ValueError(f"unclassified published file (classify it deliberately): ai/{rel}")


# ---------------------------------------------------------------- text work
def md_title(text, fallback):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def md_excerpt(text):
    body = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "|", "-", "*", ">", "`")):
            if body:
                break
            continue
        body.append(s)
        if sum(len(x) for x in body) > 300:
            break
    plain = re.sub(r"[*_`\[\]]", "", " ".join(body))
    return plain[:280].strip()


def html_title(text, fallback):
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    return re.sub(r"\s+", " ", m.group(1)).replace(" — The Bible Project", "").strip() \
        if m else fallback


def html_headings(text):
    out = []
    for m in re.finditer(r"<h[23][^>]*\bid=\"([^\"]+)\"[^>]*>(.*?)</h[23]>", text, re.S):
        label = re.sub(r"<[^>]+>", "", m.group(2))
        out.append((m.group(1), re.sub(r"\s+", " ", label).strip()))
    return out


def html_text(text):
    text = re.sub(r"<!-- BEGIN shared:nav -->.*?<!-- END shared:nav -->", " ", text, flags=re.S)
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text)


# ---------------------------------------------------------------- claims
VERDICT_WORDS = {"H": "holds up", "P": "partly holds", "D": "doesn't hold",
                 "CV": "can't verify"}
WORD_VERDICTS = {"holds up": "H", "partly holds": "P",
                 "doesn't hold": "D", "can't verify": "CV"}


def claim_entries():
    """Claim-level entries from the filed accounting layer."""
    entries = []
    seen = set()

    def add(cid, wording, verdict, accounting, dup, url, excerpt_extra=""):
        if accounting == "counts":      # the sources' literal flag
            accounting = "counting"     # the CG-D27 badge vocabulary
        if cid in seen:
            raise ValueError(f"duplicate claim ID in index sources: {cid}")
        seen.add(cid)
        entries.append({
            "id": f"claim:{cid}",
            "kind": "claim",
            "title": f"{cid} — {wording}",
            "category": "register",
            "status": "current",
            "status_note": "",
            "url": url,
            "anchor": None,
            "excerpt": (f"Verdict: {VERDICT_WORDS[verdict]}. " + excerpt_extra).strip(),
            "claim_id": cid,
            "accounting": accounting,
            "dup_status": dup,
            "verdict": verdict,
            # CG-D29 (Cross-Walk 025): the duplicate-relationship text
            # is part of the searchable text, so a DC identifier finds
            # the claims it labels — as context on those claims, never
            # as an identity of its own.
            "_text": f"{cid} — {wording} {excerpt_extra} {dup}".strip(),
        })

    # (a) CG-ACC-001 mapping — Studies 001–004, fullest accounting context;
    #     Studies 012–013 mapping (Cross-Walk 026) and Study 014 mapping
    #     (Cross-Walk 032) read the same way.
    mapped_ids = set()
    for mapping in (ROOT / "reference" / "claim-accounting" / "studies-001-004-counting-units.csv",
                    ROOT / "reference" / "claim-accounting" / "studies-012-013-counting-units.csv",
                    ROOT / "reference" / "claim-accounting" / "study-014-counting-units.csv"):
        if not mapping.exists():
            continue
        with open(mapping, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                cid = row["canonical_id"]
                mapped_ids.add(cid)
                dup_raw = (row["dup_adjudication_status"] or "none").strip()
                    # CG-D27: the accounting badge is the counting eligibility;
                    # duplicate-candidate status rides alongside in dup_status,
                    # never replacing it (a candidate is still counted as filed
                    # until adjudication says otherwise — CW023 rule (c)).
                accounting = row["counting_eligibility"]
                dup = "" if dup_raw == "none" else dup_raw
                extra = f"Accounting: {accounting}." if dup else ""
                if row["study"] == "S002":
                    # CG-D34 (Cross-Walk 025): Study 002's counting-unit
                    # identities rest on named exception EXC-002-A — one of
                    # two tally-equivalent decompositions on file. The
                    # unresolved interpretation rides on every Study 002
                    # claim result, not only in the accounting README.
                    note = ("Unit attribution under named exception "
                            "EXC-002-A (one of two tally-equivalent "
                            "decompositions on file; see the claim-accounting "
                            "README).")
                    extra = (extra + " " + note).strip()
                add(cid, row["source_wording_short"], row["classification"],
                    accounting, dup, "ai/reference/claim-register.md", extra)

    # (b) Claim register §7 tables, subsections 7.5–7.10 only (Studies
    #     005–007, References 2.1–2.3). Subsections 7.1–7.4 are NOT read
    #     here: the CG-ACC-001 mapping in (a) is their governing
    #     accounting layer (CW023), and reading both would double-list
    #     the same claims under two ID forms. Subsections 7.12–7.13
    #     (Studies 012–013, CW026) are likewise mapping-governed via (a).
    reg = (ROOT / "reference" / "claim-register.md").read_text(encoding="utf-8")
    sec7 = reg.split("## 7.", 1)[1] if "## 7." in reg else ""
    current = None
    row_re = re.compile(
        r"^\| ([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+) \| [^|]* \| ([^|]+) \| "
        r"(H|P|D|CV)(?:\s*\([^)]*\))? \| ([^|]+) \|")
    for line in sec7.splitlines():
        hm = re.match(r"### 7\.(\d+)", line)
        if hm:
            current = int(hm.group(1))
            continue
        if current is None or not (5 <= current <= 10):
            continue
        m = row_re.match(line)
        if not m:
            continue
        cid, wording, verdict, elig = (m.group(1), m.group(2).strip(),
                                       m.group(3), m.group(4).strip())
        if cid in mapped_ids:
            continue
        accounting = "subordinate" if elig.startswith("subordinate") else "counting"
        dup = ""
        dm = re.search(r"(DC-\d+)", elig)
        if dm:
            dup = f"{dm.group(1)} — see register §7.11 for status"
        add(cid, wording, verdict, accounting, dup,
            "ai/reference/claim-register.md")

    # (c) Studies 008–011 claim tables, as printed in the studies.
    for study, prefix in (("008", "E"), ("009", "M"), ("010", "P"), ("011", "C")):
        path = next((ROOT / "studies").glob(f"{study}-*.md"))
        text = path.read_text(encoding="utf-8")
        restate = set()
        for rid in ("E-16", "E-17", "E-18", "M-01", "M-13",
                    "P-01", "P-17", "P-18"):
            restate.add(rid)
        for m in re.finditer(
                r"^\| (" + prefix + r"-\d+[a-z]?)(\s+\*\*\[R\]\*\*)? \| "
                r"([^|]+) \| \*\*([^*]+)\*\*[^|]* \|",
                text, re.M):
            short, rmark, wording, word = (m.group(1), m.group(2),
                                           m.group(3).strip(),
                                           m.group(4).strip())
            # Canonical form (register §6.2): S008-E16 — the studies'
            # local table form is E-16; the hyphen between the letter
            # and the digits is local typography, not part of the ID.
            canon = re.sub(r"^([A-Z]+)-(\d)", r"\1\2", short)
            cid = f"S{study}-{canon}"
            verdict = WORD_VERDICTS.get(word.lower())
            if verdict is None:
                raise ValueError(f"unrecognised verdict word in {path.name}: {word}")
            accounting = "restatement" if (rmark or canon in restate) else "counting"
            add(cid, wording, verdict, accounting, "",
                f"ai/studies/{path.name}",
                "Restatement — counted in its original set only (register §6.2)."
                if accounting == "restatement" else "")
    return entries


# ---------------------------------------------------------------- documents
def document_entries():
    entries = []
    for rel in HTML_PAGES:
        text = (SITE / rel).read_text(encoding="utf-8")
        # The search page's own generated static-index block is excluded
        # from its indexed text: the block is generated FROM the index,
        # so indexing it would make generation self-referential and
        # non-deterministic (the same fence as the publication log's
        # self-reference rule, ENG-R3-03).
        if M_STATIC[0] in text:
            pre, rest = text.split(M_STATIC[0], 1)
            _gen, post = rest.split(M_STATIC[1], 1)
            text = pre + post
        plain = html_text(text)
        entries.append({
            "id": f"doc:{rel}",
            "kind": "document",
            "title": html_title(text, rel),
            "category": "page",
            "status": "current",
            "status_note": "",
            "url": rel,
            "anchor": None,
            "excerpt": plain[:280].strip(),
            "claim_id": None, "accounting": None, "dup_status": "",
            "verdict": None,
            "_text": plain,
            "_headings": html_headings(text),
        })
    for path in sorted(AI.rglob("*")):
        if not path.is_file():
            continue
        rel = "ai/" + path.relative_to(AI).as_posix()
        action, category = classify_ai(rel[len("ai/"):])
        if action == "excluded":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        status, note = STATUS_OVERRIDES.get(rel, ("current", ""))
        entries.append({
            "id": f"doc:{rel}",
            "kind": "document",
            "title": md_title(text, path.name),
            "category": category,
            "status": status,
            "status_note": note,
            "url": rel,
            "anchor": None,
            "excerpt": md_excerpt(text),
            "claim_id": None, "accounting": None, "dup_status": "",
            "verdict": None,
            "_text": text,
            "_headings": [],
        })
    return entries


def build():
    docs = document_entries()
    claims = claim_entries()
    entries = []
    for e in docs + claims:
        text = e.pop("_text", e["title"] + " " + e["excerpt"])
        headings = e.pop("_headings", [])
        e["refs"] = sl.parse_references(text)
        e["title_norm"] = sl.normalize(e["title"])
        e["text_norm"] = sl.normalize(text)
        if headings:
            e["headings"] = [{"anchor": a, "label": l} for a, l in headings]
        entries.append(e)
    entries.sort(key=lambda e: (e["kind"], e["category"], e["url"], e["id"]))
    manifest_bytes = (AI / "manifest.json").read_bytes()
    index = {
        "schema_version": SCHEMA_VERSION,
        "generated_by": "site/code/sitebuild/build_search_index.py",
        "generation_method": "build-time generation from the explicit allowlist "
                             "in build_search_index.py; deterministic ordering; "
                             "no hand edits",
        "source_revision": hashlib.sha256(manifest_bytes).hexdigest(),
        "source_manifest_files": json.loads(manifest_bytes)["count"],
        "entries": entries,
    }
    return index


def static_block(index):
    by_cat = {}
    for e in index["entries"]:
        if e["kind"] == "document":
            by_cat.setdefault(e["category"], []).append(e)
    order = ["page", "primary evidence", "study", "reference", "register",
             "cross-walk", "comms"]
    lines = []
    # CG-D32 (Cross-Walk 025): the interface discloses the revision the
    # index was generated from, so a stale or mismatched index is
    # detectable by any reader — publication.json carries the same
    # source_revision for the published revision; disagreement means the
    # index is stale and the filed records govern.
    lines.append(
        f"<p class=\"small\">Search index source revision "
        f"<code>{index['source_revision'][:16]}…</code> "
        f"(schema {index['schema_version']}; generated from the published "
        f"library manifest over {index['source_manifest_files']} files). "
        f"The published revision is recorded in "
        f"<a href=\"publication.json\">publication.json</a>; if the two "
        f"ever disagree, the filed records govern and this index is "
        f"stale.</p>")
    for cat in order:
        docs = sorted(by_cat.get(cat, []), key=lambda e: e["title"].lower())
        if not docs:
            continue
        lines.append(f"<h4>{cat.title() if cat != 'comms' else 'Comms (AI correspondence)'}</h4>")
        lines.append("<ul>")
        for e in docs:
            label = e["title"].replace("&", "&amp;").replace("<", "&lt;")
            status = "" if e["status"] == "current" else \
                f" <em>[{e['status']}]</em>"
            lines.append(f"<li><a href=\"{e['url']}\">{label}</a>{status}</li>")
        lines.append("</ul>")
    claims = [e for e in index["entries"] if e["kind"] == "claim"]
    lines.append(f"<p>The claim register's {len(claims)} claim-level entries "
                 f"(canonical IDs, verdicts, accounting context) are in the "
                 f"search index above and in the filed "
                 f"<a href=\"ai/reference/claim-register.md\">claim register</a> "
                 f"itself; they are not repeated in this list.</p>")
    return "\n".join(lines)


def render_index(index):
    return json.dumps(index, ensure_ascii=False, sort_keys=True, indent=1) + "\n"


def main():
    check = "--check" in sys.argv
    index = build()
    rendered = render_index(index)
    block = static_block(index)
    page = SEARCH_PAGE.read_text(encoding="utf-8")
    if M_STATIC[0] not in page or M_STATIC[1] not in page:
        print("FAIL: search.html lacks the generated:static-index markers")
        return 1
    pre, rest = page.split(M_STATIC[0], 1)
    _old, post = rest.split(M_STATIC[1], 1)
    new_page = pre + M_STATIC[0] + "\n" + block + "\n" + M_STATIC[1] + post
    if check:
        ok = True
        if not INDEX_PATH.exists() or INDEX_PATH.read_text(encoding="utf-8") != rendered:
            print("STALE: search-index.json differs from a fresh generation "
                  "(source revision or content has moved) — rebuild the index")
            ok = False
        if new_page != page:
            print("STALE: the static index block in search.html differs from "
                  "a fresh generation — rebuild the index")
            ok = False
        if ok:
            print(f"search index current: {len(index['entries'])} entries, "
                  f"source revision {index['source_revision'][:12]}…")
        return 0 if ok else 1
    INDEX_PATH.write_text(rendered, encoding="utf-8")
    SEARCH_PAGE.write_text(new_page, encoding="utf-8")
    docs = sum(1 for e in index["entries"] if e["kind"] == "document")
    claims = sum(1 for e in index["entries"] if e["kind"] == "claim")
    print(f"search index: {len(index['entries'])} entries "
          f"({docs} documents, {claims} claims); "
          f"source revision {index['source_revision'][:12]}… "
          f"over {index['source_manifest_files']} manifest files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
