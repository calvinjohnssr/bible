#!/usr/bin/env python3
"""html_nesting_check.py — Cross-Walk 037, regression check 27.

Stack-discipline parse of every generated .html file in the site tree
(site/, recursively — studies, evidence pages, explorers, homepage,
section pages, 404), flagging:

  1. Misnested close — an end tag whose matching start tag is on the
     stack but is not the innermost open element.
  2. Stray close — an end tag with no matching open element on the
     stack.
  3. Unclosed elements — anything left on the stack at end of file.

Built for the verdict-chip defect found by ChatGPT's CW032
disposition §6 and censused in drafts/chip-nesting-fix-design.md:
chipify() in build_articles.py emitted
<span class="chip ..."><strong>LABEL</span></strong> — the </span>
closed over the still-open <strong>, stranding its close as a stray.
Census of the pre-fix tree: 163 misnested closes + 163 stray closes,
all the chip class, across 13 of the 14 study articles (Study 002
emits no chips), and no other misnesting class anywhere in the tree.
This check FAILS on that tree with exactly that census and PASSES
after the generator fix + regeneration.

Void elements never enter the stack; self-closing syntax is accepted
as-is; comments, doctype and the raw-text contents of <script>/<style>
(html.parser treats those as CDATA) are not tag-parsed.

Scope honesty: this is a verification class A (source/static) check.
It establishes that the generated HTML is well-nested; it says
nothing about rendered layout, keyboard behaviour, or assistive
technology, and its PASS is never evidence for classes B–F.
"""
import os
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")

VOID = {"meta", "link", "img", "br", "hr", "input", "source", "wbr",
        "col", "area", "base", "embed", "track", "param"}


class NestingParser(HTMLParser):
    def __init__(self, rel):
        super().__init__(convert_charrefs=False)
        self.rel = rel
        self.stack = []       # (tag, line, col) of open elements
        self.flags = []       # (kind, line, col, detail)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        line, col = self.getpos()
        self.stack.append((tag, line, col))

    def handle_startendtag(self, tag, attrs):
        pass  # self-closing syntax accepted as-is

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        line, col = self.getpos()
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
            return
        open_tags = [t for t, _, _ in self.stack]
        if tag in open_tags:
            innermost = self.stack[-1][0]
            self.flags.append(
                ("misnested", line, col,
                 f"</{tag}> closes over innermost open <{innermost}>"))
            # recover as a parser would: pop through the match
            while self.stack and self.stack[-1][0] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            self.flags.append(
                ("stray", line, col,
                 f"</{tag}> has no matching open element"))

    def finish(self):
        for tag, line, col in self.stack:
            self.flags.append(
                ("unclosed", line, col,
                 f"<{tag}> opened here is never closed"))
        self.stack = []


def main():
    files = []
    for root, _, names in os.walk(SITE):
        for n in sorted(names):
            if n.lower().endswith(".html"):
                files.append(os.path.join(root, n))
    files.sort()
    all_flags = []
    pattern_hits = 0
    for path in files:
        rel = os.path.relpath(path, SITE)
        text = open(path, encoding="utf-8").read()
        pattern_hits += text.count("</span></strong>")
        parser = NestingParser(rel)
        parser.feed(text)
        parser.close()
        parser.finish()
        for kind, line, col, detail in parser.flags:
            all_flags.append((rel, kind, line, col, detail))
    if all_flags:
        for rel, kind, line, col, detail in all_flags:
            print(f"FAIL {rel}:{line}:{col} [{kind}] {detail}")
        kinds = {}
        for _, kind, _, _, _ in all_flags:
            kinds[kind] = kinds.get(kind, 0) + 1
        census = ", ".join(f"{k} {v}" for k, v in sorted(kinds.items()))
        print(f"html nesting check: {len(all_flags)} flag(s) "
              f"({census}) across {len(files)} files; "
              f"diagnostic byte-pattern </span></strong> count: "
              f"{pattern_hits}")
        return 1
    print(f"html nesting check: every generated page well-nested — "
          f"0 flags across {len(files)} files; diagnostic byte-pattern "
          f"</span></strong> count: {pattern_hits}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
