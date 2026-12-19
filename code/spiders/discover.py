#!/usr/bin/env python3
"""discover.py — for each corpus item, record which allowlisted hosts hold it,
which edition, and whether it is only paywalled/print. Never asserts an
absence from one search: a 'not found' needs two independent host checks
plus a catalogue check, and is recorded as 'not located yet', not 'absent'."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
print("discover: reads reference/source-corpus-inventory.md items against sources/allowlist.json;")
print("skeleton — per-study source lists are wired in as each study opens.")
