#!/usr/bin/env python3
"""build_recent.py — D-24 events ledger, minimal viable build
(Cross-Walk 027; spec at Cross-Walk 014 §5.5 / design register D-24).

Renders the reader-facing "What's new" blocks from site/recent.json —
the project's dated filing feed — into the marked blocks of the pages
that carry one:

    <!-- BEGIN whatsnew --> ... <!-- END whatsnew -->

in index.html (latest 6 entries) and progress.html (all entries).

Ledger discipline (CG-D61):
  * Every entry is TYPED from its feed `kind` through TYPE_MAP below —
    the four ledger classes (new research / correction / design change
    / verification update). An unmapped kind fails the build loudly;
    no entry is ever silently reclassed.
  * Every entry must carry a `link` to the underlying record it
    reports (a study, a dossier, a cross-walk, the progress page's
    publication record), and the target must exist in the tree —
    a missing link or a dead target fails the build. No entry exists
    without its provenance.
  * Nothing is backfilled or reconstructed: the feed begins at the
    project's founding (December 18, 2026), the rendered block says
    so, and the ledger starts there because the data does.

NOT built here (the D-24 remainder, filed in the design register):
the spec's append-at-filing-time ledger with event-ID dedup keys and
a permanent archive page (and D-31 change history, which depends on
it). recent.json remains the hand-filed feed of record; this script
is its renderer, and the blocks it generates are never hand-edited
(--check fails on drift; wired into check_regression.py as part of
the Round 4 checks).

Modes: (default) generate; --check gate.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
FEED = SITE / "recent.json"

M_START = "<!-- BEGIN whatsnew -->"
M_END = "<!-- END whatsnew -->"

# page -> number of entries to render (0 = all)
BLOCKS = {"index.html": 6, "progress.html": 0}

TYPE_MAP = {
    "Study": "New research",
    "Studies": "New research",
    "Reference": "New research",
    "Reference base": "New research",
    "Survey": "New research",
    "Inspection": "New research",
    "Correction": "Correction",
    "Site": "Design change",
    "Site milestone": "Design change",
    "Cross-Walk": "Verification update",
}


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;"))


def load_feed():
    entries = json.loads(FEED.read_text(encoding="utf-8"))
    seen = set()
    for e in entries:
        kind = e.get("kind", "")
        if kind not in TYPE_MAP:
            raise SystemExit(f"build_recent: unmapped feed kind {kind!r} "
                             f"(entry {e.get('title', '?')[:60]}) — map "
                             f"it deliberately in TYPE_MAP")
        link = e.get("link")
        if not link:
            raise SystemExit(f"build_recent: entry {e.get('title', '?')[:60]} "
                             f"carries no provenance link (CG-D61)")
        if not (SITE / link).exists():
            raise SystemExit(f"build_recent: provenance target missing: "
                             f"{link} (entry {e.get('title', '?')[:60]})")
        key = (e.get("timestamp"), e.get("title"))
        if key in seen:
            raise SystemExit(f"build_recent: duplicate feed entry {key}")
        seen.add(key)
        # the date is displayed exactly as filed (the feed's own
        # local date), never re-derived across timezones
        datetime.strptime(e["timestamp"][:10], "%Y-%m-%d")
    entries.sort(key=lambda e: e["timestamp"], reverse=True)
    return entries


def render(entries, limit):
    shown = entries if limit == 0 else entries[:limit]
    out = []
    for e in shown:
        d = datetime.strptime(e["timestamp"][:10], "%Y-%m-%d")
        out.append('<article class="wn-entry">')
        out.append(f'<p class="vmeta">{d.strftime("%d %B %Y")} · '
                   f'<span class="wn-type">{TYPE_MAP[e["kind"]]}</span> · '
                   f'{esc(e["kind"])}</p>')
        out.append(f'<h3><a href="{esc(e["link"])}">{esc(e["title"])}</a></h3>')
        out.append(f'<p>{esc(e["summary"])}</p>')
        out.append('</article>')
    out.append('<p class="small">This list is generated from the project\'s '
               'dated filing feed (<a href="recent.json">recent.json</a>), '
               'which begins at the founding on 18 December 2026; no earlier '
               'history is reconstructed, and every entry links to the '
               'record it reports.</p>')
    return "\n".join(out)


def transform(text, rel, entries):
    if text.count(M_START) != 1 or text.count(M_END) != 1:
        raise SystemExit(f"build_recent: {rel}: expected exactly one "
                         f"whatsnew marker pair")
    if text.index(M_END) < text.index(M_START):
        raise SystemExit(f"build_recent: {rel}: whatsnew markers REVERSED")
    head, rest = text.split(M_START, 1)
    _, tail = rest.split(M_END, 1)
    body = render(entries, BLOCKS[rel])
    return head + M_START + "\n" + body + "\n" + M_END + tail


def main():
    check = "--check" in sys.argv[1:]
    entries = load_feed()
    drift = []
    for rel in BLOCKS:
        p = SITE / rel
        before = p.read_text(encoding="utf-8")
        after = transform(before, rel, entries)
        if after != before:
            drift.append(rel)
            if not check:
                p.write_text(after, encoding="utf-8")
    if check:
        if drift:
            print("DRIFT — What's new blocks differ from the feed "
                  "rendering: " + ", ".join(drift))
            return 1
        print(f"What's new blocks current ({len(entries)} feed entries, "
              "all typed and provenance-linked)")
        return 0
    print("generated: " + (", ".join(drift) if drift else
                           "no change (idempotent)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
