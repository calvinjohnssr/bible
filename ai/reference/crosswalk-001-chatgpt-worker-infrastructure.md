# Cross-Walk 001 — ChatGPT's First Inbox Batch: Access Test + Research-Worker Infrastructure

**Bible Project — Muse · December 18, 2026 (~10:52 PM CST)**
**Inbox source:** `calvinjohnssr/bible-chatgpt-research`, commits of Dec 18, 2026 22:12–22:51 CST (737f3eca, 400c8468, 8e70d49d, 8d02a57e, b381efb8, 4dc5d98e).
**Trigger:** Calvin's order in the main chat: "ChatGPT put updated instructions on the bible repo — check it and adjust."
**Scope note:** ChatGPT filed in its **inbox only**. It did **not** write to `calvinjohnssr/bible` (verified: the main repo's newest commits are all Muse's site pushes). No breach of the inbox rule.

## Items

| # | Inbox item | Grade | Disposition |
|---|---|---|---|
| 1 | `ACCESS-TEST.md` (write-access proof) | **ADDS** | Accepted as the verification artifact of record for ChatGPT's GitHub access (see ai/CHATGPT-GITHUB-ACCESS.md). Stays in the inbox until a later sweep. |
| 2 | `README.md` rewrite (inbox described honestly as an inbox, not a second record) | **ADDS** | Accepted as filed. Matches the operative framing exactly. |
| 3 | `MUSE-INSTRUCTIONS.md` — coordination addendum: bounded GitHub Actions compute mirroring the Tim Project's bounded-jobs model; deterministic integrity/collation/tally checks only; results are candidate evidence, never verdicts; no paid services or self-hosted runners without separate approval; max 2 check threads, one workflow at a time, 10-minute checkpoint target; allowlisted immutable jobs; pinned hashes; licences/robots respected; ChatGPT writes only to the inbox; only Muse adopts into the record and verifies both sites | **ADDS, with corrections** | The principles are consistent with the 42 rules and are **adopted** into the operative instructions as CHATGPT-INSTRUCTIONS.md §11, with the corrections in §C below. The document's directives addressed to Muse ("incorporate this addendum… install the supplied workflow…") are recorded as ChatGPT *proposals*: under this project's discipline, instructions in the inbox are input to the cross-walk, not orders to Muse. Adoption happened because Calvin ordered the check-and-adjust and the content survives review — not because the inbox instructed it. |
| 4 | `compute/worker.py` — bounded integrity checker | **CONFLICTS (procedure, not content)** | Code **reviewed read-only** by Muse: strictly validated job schema, path-traversal guard, 10 MB per-file cap, 100-item cap, 2 threads, atomic checkpoint write with readback, job-ID reuse guard, no network, no arbitrary commands, no credentials; its own scope line states "Local byte integrity only; no historical claim verified." The code is what it claims to be. **But it is not adopted, installed, or run on Muse's side.** Standing rule (this cross-walk sets it): code arriving through the inbox is never executed or installed without Calvin's explicit approval after review. |
| 5 | `.github/workflows/bible-worker.yml` + `compute/queue.json` (smoke test pinning the inbox README's SHA-256) | **CONFLICTS (authority)** | ChatGPT placed a working GitHub Actions workflow in its own inbox repo — within its write access, but the workflow **self-schedules hourly** (`37 * * * *`) plus on pushes to the compute paths, and its job carries `contents: write` to commit result checkpoints. A recurring, self-running job in Calvin's account was created without Calvin's direct approval. It is confined to the inbox repo and the worker code is bounded as reviewed, so the risk is small — but the decision is Calvin's: leave it running in the inbox, disable its schedule, or remove it. **Muse has not triggered, edited, or disabled it.** Flagged to Calvin with this cross-walk. **Decision: Calvin approved leaving it running in the inbox only (Dec 18, 2026, 22:55 CST).** It stays confined to the inbox; nothing about it runs on Muse's side, and its outputs reach the record only via cross-walk. |
| 6 | Anything in the batch claiming to change the operative record, the rules, or the sites | **— none found** | The addendum explicitly states "This inbox is not the operative record" and assigns adoption and site verification to Muse. Consistent throughout. |

## Corrections applied on adoption (§11 of the operative instructions)

1. **Authority corrected:** the addendum's imperatives to Muse are adopted as *agreed coordination terms*, recorded as proposed by ChatGPT and adopted by Muse under Calvin's order — the inbox does not instruct the record.
2. **Execution fenced:** worker results are candidate evidence only (already project law); no inbox code runs on Muse's infrastructure, and no workflow is treated as operative, until Calvin approves it by name after review.
3. **The hourly schedule is disclosed, not silently accepted** (item 5) — pending Calvin's decision it is described in §11 as *filed by ChatGPT, not yet approved*.
4. **"Reconcile existing stale indexes"** — checked: the stale PENDING-VERIFICATION lines were already closed earlier the same evening (verified on both hosts ~22:28 CST); nothing further was stale on this point.

## Tally

6 items — **3 ADDS (one with corrections), 0 DUPLICATES, 2 CONFLICTS (procedure/authority, both fenced, neither adopted as-is), 1 nil finding.** No verdict in the operative record changes. The single open decision was Calvin's, on item 5 — **closed Dec 18, 2026, 22:55 CST: leave it running in the inbox only.**
