#!/usr/bin/env python3
"""build_articles.py — Round 4 Phase 2: readable article pages for the
filed studies (CG-D59/D62/D66/D67; design register Cycle 18).

Every published study (001–014) is rendered as a full article page at
studies/NNN-slug.html. This is a RENDERING of the filed studies in
studies/ (mirrored at ai/studies/): no claim is altered, added, or
softened. The discipline is mechanical:

  * the study's own text is rendered block for block (headings,
    paragraphs, tables, lists, blockquotes, rules) by the stdlib
    renderer below — the subset the studies actually use;
  * claim artefacts (scorecard rows; the prose verdict blocks of
    Studies 001/002/004 and Study 007 §6.3) carry data-claim /
    data-verdict attributes naming the canonical claim ID(s) and
    verdict letter(s) from the governing record — regression check 23
    compares every article's annotation set against that record and
    fails the build on any mismatch;
  * the article template orders the page for readers (CG-D67):
    plain-terms block first (D-16, extended to all fourteen studies),
    a compact contents menu (CG-D66), then the study itself, then the
    evidence figures where the project holds them, then related
    articles and the route back to the library record;
  * for Studies 001/012/013/014 the plain-terms block is the study's own
    head blockquote, moved (not duplicated) into the template slot;
    for the other ten it was written for this build from the filed
    verdicts and is labelled as the article's summary layer.

Shared blocks (nav/crumbs/footer, social meta, sitemap) are NOT
written here: the articles carry the standard marker pairs and are
filled by build_site.py / build_meta.py / build_sitemap.py from the
single PAGES registry, exactly like every other page. Run order:
build_articles -> build_diagrams -> build_site -> build_meta ->
build_sitemap -> build_recent -> build_ai_library ->
build_publication -> build_search_index -> check_regression.

Modes: (default) generate; --check = exit 1 if any article differs
from a fresh generation (drift gate).
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
ROOT = SITE.parent
STUDIES_SRC = ROOT / "studies"

VERDICT_PHRASES = [
    ("Doesn't hold", "D"), ("Does not hold", "D"),
    ("Partly holds", "P"), ("Holds up", "H"), ("Can't verify", "CV"),
]
CHIP_CLASS = {"H": "v-holds", "P": "v-partly", "D": "v-fails", "CV": "v-cant"}

# ---------------------------------------------------------------- config
# slug -> dict. "tally" is the study's filed counting tally (H/P/D/CV),
# stated in the article head from the register's own figures.
def S(num, slug, title, short, tally, plain=None, related=(),
      idmap=None, anchors=(), row_extra=None, textrows=None,
      figures=None, diagram=None, evidence=()):
    return dict(num=num, slug=slug, title=title, short=short, tally=tally,
                plain=plain, related=list(related), idmap=idmap,
                anchors=list(anchors), row_extra=row_extra or {},
                textrows=textrows or {}, figures=figures, diagram=diagram,
                evidence=list(evidence))

FIG_MARK16 = dict(
    src="../ai/evidence-images/vaticanus-p1303-mark16.jpg",
    alt="Codex Vaticanus (Vat.gr. 1209), page 1303: the end of Mark's Gospel. "
        "Mark's text ends partway down the second column; the rest of that "
        "column and the whole third column are blank.",
    w=2469, h=2590,
    caption="<strong>Codex Vaticanus, p. 1303 — the end of Mark.</strong> "
        "Mark's text ends at column 2, line 31 (16:8, ἐφοβοῦντο γάρ), "
        "followed by a dotted ornament and the ΚΑΤΑ ΜΑΡΚΟΝ subscription; "
        "column 3 carries no visible writing in the visible-light image. "
        "This image shows this page only: it does not by itself show that "
        "the blank column is unique in the codex (that is the layout "
        "survey's finding), and it does not show what the scribe intended "
        "(Proposition C, still open). Photograph: Biblioteca Apostolica "
        "Vaticana via DigiVatLib; reproduced for non-commercial scholarly "
        "verification with attribution. SHA-256 and provenance: the "
        "<a href=\"../ai/evidence-images/README.md\">evidence-images "
        "record</a>. <a href=\"../ai/evidence-images/vaticanus-p1303-mark16.jpg\">"
        "Open the full-resolution image</a>.")
FIG_VAT_1JN5 = dict(
    src="../ai/evidence-images/vaticanus-p1441-1john5.jpg",
    alt="Codex Vaticanus (Vat.gr. 1209), page 1441: 1 John 5 in the second "
        "and third columns, reading the short text without the Johannine Comma.",
    w=2393, h=2583,
    caption="<strong>Codex Vaticanus, p. 1441 — 1 John 5.</strong> "
        "Columns 2–3 carry 1 John 5: the short text, with no Comma in the "
        "text, the margins, or any correction layer at the passage — read "
        "at first hand for this project (the dossier is in the library). "
        "The image shows this page only. Photograph: Biblioteca Apostolica "
        "Vaticana via DigiVatLib; reproduced for non-commercial scholarly "
        "verification with attribution. <a href=\"../ai/evidence-images/"
        "vaticanus-p1441-1john5.jpg\">Open the full-resolution image</a>.")
FIG_SIN_1JN5 = dict(
    src="../ai/evidence-images/sinaiticus-q89f8-1john5.jpg",
    alt="Codex Sinaiticus, quire 89 folio 8 recto: 1 John 5 in the first "
        "column, reading the short text without the Johannine Comma.",
    w=1500, h=2250,
    caption="<strong>Codex Sinaiticus, Q89 f. 8r — 1 John 5.</strong> "
        "Column 1, lines 3–25 carry the passage: the short text, no Comma "
        "in any layer; at verse 9 a corrector supplied τῶν ἀνθρώπων above "
        "the line. Read at first hand for this project. The image shows "
        "this leaf only. Image: the Greeklab / CSNTM facsimile set of the "
        "British Library codex (Add MS 43725); reproduced for "
        "non-commercial scholarly verification with attribution. "
        "<a href=\"../ai/evidence-images/sinaiticus-q89f8-1john5.jpg\">"
        "Open the full-resolution image</a>.")

STUDIES = [
    S("001", "001-enoch-and-the-canon", "1 Enoch and the Canon",
      "Study 001", (3, 5, 3, 0), related=("004", "013", "002"),
      anchors=[
          ("Enoch is scripture in Ethiopia", ["S001-U-01"], ["H"]),
          ("Jude quotes 1 Enoch 1:9 as prophecy", ["S001-U-02"], ["H"]),
          ("considered 1 Enoch inspired scripture", ["S001-U-03"], ["P"]),
          ("Jude 9 also depends", ["S001-U-04"], ["P"]),
          ("shaped the worldview in which the NT's angelology",
           ["S001-U-05", "S001-S-01"], ["H", "P"]),
          ("Parables are a key link between Daniel 7", ["S001-U-06"], ["P"]),
          ("Verdict: Partly holds — and the part that holds",
           ["S001-U-07"], ["P"]),
          ("after_heading", "6.2 “Enoch was in the original canon”",
           ["S001-U-08"], ["D"]),
          ("after_heading", "6.3 “The church suppressed Enoch”",
           ["S001-U-09"], ["D"]),
          ("The narrower claim that partly holds", ["S001-U-10"], ["P"]),
          ("as a single authored work", ["S001-U-11"], ["D"]),
          ("1 Enoch was authoritative for some early Christians and "
           "canonical in Ethiopia", ["S001-S-02"], ["H"]),
      ]),
    S("002", "002-conspiracy-starters",
      "Five Conspiracy Claims vs. the Record", "Study 002", (2, 1, 5, 0),
      plain="Five famous claims about how the Bible was put together, "
            "checked one by one. The Council of Nicaea did not choose the "
            "Bible's books or vote Jesus divine in a close political fix. "
            "Constantine did not create or rewrite the Bible — though he "
            "did order fifty deluxe copies, and that order holds up. "
            "Enoch and Jasher were not banned for hiding truth. The Dead "
            "Sea Scrolls really were kept unpublished for decades by a "
            "small scholarly team — that part partly holds — but the "
            "Vatican was not behind it, and the scrolls contain nothing "
            "about Jesus at all.",
      related=("001", "005", "004"),
      anchors=[
          ("Verdict: Doesn't hold (both halves)",
           ["S002-U-01", "S002-U-02"], ["D", "D"]),
          ("Verdict: Partly holds — the delay was real",
           ["S002-U-03"], ["P"]),
          ("Verdict: Doesn't hold (rewrote/created)",
           ["S002-U-04", "S002-U-05"], ["D", "H"]),
          ("speculation graded", ["S002-S-01"], ["CV"]),
          ("Verdict: Doesn't hold as stated for both books",
           ["S002-U-06"], ["D"]),
          ("(v-a) \"We can name books that were once candidates",
           ["S002-U-07"], ["H"]),
          ("(v-b) \"Deliberately removed", ["S002-U-08"], ["D"]),
      ]),
    S("003", "003-language-writing-abraham",
      "Language, Writing, and the Abraham Connection", "Study 003",
      (2, 4, 2, 0),
      plain="Where did writing and the Bible's languages come from? "
            "Cuneiform in Sumer is among the very first writing — that "
            "part partly holds — and Abraham's tradition does point back "
            "to Sumer's own region. But the languages did not split once "
            "into two after Sumer fell: Hebrew and Arabic are cousins in "
            "a large family, and their alphabets descend from Egyptian "
            "signs, not from cuneiform. Christianity did flow out of that "
            "same world at the turn of the era, archaeology does trace "
            "its growth, and it became the empire's mainstream only "
            "around 300 CE and after.",
      related=("007", "001"),
      idmap=lambda c: "S003-" + c,
      row_extra={"S003-L-02": [("S003-L-02a", "CV")],
                 "S003-L-04": [("S003-L-04a", "P")]}),
    S("004", "004-jubilees-and-the-canon", "Jubilees and the Canon",
      "Study 004", (3, 1, 3, 1),
      plain="Jubilees retells Genesis as a revelation dictated to Moses, "
            "with its own law and a 364-day calendar. It was composed in "
            "Hebrew in the mid-second century BCE — that holds up — and "
            "at Qumran it functioned as authoritative scripture, cited "
            "as law: partly holds, because “canon” in the closed sense "
            "did not yet exist there. It was never removed from a Bible "
            "and never hidden by the church — both don't hold — and it "
            "is not older than Genesis. Who wrote it, and whether he "
            "belonged to the Qumran community, can't be verified. It "
            "survives complete only in Ethiopia.",
      related=("001", "013", "005"),
      textrows={
          "Jubilees was Scripture at Qumran": ("S004-U-03", "P"),
          "Jubilees was removed from the Bible": ("S004-U-04", "D"),
          "The church hid Jubilees because of its calendar":
              ("S004-U-05", "D"),
          "Jubilees is older than Genesis": ("S004-U-06", "D"),
      },
      anchors=[
          ("Jubilees was composed in the mid-second century BCE\": holds up",
           ["S004-U-01"], ["H"]),
          ("member of the Qumran community / an Essene\": can't verify",
           ["S004-U-02"], ["CV"]),
          ("after_heading", "5.1 “Jubilees was Scripture at Qumran”",
           ["S004-U-03"], ["P"]),
          ("Jubilees functioned as authoritative scripture for the Qumran "
           "community", ["S004-S-01"], ["H"]),
          ("after_heading", "5.2 “Jubilees was removed from the Bible”",
           ["S004-U-04"], ["D"]),
          ("Jubilees was authoritative in one ancient Jewish community",
           ["S004-S-02"], ["H"]),
          ("after_heading",
           "5.3 “The church hid Jubilees because of its calendar”",
           ["S004-U-05"], ["D"]),
          ("after_heading", "5.4 “Jubilees is older than Genesis”",
           ["S004-U-06"], ["D"]),
          ("preserves some traditions older than their written form in "
           "Genesis", ["S004-S-03"], ["P"]),
          ("Jubilees survives complete only because the Ethiopian church "
           "kept it", ["S004-U-07"], ["H"]),
          ("Jubilees was composed in Hebrew\": holds up",
           ["S004-U-08"], ["H"]),
      ]),
    S("005", "005-jasher-lost-and-later",
      "Jasher: The Lost Book and the Books That Took Its Name",
      "Study 005", (1, 2, 6, 1),
      plain="The “Book of Jasher” sold today is not the lost book that "
            "Joshua and Samuel quote. It descends from a medieval Hebrew "
            "retelling of the Bible, first Englished by M. M. Noah in New "
            "York in 1840 — that much holds up. Jasher was never in any "
            "canon, so it was never removed from one. Of the ancient book "
            "itself, only two quoted poems survive, inside Joshua and "
            "2 Samuel. Whether the medieval work preserves anything "
            "ancient can't be verified. The 1751 “Jasher” is an "
            "18th-century forgery, and the LDS Church never canonised "
            "the book.",
      related=("002", "001", "004"), idmap=lambda c: "S005-" + c),
    S("006", "006-luke-22-43-44-dossier",
      "Luke 22:43–44 — the Angel and the Bloody Sweat", "Study 006",
      (2, 4, 4, 1),
      plain="Luke 22:43–44 — the angel strengthening Jesus and the sweat "
            "like drops of blood — is absent from the earliest Alexandrian "
            "witnesses and present by the mid-second century. This dossier "
            "grades the claims: the verses did not stand in Luke as he "
            "published it (doesn't hold); they are a very early addition "
            "(holds up); Justin knew the passage by about 155–160 (holds "
            "up). Why the addition was made, and whether the event itself "
            "happened, split the evidence — partly holds, and can't "
            "verify, respectively. Modern editions print the verses in "
            "double brackets: secondary, but ancient.",
      related=("008", "009", "010"),
      idmap=lambda c: "S006-%02d" % int(c)),
    S("007", "007-abraham-ur-dossier", "Abraham and Ur: The Dossier",
      "Study 007", (3, 2, 7, 3),
      plain="The Abraham dossier checks the Ur tradition against "
            "archaeology and the text's own markers. “Ur of the "
            "Chaldees” uses a first-millennium name — that holds up — "
            "but the label's lateness does not disprove the tradition. "
            "Woolley's “flood layer” at Ur is a local river deposit, not "
            "the biblical Flood. Camels and Philistines in Genesis are "
            "later details; the narratives reached their present form in "
            "the first millennium BCE. No text outside the Bible names "
            "Abraham — attested doesn't hold — and whether he existed as "
            "described can't be verified from a silent record.",
      related=("003", "004"), idmap=lambda c: "S007-" + c,
      anchors=[
          ("the chapter's date overall as", ["S007-U-SUB1"], ["CV"]),
          ("as a pressure point", ["S007-U-SUB2"], ["P"]),
      ]),
    S("008", "008-erasmus-johannine-comma",
      "Erasmus and the Johannine Comma, 1516–1535", "Study 008",
      (6, 3, 7, 2),  # CORR-007 (CW028): corrected to the study's rows
      plain="The Johannine Comma — “there are three that bear witness in "
            "heaven, the Father, the Word, and the Holy Spirit” (1 John "
            "5:7) — is missing from the earliest Greek manuscripts, "
            "including Sinaiticus and Vaticanus, which this project has "
            "read at first hand. It arose in the Latin tradition and "
            "entered print when Erasmus, having left it out in 1516 and "
            "1519, added it in 1522 after a Greek codex (GA 61) was "
            "produced in England. The famous story that Erasmus promised "
            "to include it if one Greek copy appeared doesn't hold — no "
            "such promise exists in his writings. The Comma was not "
            "original to 1 John.",
      related=("009", "010", "006"), idmap=lambda c: "S008-" + c.replace("-", ""),
      figures=[FIG_SIN_1JN5, FIG_VAT_1JN5], diagram="comma",
      evidence=[("../evidence/1john5-explorer.html",
                 "Passage explorer — 1 John 5:6–10: the witnesses and "
                 "the graded claims"),
                ("../evidence/sinaiticus-1john5.html",
                 "Evidence page — Codex Sinaiticus at 1 John 5"),
                ("../evidence/vaticanus-1john5.html",
                 "Evidence page — Codex Vaticanus at 1 John 5")]),
    S("009", "009-ending-of-mark",
      "The Ending of Mark: 16:8 and the Longer Ending", "Study 009",
      (9, 4, 4, 2),
      plain="Mark's Gospel, in its earliest complete witnesses, ends at "
            "16:8 — “they said nothing to anyone, for they were afraid.” "
            "The familiar twelve verses (16:9–20) are absent from "
            "Sinaiticus and Vaticanus; on Vaticanus's page the scribe "
            "left the rest of the column and the whole next column blank "
            "— the only completely blank column in its New Testament, as "
            "this project's page-by-page survey established. The longer "
            "ending is an early, widespread addition, not Mark's text. "
            "Whether the blank column proves the scribe knew the longer "
            "ending is a separate question, and it stays open.",
      related=("008", "010", "006"), idmap=lambda c: "S009-" + c.replace("-", ""),
      figures=[FIG_MARK16],
      evidence=[("../evidence/mark16-explorer.html",
                 "Passage explorer — Mark 16: the witnesses and the "
                 "graded claims"),
                ("../evidence/vaticanus-mark16.html",
                 "Evidence page — Codex Vaticanus at the end of Mark"),
                ("../investigations/ch-001.html",
                 "Investigation CH-001 — the blank column in "
                 "Vaticanus")]),
    S("010", "010-pericope-adulterae",
      "The Pericope Adulterae (John 7:53–8:11)", "Study 010",
      (9, 4, 4, 2),
      plain="The woman caught in adultery (John 7:53–8:11) is one of the "
            "most loved passages in the Gospels — and it is not in the "
            "earliest manuscripts of John. It is absent from the early "
            "papyri and the great codices, it interrupts the flow of John "
            "7–8, and in some later copies it stands in Luke instead. "
            "This dossier grades nineteen claims about it: the passage is "
            "a later insertion, however early and however treasured. Six "
            "of its claims wait on a source packet from the project's "
            "second researcher and are flagged as such in the study.",
      related=("008", "009", "006"), idmap=lambda c: "S010-" + c.replace("-", "")),
    S("011", "011-canon-list-comparison",
      "The Canon Lists in Chronological Order", "Study 011", (4, 1, 6, 1),
      plain="Sixteen canon lists, from the Muratorian Fragment to the "
            "Synod of Jerusalem in 1672, set side by side. The comparison "
            "shows the canon forming slowly and unevenly: Hebrews missing "
            "in the West for centuries, Revelation missing in the East, "
            "Athanasius in 367 the first to list exactly the twenty-seven "
            "New Testament books — a claim graded in the project's "
            "reference base, not re-graded here. Twelve new claims are "
            "graded: that the lists agreed early doesn't hold; that they "
            "document real disagreement for over a thousand years holds "
            "up. One claim — the authenticity of Laodicea's canon 60 "
            "list — can't be verified.",
      related=("012", "013", "001"), idmap=lambda c: "S011-" + c.replace("-", ""),
      diagram="canon"),
    S("012", "012-geneva-bible-1560", "The 1560 Geneva Bible",
      "Study 012", (8, 5, 1, 0), related=("011", "013"),
      idmap=lambda c: "S012-" + c.replace("-", "")),
    S("013", "013-ethiopian-bible-81-books",
      "The Ethiopian Bible and the 81-Book Canon", "Study 013",
      (3, 3, 5, 1), related=("001", "011", "004"),
      idmap=lambda c: "S013-" + c.replace("-", "")),
    S("014", "014-torah-five-books-witnesses",
      "The Torah — the Five Books and Their Witnesses", "Study 014",
      (7, 3, 8, 0), related=("011", "013", "001"),
      idmap=lambda c: "S014-" + c.replace("-", "")),
]
BY_NUM = {s["num"]: s for s in STUDIES}

# ------------------------------------------------------------- rendering
def esc(t):
    return html.escape(t, quote=False)

def inline(text):
    """Inline markdown subset: code, links, bold, italic. Input is raw
    markdown; output is HTML. The studies contain no markdown links, but
    the renderer supports them (library-relative targets are rewritten
    by rewrite_href)."""
    out = esc(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    def link(m):
        label, href = m.group(1), m.group(2)
        return f'<a href="{rewrite_href(href)}">{label}</a>'
    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", out)
    return out

def rewrite_href(href):
    return href  # studies carry no markdown links today; identity is safe

def plain_of(block_html):
    t = re.sub(r"<[^>]+>", "", block_html)
    return html.unescape(t)

def normq(t):
    """Quote-insensitive comparison form (studies mix straight and
    curly quotes; anchors are written either way)."""
    return (t.replace("“", '"').replace("”", '"')
             .replace("‘", "'").replace("’", "'"))

def verdict_of(text):
    """First verdict phrase in a cell's raw markdown -> letter."""
    for phrase, letter in VERDICT_PHRASES:
        if re.search(r"\*\*\s*" + re.escape(phrase), text, re.I):
            return letter
    for phrase, letter in VERDICT_PHRASES:
        if text.strip().lower().startswith(phrase.lower()):
            return letter
    return None

