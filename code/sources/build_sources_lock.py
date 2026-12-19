#!/usr/bin/env python3
"""build_sources_lock.py — validate corpus-cache/provenance.jsonl and build
SOURCES.json. Refuses any entry missing id, url, sha256, bytes, citation,
or licence (the lock-file discipline adopted from the ChatGPT cross-walk)."""
import json, os, sys
CACHE=os.path.expanduser("~/workspace/bible-project/corpus-cache/provenance.jsonl")
REQ=("id","url","sha256","bytes","citation","licence")
recs=[]
if os.path.exists(CACHE):
    for line in open(CACHE):
        r=json.loads(line)
        missing=[k for k in REQ if not r.get(k)]
        if missing: print("REFUSED", r.get("id"), "missing", missing); sys.exit(1)
        recs.append(r)
out=os.path.expanduser("~/workspace/bible-project/SOURCES.json")
json.dump({"count":len(recs),"sources":recs}, open(out,"w"), indent=2)
print(f"SOURCES.json: {len(recs)} pinned sources -> {out}")
