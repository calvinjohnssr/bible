#!/usr/bin/env python3
"""monitor.py — re-check pinned SOURCES.json URLs, diff SHA-256, file a change
note when an edition/page changes under a claim that cites it. Run only on a
schedule Calvin sets; a single run is harmless and read-only."""
print("monitor: skeleton — activates when SOURCES.json has pinned entries.")