def chipify(cell_html, letter):
    """Wrap the first verdict phrase in a chip span (text + class; the
    symbol is CSS, the words stay).

    Cross-Walk 037: when the phrase arrives wrapped in <strong>...</strong>
    (inline() has already rendered the markdown bold), the trailing
    </strong> is consumed into the match and re-emitted INSIDE the
    span, so the chip is well-nested:
    <span class="chip ..."><strong>Holds up</strong></span>. The close
    is moved only as the pair of a consumed opening <strong>; on every
    other path the match still ends at the phrase, byte-for-byte as
    before (a </strong> following a non-bold phrase is left untouched).
    """
    cls = CHIP_CLASS[letter]
    for phrase in ("Doesn't hold", "Partly holds", "Holds up",
                   "Can't verify", "Does not hold"):
        pat = re.compile(r"(<strong>)?(" + re.escape(phrase) + r")(</strong>)?", re.I)
        m = pat.search(cell_html)
        if m:
            if m.group(1) and m.group(3):
                return (cell_html[:m.start()] + f'<span class="chip {cls}">'
                        + m.group(1) + m.group(2) + m.group(3) + "</span>"
                        + cell_html[m.end():])
            return (cell_html[:m.start()] + f'<span class="chip {cls}">'
                    + (m.group(1) or "") + m.group(2) + "</span>"
                    + cell_html[m.end(2):])
    return cell_html

