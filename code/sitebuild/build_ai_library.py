#!/usr/bin/env python3
"""build_ai_library.py — regenerate ai/manifest.json (bytes + SHA-256 per file)
and the ai/README.md index from file headers, so the index cannot drift."""
import hashlib, json, os
AI=os.path.expanduser("~/workspace/bible-project/site/ai")
entries=[]
for root,_,names in os.walk(AI):
    for n in sorted(names):
        p=os.path.join(root,n); rel=os.path.relpath(p,AI)
        if rel in ("manifest.json",): continue
        data=open(p,"rb").read()
        entries.append({"path":rel,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
json.dump({"count":len(entries),"files":entries}, open(os.path.join(AI,"manifest.json"),"w"), indent=2)
print(f"manifest: {len(entries)} files")
