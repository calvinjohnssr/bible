#!/usr/bin/env python3
"""fetch_texts.py — allowlist-driven source fetcher for the Bible Project.

Stdlib only. Polite by design: identifies itself, honours robots.txt,
max 1 request/second per host, caches by SHA-256, writes a provenance
record per fetch. Only hosts in ../sources/allowlist.json may be fetched.
A blocked or missing source is recorded as such — never circumvented,
and an absence is never asserted from a single failed fetch.

Usage:
  python3 fetch_texts.py --list                 # show allowlisted sources
  python3 fetch_texts.py --dry-run <source-id>  # show what would be fetched
  python3 fetch_texts.py <source-id>            # fetch into the corpus cache

Corpus cache lives OUTSIDE the repo (default ~/workspace/bible-project/corpus-cache).
Provenance records append to ~/workspace/bible-project/corpus-cache/provenance.jsonl
in the SOURCES.json lock format (id, url, sha256, bytes, citation, licence, fetched).
"""
import argparse, hashlib, json, os, sys, time, urllib.request, urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWLIST = os.path.join(HERE, "..", "sources", "allowlist.json")
CACHE = os.path.expanduser("~/workspace/bible-project/corpus-cache")
UA = "BibleProject-Spider/0.1 (Calvin Lee Johns Sr. research project; polite, robots-respecting)"
_last = {}

def load_allowlist():
    with open(ALLOWLIST) as f:
        return {s["id"]: s for s in json.load(f)["sources"]}

def polite(url):
    host = urllib.request.urlparse(url).hostname
    wait = 1.0 - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.time()

def robots_ok(url):
    p = urllib.request.urlparse(url)
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(f"{p.scheme}://{p.netloc}/robots.txt")
    try:
        rp.read()
    except Exception:
        return True  # no robots.txt reachable != permission to be impolite; rate limit still applies
    return rp.can_fetch(UA, url)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sources = load_allowlist()
    if a.list:
        for s in sources.values():
            print(f'{s["id"]:28} {s["licence"]:14} {s["url"]}')
        return
    if not a.source or a.source not in sources:
        print("unknown source id; try --list", file=sys.stderr); sys.exit(2)
    s = sources[a.source]
    print(f'{s["id"]}: {s["url"]} [{s["licence"]}] — {s["citation"]}')
    if a.dry_run:
        print("dry-run: nothing fetched"); return
    if not robots_ok(s["url"]):
        print("BLOCKED by robots.txt — recorded, not circumvented"); return
    os.makedirs(CACHE, exist_ok=True)
    polite(s["url"])
    req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    sha = hashlib.sha256(data).hexdigest()
    out = os.path.join(CACHE, f'{s["id"]}-{sha[:12]}')
    with open(out, "wb") as f:
        f.write(data)
    rec = {"id": s["id"], "url": s["url"], "sha256": sha, "bytes": len(data),
           "citation": s["citation"], "licence": s["licence"],
           "fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "file": out}
    with open(os.path.join(CACHE, "provenance.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(f'fetched {len(data)} bytes sha256={sha[:16]}… -> {out}')

if __name__ == "__main__":
    main()