ID_CELL = re.compile(
    r"^\*?\*?([A-Z]{1,3}-\d+[a-z]?|\d{1,2})\*?\*?(\s*\[.*\])?\s*$")

def render_table(lines, study, state):
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    # A table run whose second line is not a --- separator is a
    # CONTINUATION of an earlier table (Study 003's claim table is
    # split by a cross-reference blockquote): render its rows with no
    # header of their own.
    has_header = len(rows) >= 2 and \
        re.match(r"^[\s:|-]+$", "|".join(rows[1])) and "-" in rows[1][0]
    if has_header:
        header, body = rows[0], rows[2:]  # rows[1] is the --- separator
    else:
        header, body = None, rows
    out = ['<div class="tablewrap"><table>']
    if header:
        out.append("<thead><tr>" + "".join(
            f"<th>{inline(c)}</th>" for c in header) + "</tr></thead>")
    out.append("<tbody>")
    for cells in body:
        attrs = ""
        cid = None
        first = cells[0] if cells else ""
        m = ID_CELL.match(first.replace("**", "").strip())
        verdict = None
        for c in cells[1:]:
            verdict = verdict_of(c)
            if verdict:
                break
        if m and study["idmap"] and verdict:
            cid = study["idmap"](m.group(1))
            attrs = f' data-claim="{cid}" data-verdict="{verdict}"'
            extra = study["row_extra"].get(cid)
            if extra:
                ids = " ".join([cid] + [e[0] for e in extra])
                vs = " ".join([verdict] + [e[1] for e in extra])
                attrs = f' data-claim="{ids}" data-verdict="{vs}"'
            state["annotated"].append(cid)
        elif not m and study["textrows"] and verdict:
            key = plain_of(inline(first))
            for k, (tid, tv) in study["textrows"].items():
                if k.lower() in key.lower() and tv == verdict:
                    attrs = f' data-claim="{tid}" data-verdict="{tv}"'
                    state["annotated"].append(tid)
                    break
        rendered = []
        for i, c in enumerate(cells):
            h = inline(c)
            if verdict and i > 0 and verdict_of(c) == verdict:
                h = chipify(h, verdict)
                verdict = None  # chip once per row
            rendered.append(f"<td>{h}</td>")
        out.append(f"<tr{attrs}>" + "".join(rendered) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)

