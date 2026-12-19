#!/usr/bin/env python3
"""build_ledger.py — build the claim ledger + data.json claims from per-study
claim tables (Markdown rows: | ID | Claim | Verdict | Sources |).
Verdicts: holds / partly / doesnt / cant-verify. Duplicate IDs fail the build
(the Tim Project v21.3 two-score-lines lesson)."""
print("build_ledger: skeleton — activates with the first study claim tables.")
