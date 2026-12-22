#!/usr/bin/env python3
"""build_meta.py — Round 4 sharing cluster (Cross-Walk 027, CG-D57/D60).

Generates, for EVERY HTML page of the site:

  * the social/sharing block inside <head>, between the markers
        <!-- BEGIN meta:social --> ... <!-- END meta:social -->
    carrying Open Graph (title, description, type, canonical url,
    image + dimensions + alt), Twitter card fields, and the canonical
    link. Any pre-existing hand-written og:/twitter:/canonical tags in
    the head are removed first — the generated block is the only one.
  * site/og-image.png — the Parchment Archive share image (1200x630),
    drawn by this script from project text and the theme.css palette
    only. No external image, no third-party art. Font: DejaVu Serif
    (system font, free licence). Provenance is stated in the design
    register (Cycle 17) and in this file.
  * site/favicon.png — the browser icon (96x96), the same identity at
    icon size, drawn by this script the same way (Cross-Walk 036).

Accuracy discipline (CG-D60): every description below was written
against the filed record and reviewed against the pages' own verdicts;
nothing in the metadata announces work that is not published, and the
Giants description states the reading edition is in preparation.
Metadata correctness is what this build verifies (regression check 18);
how Facebook or any other platform RENDERS the card is not tested here
and is not claimed (CG-D57, second half — OPEN).

Modes:
  (default)  generate: rewrite pages whose block differs; write image.
  --check    gate: exit 1 on any drift (wired into check_regression.py
             as check 18). Generation is a fixed point, like build_site.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
BASE = "https://bible-project-ahh.pages.dev/"
IMAGE = "og-image.png"

M_START = "<!-- BEGIN meta:social -->"
M_END = "<!-- END meta:social -->"

# rel -> (og:type, plain-English description). Titles are taken from
# each page's own <title> so the card can never drift from the page.
META = {
    "index.html": ("website",
        "Ancient manuscripts, checked claim by claim. Read the studies — "
        "Enoch, the Book of Giants, the Geneva and Ethiopian Bibles — with "
        "every verdict graded against the primary record."),
    "404.html": ("website",
        "That page is not in the Bible Project's published record. "
        "Return to the homepage, or browse the Document Library."),
    "overview.html": ("website",
        "The Bible Project at a glance: what has been investigated, what "
        "the record shows, and what remains open — tallies, charts, and "
        "routes into the evidence."),
    "docs.html": ("website",
        "Every study, reference work, and ledger of the Bible Project, "
        "each with its status label — operative, fragmentary, superseded — "
        "stated on the page."),
    "ai.html": ("website",
        "The Bible Project's whole record on one page for AI readers: "
        "studies, registers, verdicts, and corrections, with statuses "
        "that are part of the record."),
    "security.html": ("website",
        "How this site is built, checked, and published: security "
        "headers, integrity verification, and the limits of what the "
        "checks establish."),
    "progress.html": ("website",
        "Where the Bible Project stands — scholarly research, open "
        "investigations, website development, and publication & "
        "verification, reported separately and never merged."),
    "glossary.html": ("website",
        "The Bible Project's research terms and status words, defined in "
        "plain language with examples from the filed record."),
    "search.html": ("website",
        "Search the filed record — studies, claims, witnesses, and "
        "registers — with an index generated from the published library "
        "at build time."),
    "giants.html": ("article",
        "The Book of Giants: what actually survives of the lost book — "
        "nine Qumran manuscripts and a Manichaean retelling, the story "
        "the fragments tell, and the gaps marked. The reading edition "
        "is in preparation."),
    "investigations/ch-001.html": ("article",
        "Investigation CH-001: the blank column after Mark 16:8 in Codex "
        "Vaticanus — what the page shows, what a survey of all 302 New "
        "Testament pages found, and what remains open."),
    "evidence/sinaiticus-1john5.html": ("article",
        "Evidence page: Codex Sinaiticus at 1 John 5 — the leaf itself, "
        "the short text read at first hand, layer by layer, with the "
        "limits of the image stated."),
    "evidence/vaticanus-1john5.html": ("article",
        "Evidence page: Codex Vaticanus, page 1441, at 1 John 5 — the "
        "page itself, the short text read at first hand, and where this "
        "codex parts from Sinaiticus."),
    "evidence/vaticanus-mark16.html": ("article",
        "Evidence page: Codex Vaticanus, page 1303, at the end of Mark — "
        "the text stops at 16:8 and a whole column stands blank; what "
        "that shows, and what it does not."),
    "evidence/1john5-explorer.html": ("article",
        "Passage explorer: 1 John 5:6–10 through its earliest witnesses "
        "— the passage, the two codices examined at first hand, and the "
        "graded claims with their filed verdicts."),
    "evidence/mark16-explorer.html": ("article",
        "Passage explorer: the ending of Mark — 16:8, the blank column, "
        "the competing endings, and the graded claims with their filed "
        "verdicts."),
    "studies/001-enoch-and-the-canon.html": ("article",
        "Study 001: 1 Enoch and the Canon — canonical in Ethiopia, quoted "
        "by Jude, and never in a single 'original canon'. Eleven claims "
        "graded against the record."),
    "studies/002-conspiracy-starters.html": ("article",
        "Study 002: five conspiracy claims vs. the record — Nicaea, "
        "Constantine, the scrolls, and the 'banned books'. Eight claims "
        "graded; the kernels that hold are stated exactly."),
    "studies/003-language-writing-abraham.html": ("article",
        "Study 003: language, writing, and the Abraham connection — "
        "cuneiform, the alphabet's real descent, and what archaeology "
        "shows. Eight claims graded."),
    "studies/004-jubilees-and-the-canon.html": ("article",
        "Study 004: Jubilees and the Canon — scripture at Qumran, never "
        "removed, never hidden, complete only in Ethiopia. Eight claims "
        "graded."),
    "studies/005-jasher-lost-and-later.html": ("article",
        "Study 005: Jasher — the lost book Joshua cites, and the medieval "
        "book that took its name. Ten claims graded."),
    "studies/006-luke-22-43-44-dossier.html": ("article",
        "Study 006: Luke 22:43–44 — the angel and the bloody sweat, a "
        "variant dossier. Eleven claims graded; the verses are a very "
        "early addition."),
    "studies/007-abraham-ur-dossier.html": ("article",
        "Study 007: Abraham and Ur — the dossier. 'Ur of the Chaldees', "
        "Woolley's flood layer, camels, and the limits of the record. "
        "Fifteen claims graded."),
    "studies/008-erasmus-johannine-comma.html": ("article",
        "Study 008: Erasmus and the Johannine Comma, 1516–1535 — how a "
        "Latin gloss reached the printed Greek text. Eighteen claims "
        "graded; the promise legend doesn't hold."),
    "studies/009-ending-of-mark.html": ("article",
        "Study 009: the ending of Mark — 16:8, the longer ending, and "
        "the blank column in Vaticanus. Nineteen claims graded."),
    "studies/010-pericope-adulterae.html": ("article",
        "Study 010: the Pericope Adulterae (John 7:53–8:11) — a loved "
        "passage the earliest manuscripts do not contain. Nineteen "
        "claims graded."),
    "studies/011-canon-list-comparison.html": ("article",
        "Study 011: sixteen canon lists in chronological order, "
        "Muratorian to Jerusalem 1672, compared — with twelve new "
        "claims graded."),
    "studies/012-geneva-bible-1560.html": ("article",
        "Study 012: the 1560 Geneva Bible — its real firsts, the notes "
        "a king called seditious, and the ban that never was. Fourteen "
        "claims graded."),
    "studies/013-ethiopian-bible-81-books.html": ("article",
        "Study 013: the Ethiopian Bible and the 81-book canon — what "
        "the broader canon contains and what the famous claims get "
        "wrong. Twelve claims graded."),
    "studies/014-torah-five-books-witnesses.html": ("article",
        "Study 014: the Torah and its witnesses — the Leningrad and "
        "Aleppo codices, the Samaritan Pentateuch, the Septuagint, "
        "and the Dead Sea Scrolls. Eighteen claims graded."),
}

# The page registry is build_site's — one registry, no second list.
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True  # keep __pycache__ out of the published tree (S-05)
import build_site  # noqa: E402

PAGES = [rel for rel, _prefix, _cur, _trail in build_site.PAGES]


def page_title(text, rel):
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if not m:
        raise SystemExit(f"build_meta: {rel}: no <title> found")
    return (m.group(1).replace("&amp;", "&").replace("&lt;", "<")
            .replace("&gt;", ">").strip())


def esc(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def canonical(rel):
    return BASE if rel == "index.html" else BASE + rel


def render_block(rel, title):
    ogtype, desc = META[rel]
    url = canonical(rel)
    img = BASE + IMAGE
    lines = [
        M_START,
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(desc)}">',
        f'<meta property="og:type" content="{ogtype}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="The Bible Project — '
        'Manuscripts, Canon &amp; Claims Checked Against the Record">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(desc)}">',
        f'<meta name="twitter:image" content="{img}">',
        f'<link rel="canonical" href="{url}">',
        M_END,
    ]
    return "\n".join(lines)


LEGACY = re.compile(
    r'[ \t]*<meta (?:property="og:[^"]*"|name="twitter:[^"]*")[^>]*>\n?'
    r'|[ \t]*<link rel="canonical"[^>]*>\n?', re.M)


def transform(text, rel):
    if rel not in META:
        raise SystemExit(f"build_meta: {rel}: no META entry — add one "
                         f"deliberately (fail-closed)")
    head_end = text.index("</head>")
    head, rest = text[:head_end], text[head_end:]
    head = LEGACY.sub("", head)
    title = page_title(text, rel)
    block = render_block(rel, title)
    if head.count(M_START) == 1 and head.count(M_END) == 1:
        if head.index(M_END) < head.index(M_START):
            raise SystemExit(f"build_meta: {rel}: meta markers REVERSED")
        pre, tmp = head.split(M_START, 1)
        _, post = tmp.split(M_END, 1)
        head = pre + block + post
    elif M_START in head or M_END in head:
        raise SystemExit(f"build_meta: {rel}: unpaired meta markers")
    else:
        head = head.rstrip("\n") + "\n" + block + "\n"
    return head + rest


# ---------------------------------------------------------------- favicon
FAVICON = "favicon.png"


def favicon_bytes():
    """The browser icon (96x96 PNG), drawn by this script from the
    theme.css palette only — the og image's identity at icon size: a
    pale folio leaf, the antique-gold double frame, and the ink
    initial. No external image, no third-party art (Cross-Walk 036,
    audit fix 3). Deterministic for a given Pillow version; --check
    compares bytes, like the og image."""
    from PIL import Image, ImageDraw, ImageFont
    S = 96
    img = Image.new("RGB", (S, S), (253, 248, 234))
    d = ImageDraw.Draw(img)
    d.rectangle([3, 3, S - 4, S - 4], outline=(176, 150, 90), width=3)
    d.rectangle([9, 9, S - 10, S - 10], outline=(110, 83, 22), width=1)
    fnt = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 56)
    box = d.textbbox((0, 0), "B", font=fnt)
    d.text(((S - (box[2] - box[0])) / 2 - box[0],
            (S - (box[3] - box[1])) / 2 - box[1]),
           "B", font=fnt, fill=(36, 26, 13))
    return img


# ---------------------------------------------------------------- og image
def og_image_bytes():
    """The share image, drawn from project text + the theme.css palette
    (--bg #e9ddba, --surface #fdf8ea, --line #b0965a, --acc #6e5316,
    --ink #241a0d, --body #372a15). Deterministic for a given Pillow
    version; --check compares bytes."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), (233, 221, 186))
    d = ImageDraw.Draw(img)
    d.rectangle([36, 36, W - 36, H - 36], fill=(253, 248, 234))
    d.rectangle([36, 36, W - 36, H - 36], outline=(176, 150, 90), width=3)
    d.rectangle([52, 52, W - 52, H - 52], outline=(110, 83, 22), width=1)

    def font(size, bold=False):
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
        return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}",
                                  size)

    def centred(y, text, fnt, fill):
        box = d.textbbox((0, 0), text, font=fnt)
        d.text(((W - (box[2] - box[0])) / 2, y), text, font=fnt, fill=fill)

    centred(150, "THE BIBLE PROJECT", font(72, bold=True), (36, 26, 13))
    d.line([300, 268, W - 300, 268], fill=(176, 150, 90), width=3)
    centred(300, "Manuscripts, Canon & Claims", font(40), (55, 42, 21))
    centred(356, "Checked Against the Record", font(40), (55, 42, 21))
    centred(478, "EVERY CLAIM GRADED  ·  EVERY CORRECTION ON THE RECORD",
            font(21, bold=True), (110, 83, 22))
    return img


def main():
    check = "--check" in sys.argv[1:]
    drift = []
    for rel in PAGES:
        p = SITE / rel
        if not p.exists():
            if rel == "progress.html":
                continue
            raise SystemExit(f"build_meta: required page missing: {rel}")
        before = p.read_text(encoding="utf-8")
        after = transform(before, rel)
        if after != before:
            drift.append(rel)
            if not check:
                p.write_text(after, encoding="utf-8")
    # og image + favicon (both build-generated; --check compares bytes)
    import io
    for name, draw in ((IMAGE, og_image_bytes), (FAVICON, favicon_bytes)):
        buf = io.BytesIO()
        draw().save(buf, format="PNG")
        want = buf.getvalue()
        img_path = SITE / name
        if not img_path.exists() or img_path.read_bytes() != want:
            drift.append(name)
            if not check:
                img_path.write_bytes(want)
    if check:
        if drift:
            print("DRIFT — social metadata/image differ from generated "
                  "output: " + ", ".join(drift))
            return 1
        print("social metadata current on every page; og-image.png and "
              "favicon.png match the generated images")
        return 0
    print("generated: " + (", ".join(drift) if drift else
                           "no change (idempotent)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