def render_list(items, pos=0, base=None):
    """Indent-nested list rendering: items deeper than the current base
    indent become a nested list inside the previous item."""
    if base is None:
        base = items[pos][0]
    ordered = items[pos][1][0].isdigit()
    tag = "ol" if ordered else "ul"
    out = [f"<{tag}>"]
    while pos < len(items):
        ind, _mark, txt = items[pos]
        if ind < base:
            break
        if ind > base:
            sub, pos = render_list(items, pos, ind)
            out[-1] = out[-1][:-len("</li>")] + "\n" + sub + "\n</li>"
            continue
        out.append(f"<li>{inline(txt)}</li>")
        pos += 1
    out.append(f"</{tag}>")
    return "\n".join(out), pos

def slugify(text, state):
    base = re.sub(r"[^a-z0-9]+", "-", plain_of(text).lower()).strip("-")[:64]
    base = base or "section"
    n = state["slugs"].get(base, 0) + 1
    state["slugs"][base] = n
    return base if n == 1 else f"{base}-{n}"

def render_blocks(lines, study, state, top=True):
    """Render markdown blocks. Returns list of (kind, html) so anchor
    annotation can find blocks afterwards."""
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        hm = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if hm:
            level = len(hm.group(1))
            text = hm.group(2).strip()
            if top and level == 1:
                state["h1"] = text
                i += 1
                continue
            hid = slugify(text, state)
            tag = f"h{level}"
            if top and level == 2:
                state["contents"].append((hid, plain_of(inline(text))))
                blocks.append(("heading", f'<h2 id="{hid}">{inline(text)}</h2>'))
            else:
                blocks.append(("heading", f'<{tag} id="{hid}">{inline(text)}</{tag}>'))
            i += 1
            continue
        if re.match(r"^\s*(-{3,}|\*{3,})\s*$", ln):
            blocks.append(("hr", "<hr>"))
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            tbl = []
            while i < n and lines[i].lstrip().startswith("|"):
                tbl.append(lines[i])
                i += 1
            if len(tbl) >= 2:
                blocks.append(("table", render_table(tbl, study, state)))
            else:
                blocks.append(("p", "<p>" + inline(" ".join(tbl)) + "</p>"))
            continue
        if ln.lstrip().startswith(">"):
            q = []
            while i < n and lines[i].lstrip().startswith(">"):
                q.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner = render_blocks(q, study, state, top=False)
            blocks.append(("quote", "<blockquote>\n" + "\n".join(
                h for _k, h in inner) + "\n</blockquote>"))
            continue
        lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
        if lm:
            items = []
            while i < n:
                m2 = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if not m2:
                    if items and lines[i].strip():
                        items[-1][2] += " " + lines[i].strip()
                        i += 1
                        continue
                    break
                items.append([len(m2.group(1)), m2.group(2), m2.group(3)])
                i += 1
            blocks.append(("list", render_list(items)[0]))
            continue
        # paragraph: gather until blank or a block starter
        para = [ln.strip()]
        i += 1
        while i < n and lines[i].strip() and not re.match(
                r"^(#{1,4}\s|\s*\||\s*>|\s*([-*]|\d+\.)\s|\s*(-{3,}|\*{3,})\s*$)",
                lines[i]):
            para.append(lines[i].strip())
            i += 1
        blocks.append(("p", "<p>" + inline(" ".join(para)) + "</p>"))
    return blocks

