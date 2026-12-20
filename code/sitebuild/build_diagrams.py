#!/usr/bin/env python3
"""build_diagrams.py — Round 4 Phase 2 page diagrams (Cycle 18).

Generates the two diagrams that live on hand-maintained pages, between
marker pairs, from filed data only (Rule 44: every label traces to a
filed record):

  * index.html — "How a claim gets graded": the four-step flow
    (claim stated exactly -> primary record -> four verdicts ->
    corrections on the record), from the project's filed method
    (PROJECT-RULES.md; the homepage's own grading guide).
  * giants.html — the CG-D48 narrative sequence: the thirteen
    Aramaic-attested items in the filed editorial order of the
    narrative map (giants/narrative-map.md, as presented on the page),
    with the Manichaean-only items in a separate lane, never merged.

Both SVGs use a 320-unit viewBox with 12.5–15-unit type, so they are
legible at 320 CSS px without pinch-to-zoom (CG-D64). Each generated
block carries its text equivalent beside the SVG.

Modes: (default) generate; --check = drift gate.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import build_articles as ba  # noqa: E402  (flow_svg / svg_wrap / esc)

GRADING_NODES = [
    ("A claim is stated exactly",
     "As its supporters state it — no straw men"),
    ("Checked against the primary record",
     "Manuscripts, editions, artefacts, excavation reports"),
    ("Graded in four verdicts",
     "Holds up · Partly holds · Doesn't hold · Can't verify"),
    ("Corrections stay on the record",
     "An error found later is corrected openly, never quietly edited"),
]
GRADING_EQUIV = (
    "The same flow in words: a claim is stated exactly as its supporters "
    "state it; it is checked against the primary record — manuscripts, "
    "editions, artefacts, excavation reports; it is graded holds up, "
    "partly holds, doesn't hold, or can't verify; and any error found "
    "later is corrected on the record, never quietly edited.")

ARAMAIC = [
    ("1", "A violent earth", "Aramaic — 1Q23"),
    ("2", "The giants devour the earth", "Aramaic — 4Q531"),
    ("3", "The cry of the slain", "Aramaic — 4Q530"),
    ("4", "The earth complains of the Watchers", "Aramaic — 4Q203"),
    ("5", "Mahaway's dream: the tablet in the water", "Aramaic — 2Q26; 6Q8"),
    ("6", "The giants question Mahaway", "Aramaic — 6Q8"),
    ("7", "Hahyah's dream: the garden", "Aramaic — 4Q530"),
    ("8", "Ohyah's dream: the throne", "Aramaic — 4Q530"),
    ("9", "Gilgamesh among the giants", "Aramaic — 4Q530; 4Q531; 4Q203"),
    ("10", "The decision to ask Enoch", "Aramaic — 4Q530"),
    ("11", "Mahaway's journey", "Aramaic, partial — 4Q530"),
    ("12", "Enoch's answer: the two tablets", "Aramaic — 4Q203"),
    ("13", "The names on the record", "Aramaic — as cited"),
]
MANICHAEAN = [
    ("M1", "The frame of the two hundred", "Manichaean only"),
    ("M2", "Mahaway's winged flight, in full", "Manichaean only"),
    ("M3", "Sām against the Leviathan", "Manichaean only"),
    ("M4", "The 400,000 just men", "Manichaean only"),
    ("M5", "The ending: the four angels", "Manichaean only"),
]
GIANTS_EQUIV = (
    "The same sequence in words — Aramaic lane, in the filed order: "
    "(1) a violent earth (1Q23); (2) the giants devour the earth "
    "(4Q531); (3) the cry of the slain (4Q530); (4) the earth complains "
    "of the Watchers (4Q203); (5) Mahaway's dream of the tablet in the "
    "water (2Q26; 6Q8); (6) the giants question Mahaway (6Q8); "
    "(7) Hahyah's dream of the garden (4Q530); (8) Ohyah's dream of the "
    "throne (4Q530); (9) Gilgamesh among the giants (4Q530; 4Q531; "
    "4Q203); (10) the decision to ask Enoch (4Q530); (11) Mahaway's "
    "journey (4Q530 — partial); (12) Enoch's answer, the two tablets "
    "(4Q203); (13) the names on the record. Manichaean lane, kept "
    "separate: the frame of the two hundred; Mahaway's winged flight in "
    "full; Sām against the Leviathan; the 400,000 just men; the ending "
    "of the four angels. Items 7–8 are the two dreams; reading them as "
    "Noah and his sons is scholarly inference, flagged as such in the "
    "text below — it is not drawn here as attested fact.")

def giants_svg():
    W = 320
    parts, y = [], 30
    total_holder = []
    parts.append('<svg viewBox="0 0 320 HEIGHT" role="img" '
                 'aria-label="Narrative sequence diagram: the thirteen '
                 'Aramaic-attested items of the Book of Giants in the '
                 'filed editorial order, with the five Manichaean-only '
                 'items in a separate lane">')
    parts.append(f'<text class="svg-title" x="160" y="20" '
                 'text-anchor="middle">The story the fragments tell — '
                 'in order</text>')
    def lane(title, rows, y):
        parts.append(f'<text class="lane-note" x="8" y="{y + 12}">'
                     f'{ba.esc(title)}</text>')
        y += 20
        for num, name, tag in rows:
            parts.append(f'<rect class="box" x="8" y="{y}" width="304" '
                         f'height="34" rx="3"/>')
            parts.append(f'<text x="16" y="{y + 15}">'
                         f'{ba.esc(num)} · {ba.esc(name)}</text>')
            parts.append(f'<text class="svg-small" x="16" y="{y + 29}">'
                         f'{ba.esc(tag)}</text>')
            y += 38
        return y
    y = lane("ARAMAIC — ATTESTED IN THE QUMRAN COPIES", ARAMAIC, y)
    note = ba.svg_wrap("Items 7–8 are the two dreams. Reading them as "
                       "Noah and his sons is scholarly inference — "
                       "flagged in the text, not drawn as fact.", 46)
    for line in note:
        parts.append(f'<text class="svg-small" x="8" y="{y + 12}">'
                     f'{ba.esc(line)}</text>')
        y += 14
    y += 8
    y = lane("MANICHAEAN ONLY — A SEPARATE LANE, NEVER MERGED",
             MANICHAEAN, y)
    total = y + 4
    parts[0] = parts[0].replace("HEIGHT", str(total))
    parts.append("</svg>")
    return "\n".join(parts)

def block(kind):
    if kind == "grading":
        svg = ba.flow_svg("How a claim gets graded", GRADING_NODES,
                          "Flow chart: how a claim gets graded — claim, "
                          "primary sources, four grades, corrections on "
                          "record")
        return ('<div class="diagram">\n' + svg +
                f'\n<p class="small">{ba.esc(GRADING_EQUIV)}</p>\n</div>')
    svg = giants_svg()
    return ('<div class="diagram">\n' + svg +
            f'\n<p class="small">{ba.esc(GIANTS_EQUIV)}</p>\n</div>')

TARGETS = [
    ("index.html", "<!-- BEGIN diagram:grading -->",
     "<!-- END diagram:grading -->", "grading"),
    ("giants.html", "<!-- BEGIN diagram:giants-seq -->",
     "<!-- END diagram:giants-seq -->", "giants"),
]

def main():
    check = "--check" in sys.argv[1:]
    drift = []
    for rel, start, end, kind in TARGETS:
        p = SITE / rel
        text = p.read_text(encoding="utf-8")
        if text.count(start) != 1 or text.count(end) != 1:
            raise SystemExit(f"build_diagrams: {rel}: marker pair "
                             f"{start} not found exactly once")
        head, rest = text.split(start, 1)
        _old, tail = rest.split(end, 1)
        new = head + start + "\n" + block(kind) + "\n" + end + tail
        if new != text:
            drift.append(rel)
            if not check:
                p.write_text(new, encoding="utf-8")
    if check:
        if drift:
            print("DRIFT — diagrams differ: " + ", ".join(drift))
            return 1
        print("diagrams match generation")
        return 0
    print("diagrams generated: " + (", ".join(drift) if drift
                                    else "no change (idempotent)"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
