#!/usr/bin/env python3
"""check_links.py — verify every internal href in the built site resolves to a
real file before any deploy is reported live."""
import os, re, sys
SITE=os.path.expanduser("~/workspace/bible-project/site")
bad=[]
for root,_,names in os.walk(SITE):
    for n in names:
        if not n.endswith(".html"): continue
        p=os.path.join(root,n)
        for href in re.findall(r'href="([^"#]+)"', open(p, encoding="utf-8", errors="ignore").read()):
            if href.startswith(("http://","https://","mailto:")): continue
            if not os.path.exists(os.path.normpath(os.path.join(root,href))):
                bad.append((os.path.relpath(p,SITE),href))
print("BROKEN:", bad if bad else "none")
sys.exit(1 if bad else 0)