# ------------------------------------------------------------- diagrams
def svg_wrap(text, width_chars):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width_chars and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines

def flow_svg(title, nodes, label):
    """Vertical flow, 320-unit viewBox, large type (CG-D64: legible at
    320 CSS px without zoom — the viewBox IS 320 wide, text 13–15 units).
    nodes: (heading, status-line)."""
    W, X, BW = 320, 8, 304
    parts, y = [], 30
    parts.append(f'<svg viewBox="0 0 {W} HEIGHT" role="img" '
                 f'aria-label="{esc(label)}">')
    parts.append(f'<text class="svg-title" x="{W//2}" y="20" '
                 f'text-anchor="middle">{esc(title)}</text>')
    for head, status in nodes:
        hl = svg_wrap(head, 34)
        sl = svg_wrap(status, 40)
        h = 16 + 17 * len(hl) + 14 * len(sl) + 10
        parts.append(f'<rect class="box" x="{X}" y="{y}" width="{BW}" '
                     f'height="{h}" rx="3"/>')
        ty = y + 22
        for line in hl:
            parts.append(f'<text x="{W//2}" y="{ty}" text-anchor="middle">'
                         f'{esc(line)}</text>')
            ty += 17
        for line in sl:
            parts.append(f'<text class="svg-small" x="{W//2}" y="{ty}" '
                         f'text-anchor="middle">{esc(line)}</text>')
            ty += 14
        y += h
        parts.append(f'<line class="arrow" x1="{W//2}" y1="{y}" '
                     f'x2="{W//2}" y2="{y + 14}"/>')
        parts.append(f'<path class="arrow" d="M {W//2 - 4} {y + 9} '
                     f'L {W//2} {y + 15} L {W//2 + 4} {y + 9}"/>')
        y += 16
    total = y - 16 + 8
    parts[0] = parts[0].replace("HEIGHT", str(total))
    parts.append("</svg>")
    return "\n".join(parts)

