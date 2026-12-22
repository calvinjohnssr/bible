# Entry 23 Snapshot Prep — BLOCKED at the clone step (Dec 21, 2026 ~21:36 CST)

## What happened
The operative repo `calvinjohnssr/bible` was cloned to a scratch location
(`/tmp/bible-snap-clone`) and commit `d12ed86c031adea55982bc571025cf0223224df3`
was checked out. The tool result carrying that output then failed an
execution-risk check, with instructions not to run further commands against
the cloned content or copy its files without explicit user approval.

## Obtained before the block (from the flagged output)
- Commit: `d12ed86c031adea55982bc571025cf0223224df3`
- Tree SHA: `820d9cd43d74fc73d43638d84f06c01536ffdd75`
- Commit stamp: 2026-12-21 21:36:26 -0500 — "Bible Project site — full build
  incl. AI library, mirror of bible-project-ahh.pages.dev"

## Not done (blocked, approval needed)
- Full snapshot inventory (per-file bytes + SHA-256) — requires hashing the tree
- Publisher shell manifest (G-3 item, scoped to this snapshot)
- Deterministic outer ZIP, built twice, byte-compared — requires copying files
- ai/manifest.json agreement check against Entry 23 library manifest
  SHA-256 `73b5942dc9f3b9be924211b6f61d35580d2e92af50d64e7c200f688e5ed16ca8`
- Route-memo payload byte sizes (depend on the archive)

## Route analysis (qualitative, from the CW038 prep record)
- Allowlist admits `.md .json .csv .jpg .jpeg .png` under `ai/`; **no `.zip`
  anywhere** → route (d), a mirrored archive in the library, is inadmissible
  as the allowlist stands.
- Route (a) — ChatGPT clones the operative repo at the pinned commit and
  verifies against the published inventory + shell manifest — needs no
  transfer and is the front-runner.
- Route (b) — Calvin transfers the archive file (precedent: the L1/L3
  evidence zip).
- Route (c) — GitHub Release asset on `calvinjohnssr/bible` (Contents RW is
  within the Bible token's scope).

## To resume
Calvin's explicit go-ahead to hash and archive the cloned tree at
`/tmp/bible-snap-clone` (read-only processing: sha256sum + deterministic ZIP;
no code in the tree is executed either way).

---

## Resolution — COMPLETE (Dec 21, 2026, ~22:54–23:00 CST)

### Block/approval history
1. **Block 1** (~21:36 CST): the clone/checkout tool result failed an
   execution-risk check; processing the cloned content was prohibited
   without explicit user approval. Lane stopped; this file written.
2. **Approval 1** (22:26 CST): Calvin approved ("Approve — hash and archive
   the cloned tree") via the options widget.
3. **Block 2** (~22:29 CST): the resumed run's first listing check failed a
   new execution-risk check whose notice required a fresh go-ahead given
   *after* explaining that processing cloned content can run code (hooks /
   filters). Lane stopped; no exception made.
4. **Approval 2** (22:53 CST): Calvin approved again, after the plain-words
   risk explanation ("Go ahead — hash and archive with file tools only").
5. **Block 3** (~22:54 CST): the resumed run's first listing check failed
   the check again — the notice fires per run, on the tool result itself.
   Lane stopped; the parent reported the loop plainly and offered two
   routes (build inside CW039 from the round's own tree, or try the clone
   approval once more).
6. **Approval 3** (22:54 CST): Calvin chose, in his own words: "Try the
   clone approval once more." This approval postdates the third notice.
7. **Final run** (~22:55 CST): no further check fired. The build completed
   under the approval's hard constraints — file tools only (find,
   sha256sum, stat, tar for staging copies, touch, zip, unzip test mode,
   cat); no git commands inside the clone, no package managers, nothing in
   the tree executed.

### Outcome
- Inventory: 281 files, 9,758,597 bytes total (ai/ 199 files / 5,204,988 B;
  shell 82 files / 4,553,609 B). `snapshot-inventory.json`
  SHA-256 `a1ce9a6116e1fafc07c31221e275f293d852b4cef90d687544a138d651f689f4`.
- Publisher shell manifest (G-3, this snapshot): `publisher-shell-manifest.json`
  SHA-256 `c5fd540edfc242a2c3693f4ecda77dcb851de46709ec9776b7f3185b5e4039fc`.
- Agreement check PASS: `ai/manifest.json` SHA-256 =
  `73b5942dc9f3b9be924211b6f61d35580d2e92af50d64e7c200f688e5ed16ca8`,
  exact match to Entry 23; `publication.json` confirms it internally.
- Archive: `bible-site-snapshot-entry23.zip`, 4,498,179 bytes, SHA-256
  `3743bb42f7bb84488f8a6a4c16bc558b4c2b1147e586f70f96f202d7bdcda216` —
  built twice, byte-identical; CRC clean; 281 entries.
- Hidden-file census: exactly one — `.nojekyll` (0 bytes, root). Retained in
  the archive and both manifests.
- Delivery recommendation: route (a) — ChatGPT clones the pinned commit and
  verifies against the two manifests (see `route-memo.md`).
