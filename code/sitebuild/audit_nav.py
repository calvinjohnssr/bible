#!/usr/bin/env python3
"""audit_nav.py — D-19 navigation acceptance, SCRIPTED LINK-GRAPH AUDIT.

WHAT THIS IS: a static measurement of hyperlink distance. Starting at
index.html, it follows the href graph of the built site tree (HTML pages are
the only nodes with outgoing edges; Markdown/JSON files are leaves, exactly
as a browser experiences this static site) and reports the shortest click
path to each of the five D-19 reader-task targets.

WHAT THIS IS NOT: rendered usability testing. It measures no rendering, no
comprehension, no task success by a human reader. D-19's measured reader
tasks (click counts by readers, completion, failures) require a rendered
browser and remain outstanding under D-07/D-26. This script's depths are
link-graph distances in the source tree — labelled as such wherever cited.

Target: every D-19 artefact reachable in <= 2 clicks from the homepage
(the D-03 two-click aspiration). Exit 1 if any target is deeper or
unreachable, so the audit can gate publication later (D-23).

Filed under MP-26 / Cross-Walk 014 (D-19).
"""
import os
import re
import sys
from collections import deque

SITE = os.path.expanduser("~/workspace/bible-project/site")
START = "index.html"

# The five D-19 reader tasks, each with the artefact(s) that answer it.
TARGETS = [
    ("T1  Comma research (was the Johannine Comma original?)",
     "ai/studies/008-erasmus-johannine-comma.md"),
    ("T2a Primary evidence — manuscript dossier (Vaticanus at 1 John 5)",
     "ai/reference/vaticanus-1john5-inspection.md"),
    ("T2b Primary evidence — manuscript dossier (Sinaiticus at 1 John 5)",
     "ai/reference/sinaiticus-1john5-inspection.md"),
    ("T2c Primary evidence — evidence-image locators + provenance",
     "ai/evidence-images/README.md"),
    ("T3  A specific correction with its original wording (register)",
     "ai/reference/corrections-register.md"),
    ("T4a Open investigations — challenge register (CH-001)",
     "ai/reference/adversarial-challenge-register.md"),
    ("T4b Open investigations — the work queue",
     "ai/QUEUE.md"),
    ("T5a Structured research data — data.json",
     "data.json"),
    ("T5b Structured research data — ai/manifest.json",
     "ai/manifest.json"),
]


def build_graph():
    edges = {}
    for root, _, names in os.walk(SITE):
        for n in names:
            if not n.endswith(".html"):
                continue
            page = os.path.relpath(os.path.join(root, n), SITE).replace(os.sep, "/")
            text = open(os.path.join(root, n), encoding="utf-8", errors="ignore").read()
            out = []
            for href in re.findall(r'href="([^"]+)"', text):
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                href = href.split("#")[0].split("?")[0]
                if not href:
                    continue
                if href.endswith("/"):
                    href += "index.html"
                target = os.path.normpath(os.path.join(os.path.dirname(page), href)).replace(os.sep, "/")
                if os.path.exists(os.path.join(SITE, target)):
                    out.append(target)
            edges[page] = out
    return edges


def bfs(edges, start):
    dist = {start: 0}
    prev = {}
    q = deque([start])
    while q:
        node = q.popleft()
        for nxt in edges.get(node, []):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                prev[nxt] = node
                q.append(nxt)
    return dist, prev


def path_to(prev, start, target):
    if target not in prev and target != start:
        return None
    path = [target]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return list(reversed(path))


def main():
    edges = build_graph()
    dist, prev = bfs(edges, START)
    print("D-19 SCRIPTED LINK-GRAPH AUDIT — hyperlink distance from index.html")
    print("(static source-tree measurement; NOT rendered usability testing)\n")
    worst = 0
    failures = []
    for label, target in TARGETS:
        d = dist.get(target)
        if d is None:
            print(f"{label}\n    -> {target}: UNREACHABLE by links from {START}")
            failures.append(label)
            continue
        worst = max(worst, d)
        p = path_to(prev, START, target)
        status = "OK" if d <= 2 else "OVER TARGET (>2)"
        if d > 2:
            failures.append(label)
        print(f"{label}\n    -> {target}: depth {d} [{status}]")
        print(f"       path: {' -> '.join(p)}")
    print(f"\nDeepest target: {worst} click(s). Failures: {failures if failures else 'none'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