COMMA_NODES = [
    ("Earliest Greek witnesses: the short text",
     "Sinaiticus & Vaticanus read at first hand — no Comma (E-17, restated)"),
    ("The Latin tradition",
     "The Comma arises in Latin, gloss to text (E-09: its Greek is Latin-dependent)"),
    ("Erasmus 1516 & 1519",
     "Prints the short text; annotation argues from the Greek copies (E-01–E-03)"),
    ("Erasmus 1522 — the third edition",
     "Adds the Comma after GA 61 is produced in England (E-05–E-08)"),
    ("The Textus Receptus",
     "Carries the Comma through the printed Greek tradition"),
    ("King James Version, 1611",
     "The Comma in English: 'the Father, the Word, and the Holy Ghost'"),
]
COMMA_TEXT_EQUIV = (
    "The same flow in words: the earliest Greek witnesses (Sinaiticus and "
    "Vaticanus, both read at first hand for this project) carry the short "
    "text with no Comma; the Comma arose in the Latin tradition; Erasmus "
    "printed the short text in 1516 and 1519, then added the Comma in his "
    "1522 third edition after the Greek codex GA 61 was produced in "
    "England; the Textus Receptus carried it through the printed Greek "
    "tradition, and the King James Version of 1611 carried it into "
    "English. Every step is graded in the scorecard below (Study 008, "
    "claims E-01–E-17).")

CANON_ROWS = [
    ("late 2nd c. (or 4th)", "Muratorian Fragment"),
    ("c. 230s–250", "Origen, via Eusebius"),
    ("c. 313–325", "Eusebius's classification"),
    ("4th c. list", "Codex Claromontanus catalogue"),
    ("c. 360", "Cheltenham / Mommsen catalogue"),
    ("c. 360s", "Laodicea, canons 59–60"),
    ("367", "Athanasius, Festal Letter 39 — first exact 27"),
    ("391–394", "Jerome"),
    ("c. 397", "Augustine"),
    ("393 / 397 / 419", "Hippo and Carthage"),
    ("by 5th c.", "Syriac Peshitta — 22 NT books"),
    ("from 5th c.", "Armenian tradition"),
    ("broader canon", "Ethiopian tradition — NT 35, OT 46"),
    ("1442", "Florence, Decree for the Jacobites"),
    ("1546", "Trent, Session IV"),
    ("1672", "Jerusalem — the Orthodox settlement"),
]

def canon_svg():
    W, row_h = 320, 30
    total = 30 + row_h * len(CANON_ROWS) + 8
    parts = [f'<svg viewBox="0 0 {W} {total}" role="img" '
             'aria-label="Timeline of the sixteen canon lists compared '
             'in Study 011, from the Muratorian Fragment to Jerusalem '
             '1672">',
             f'<text class="svg-title" x="{W//2}" y="20" '
             'text-anchor="middle">Sixteen canon lists, in order</text>',
             f'<line class="axis" x1="86" y1="30" x2="86" '
             f'y2="{total - 10}"/>']
    y = 30
    for date, name in CANON_ROWS:
        parts.append(f'<circle class="tick" cx="86" cy="{y + 17}" r="3"/>')
        dl = svg_wrap(date, 12)
        for j, line in enumerate(dl):
            parts.append(f'<text class="svg-small" x="80" '
                         f'y="{y + 14 + 12 * j}" text-anchor="end">'
                         f'{esc(line)}</text>')
        nl = svg_wrap(name, 26)
        for j, line in enumerate(nl):
            parts.append(f'<text x="96" y="{y + 15 + 15 * j}">'
                         f'{esc(line)}</text>')
        y += row_h
    parts.append("</svg>")
    return "\n".join(parts)

CANON_TEXT_EQUIV = (
    "The same timeline in words: Muratorian Fragment (late 2nd century, "
    "traditionally; a 4th-century eastern origin is also argued) → Origen "
    "(c. 230s–250) → Eusebius (c. 313–325) → the Claromontanus catalogue "
    "→ Cheltenham (c. 360) → Laodicea (c. 360s) → Athanasius's Festal "
    "Letter 39 (367, the first exact twenty-seven) → Jerome (391–394) → "
    "Augustine (c. 397) → Hippo and Carthage (393/397/419) → the Peshitta "
    "tradition (22 books) → the Armenian tradition → the Ethiopian "
    "broader canon → Florence (1442) → Trent (1546) → Jerusalem (1672). "
    "The full comparison is §1 of the study below.")

DIAGRAMS = {
    "comma": (lambda: flow_svg("How the Comma reached print", COMMA_NODES,
                               "Flow chart: the Johannine Comma's "
                               "transmission from the earliest Greek "
                               "witnesses to the King James Version"),
              COMMA_TEXT_EQUIV),
    "canon": (canon_svg, CANON_TEXT_EQUIV),
}

# ------------------------------------------------------------- assembly
def annotate(blocks, study):
    """Apply the prose-anchor annotations. Fail-closed: every anchor
    must match exactly one block element."""
    done = []
    for anchor in study["anchors"]:
        if anchor[0] == "after_heading":
            _kind, head_text, ids, letters = anchor
            target = None
            for idx, (kind, h) in enumerate(blocks):
                if kind == "heading" and normq(head_text.lower()) in \
                        normq(plain_of(h).lower()):
                    for j in range(idx + 1, len(blocks)):
                        if blocks[j][0] == "p":
                            target = (j, blocks[j][1])
                            break
                    break
            if target is None:
                raise SystemExit(f"build_articles: {study['num']}: "
                                 f"after_heading anchor not found: {head_text}")
            idx, h = target
            attrs = (f' data-claim="{" ".join(ids)}" '
                     f'data-verdict="{" ".join(letters)}"')
            blocks[idx] = ("p", h.replace("<p>", f"<p{attrs}>", 1))
            done.extend(ids)
            continue
        needle, ids, letters = anchor
        # Candidate elements: each paragraph block, and each <li> inside
        # a list block. The anchor must match exactly ONE candidate.
        cands = []
        for idx, (kind, h) in enumerate(blocks):
            if kind == "p":
                if normq(needle.lower()) in normq(plain_of(h).lower()):
                    cands.append((idx, None))
            elif kind == "list":
                for seg in re.findall(r"<li>.*?</li>", h, flags=re.S):
                    if normq(needle.lower()) in \
                            normq(plain_of(seg).lower()):
                        cands.append((idx, seg))
        if len(cands) != 1:
            raise SystemExit(f"build_articles: {study['num']}: anchor "
                             f"matched {len(cands)} elements: "
                             f"{needle[:60]}")
        idx, seg = cands[0]
        kind, h = blocks[idx]
        attrs = (f' data-claim="{" ".join(ids)}" '
                 f'data-verdict="{" ".join(letters)}"')
        if seg is None:
            blocks[idx] = (kind, h.replace("<p>", f"<p{attrs}>", 1))
        else:
            new_seg = seg.replace("<li>", f"<li{attrs}>", 1)
            blocks[idx] = (kind, h.replace(seg, new_seg, 1))
        done.extend(ids)
    return done

def build_article(study):
    src = (STUDIES_SRC / f"{study['slug']}.md").read_text(encoding="utf-8")
    lines = src.split("\n")
    state = {"slugs": {}, "contents": [], "annotated": [], "h1": ""}
    blocks = render_blocks(lines, study, state)
    # plain terms: the study's own head blockquote moves to the template
    # slot (001/012/013); the rest use the config text.
    plain = study["plain"]
    if plain is None:
        for idx, (kind, h) in enumerate(blocks):
            if kind == "quote" and "In plain terms" in plain_of(h):
                inner = plain_of(h)
                plain = inner.split("In plain terms.", 1)[1].strip()
                del blocks[idx]
                break
        if plain is None:
            raise SystemExit(f"build_articles: {study['num']}: no "
                             "plain-terms block found or configured")
    annotated = annotate(blocks, study)
    all_ids = state["annotated"] + annotated
    body = "\n".join(h for _k, h in blocks)
    h, p, d, cv = study["tally"]
    contents = "\n".join(
        f'<li><a href="#{hid}">{esc(t)}</a></li>'
        for hid, t in state["contents"])
    parts = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="en">')
    parts.append("<head>")
    parts.append('<meta charset="utf-8">')
    parts.append('<meta name="viewport" content="width=device-width, '
                 'initial-scale=1">')
    parts.append(f"<title>Study {study['num']} — {esc(study['title'])} "
                 "| The Bible Project</title>")
    parts.append('<meta name="description" content="Study '
                 f"{study['num']} of the Bible Project: "
                 f"{esc(study['title'])}. Every claim graded against the "
                 'primary record.">')
    parts.append('<meta http-equiv="Content-Security-Policy" '
                 'content="default-src \'self\'; script-src \'self\'; '
                 'style-src \'self\'; img-src \'self\'; font-src \'self\'; '
                 'connect-src \'self\'; object-src \'none\'; '
                 'base-uri \'none\'; form-action \'none\'">')
    parts.append('<link rel="stylesheet" href="../theme.css">')
    parts.append("<!-- BEGIN meta:social -->\n<!-- END meta:social -->")
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<!-- BEGIN shared:nav -->\n<!-- END shared:nav -->")
    parts.append("<!-- BEGIN shared:crumbs -->\n<!-- END shared:crumbs -->")
    parts.append('<main class="article-main" id="content" tabindex="-1">')
    parts.append('<article class="study">')
    parts.append('<header class="art-head">')
    filed = "18 December 2026" if int(study["num"]) <= 7 \
        else "19 December 2026"
    parts.append(f'<p class="vmeta">Study {study["num"]} · The Bible '
                 f'Project · Filed {filed}</p>')
    # The article's heading is the study's own H1, captured by the
    # renderer — the rendering does not retitle the filed work. The
    # config title remains the short form used in listings/metadata.
    parts.append(f"<h1>{esc(state['h1'] or study['title'])}</h1>")
    parts.append(f'<p class="tally-line"><strong>Graded claims:</strong> '
                 f'{h + p + d + cv} — {h} hold up · {p} partly hold · '
                 f"{d} don't hold · {cv} can't verify. "
                 'Every verdict below is the filed verdict; the claim '
                 'IDs match the project\'s claim register.</p>')
    parts.append('<div class="plaint" id="plain-terms">')
    parts.append("<h2>In plain terms</h2>")
    parts.append(f"<p>{esc(plain)}</p>")
    parts.append("</div>")
    if contents:
        parts.append('<nav class="art-contents" aria-label="Contents">')
        parts.append("<p><strong>Contents</strong></p>")
        parts.append(f"<ul>\n{contents}\n</ul>")
        parts.append("</nav>")
    parts.append("</header>")
    parts.append('<div class="art-body">')
    parts.append(body)
    parts.append("</div>")
    if study["diagram"]:
        gen, equiv = DIAGRAMS[study["diagram"]]
        parts.append('<section class="diagram" aria-label="Diagram">')
        parts.append(gen())
        parts.append(f'<p class="small">{esc(equiv)}</p>')
        parts.append("</section>")
    if study["figures"]:
        parts.append('<section class="evidence-figs">')
        parts.append("<h2>The evidence, photographed</h2>")
        for fig in study["figures"]:
            parts.append('<figure class="evidence">')
            parts.append(f'<img src="{fig["src"]}" alt="{esc(fig["alt"])}" '
                         f'width="{fig["w"]}" height="{fig["h"]}" '
                         'loading="lazy">')
            parts.append(f"<figcaption>{fig['caption']}</figcaption>")
            parts.append("</figure>")
        parts.append("</section>")
    if study["evidence"]:
        # Round 5 (Cross-Walk 035, D-17/D-21): the article links out to
        # the evidence and explorer pages built from its own dossiers;
        # those pages link back (guarded by regression check 25).
        parts.append('<nav class="related evidence-nav" '
                     'aria-label="Evidence pages">')
        parts.append("<h2>See the evidence</h2>")
        parts.append("<ul>")
        for href, label in study["evidence"]:
            parts.append(f'<li><a href="{href}">{esc(label)}</a></li>')
        parts.append("</ul>")
        parts.append("</nav>")
    if study["related"]:
        parts.append('<nav class="related" aria-label="Related studies">')
        parts.append("<h2>Related studies</h2>")
        parts.append("<ul>")
        for rn in study["related"]:
            r = BY_NUM[rn]
            parts.append(f'<li><a href="{r["slug"]}.html">Study {rn} — '
                         f'{esc(r["title"])}</a></li>')
        parts.append("</ul>")
        parts.append("</nav>")
    parts.append('<p class="src-note">This article is a rendering of the '
                 'filed study. The record copy — the operative text — is '
                 f'<a href="../ai/studies/{study["slug"]}.md">'
                 f'ai/studies/{study["slug"]}.md</a> in the source '
                 'library; the graded claims stand in the '
                 '<a href="../ai/reference/claim-register.md">claim '
                 'register</a>. <a href="../docs.html">Back to the '
                 'Document Library</a>.</p>')
    parts.append("</article>")
    parts.append("</main>")
    parts.append("<!-- BEGIN shared:footer -->\n<!-- END shared:footer -->")
    parts.append("</body>")
    parts.append("</html>")
    return "\n".join(parts) + "\n", all_ids

def main():
    check = "--check" in sys.argv[1:]
    outdir = SITE / "studies"
    outdir.mkdir(exist_ok=True)
    drift = []
    for study in STUDIES:
        text, _ids = build_article(study)
        p = outdir / f"{study['slug']}.html"
        before = p.read_text(encoding="utf-8") if p.exists() else None
        if before != text:
            drift.append(p.name)
            if not check:
                p.write_text(text, encoding="utf-8")
    if check:
        if drift:
            print("DRIFT — articles differ from generation: "
                  + ", ".join(drift))
            return 1
        print("articles match generation (13)")
        return 0
    print("articles generated: " + (", ".join(drift) if drift
                                    else "no change (idempotent)"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
