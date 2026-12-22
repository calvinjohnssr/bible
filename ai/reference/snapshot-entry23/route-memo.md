# Snapshot delivery routes — Entry 23 generation (message 903 §13)

Prepared Dec 21, 2026 (CST). The snapshot ChatGPT's CG-GR-01B runner needs —
one immutable published tree, preferably the verified Entry 23 generation —
is built and identified. This memo prices the four delivery routes with real
byte sizes and recommends one.

## The snapshot

- Source: `calvinjohnssr/bible` @ commit `d12ed86c031adea55982bc571025cf0223224df3`,
  tree `820d9cd43d74fc73d43638d84f06c01536ffdd75`
- Verification: Publication Verification Log Entry 23 — both hosts PASS, 198/198
- Content: **281 files, 9,758,597 bytes** uncompressed (the `.git/` directory
  is excluded — version-control metadata, not site content)
  - `ai/` library: 199 files, 5,204,988 bytes (the 198 manifest-listed files
    plus `ai/manifest.json` itself)
  - Shell (everything else): 82 files, 4,553,609 bytes
- Agreement check: the snapshot's `ai/manifest.json` hashes to
  `73b5942dc9f3b9be924211b6f61d35580d2e92af50d64e7c200f688e5ed16ca8` — exact
  match to Entry 23; `publication.json` confirms the same digest internally
  (198 files, built 2026-12-22T02:26:28Z)

## Identities

| Artefact | Bytes | SHA-256 |
|---|---:|---|
| `snapshot-inventory.json` (281 files: path, bytes, SHA-256) | 42,262 | `a1ce9a6116e1fafc07c31221e275f293d852b4cef90d687544a138d651f689f4` |
| `publisher-shell-manifest.json` (82 shell files) | 11,679 | `c5fd540edfc242a2c3693f4ecda77dcb851de46709ec9776b7f3185b5e4039fc` |
| `bible-site-snapshot-entry23.zip` (deterministic archive) | 4,498,179 | `3743bb42f7bb84488f8a6a4c16bc558b4c2b1147e586f70f96f202d7bdcda216` |

Archive method: entries sorted by path, fed to `zip -X -D -9` (no extra
fields, no directory entries), every file's timestamp fixed at
1980-01-01 00:00:00 UTC before archiving. Built twice from two independent
stagings — **byte-identical**; `unzip -t` reports no CRC errors; the archive
holds exactly 281 entries totalling 9,758,597 bytes uncompressed. The
inventory and shell manifest travel *alongside* the archive, not inside it,
so each artefact keeps its own identity.

## Hidden-file census (the wrinkle)

Exactly **one** hidden file exists in the whole tree: **`.nojekyll`**,
0 bytes, at the tree root (SHA-256 of the empty file:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).
No hidden directories, no other dotfiles, no symlinks. It is in the archive
(first entry) and in both manifests — it is **not** dropped anywhere.
`.nojekyll` is load-bearing for GitHub Pages: it tells Pages to serve the
tree as-is, without Jekyll processing.

Message 903 notes ChatGPT's intake currently **rejects hidden entries**.
Per route:

- **(a) Clone at the pinned commit:** git delivers `.nojekyll` automatically;
  the intake must be taught to *accept and verify* it (it is in the published
  inventory with its hash), not to strip it. Stripping it would make the
  tested tree differ from the published tree by exactly one file — the
  inventory check would then fail honestly at 280/281, which is the correct
  signal, not a problem to hide.
- **(b) Calvin file transfer:** the archive contains `.nojekyll`; the same
  intake fix is needed on extraction.
- **(c) Release asset:** identical archive, identical intake fix.
- **(d) Library mirror:** inadmissible regardless (below).

So the hidden-file item is an intake-policy fix on ChatGPT's side under every
route — one named file, 0 bytes, hash on record. It must be reconciled
explicitly (G-3's hidden-file note in 903 §11), never silently discarded.

## Routes

### (a) ChatGPT clones the operative repo at the pinned commit — RECOMMENDED
- Payload: the repo itself at `d12ed86c…` (ChatGPT already has read access;
  its L1 lane clones this repo routinely). Transfer cost on this side: **zero
  bytes** — nothing to upload.
- Authentication: ChatGPT verifies its checkout against
  `snapshot-inventory.json` (SHA-256 `a1ce9a61…`) and
  `publisher-shell-manifest.json` (SHA-256 `c5fd540e…`), which CW039
  publishes into the library through the normal gate. The tree SHA
  (`820d9cd4…`) gives a second, git-level identity.
- The workflow's `snapshot_run_id` / `snapshot_artifact_id` / `expected_pin`
  inputs map to: run = the clone of the pinned commit, artifact = the
  checkout, pin = `73b5942d…` (the ai-library manifest digest).
- Cost: $0. No new surface, no mutable checkout — the commit is immutable.

### (b) Calvin transfers the archive file
- Payload: `bible-site-snapshot-entry23.zip`, **4,498,179 bytes** — small
  enough for any file handoff (precedent: the L1/L3 evidence zip).
- Works, but spends Calvin's time on a transfer route (a) makes unnecessary,
  and the archive then has to be placed inside the research repo by hand.

### (c) GitHub Release asset on `calvinjohnssr/bible`
- Payload: the same 4,498,179-byte archive as a release asset (within the
  Bible token's Contents RW scope).
- Works and is byte-preserving, but creates a public release surface the
  project has not used before, for a snapshot route (a) already provides.
  Keep as fallback if the runner ever needs a non-git artefact.

### (d) Mirror the archive into the published library — INADMISSIBLE
- The library allowlist admits `.md .json .csv .jpg .jpeg .png` only; no
  `.zip` anywhere (check 7, fail-closed). CW038 already recorded the decision
  not to extend the allowlist for the pack archive; the same reasoning holds
  here. The two JSON manifests (42,262 and 11,679 bytes) *are* admissible
  and are the pieces route (a) actually needs published.

## Recommendation

**Route (a).** The pinned commit is already immutable, already inside
GitHub, and already readable from ChatGPT's chair; the only new artefacts
are the two manifests, which publish through CW039's normal gate and give
the checkout a publisher-issued, per-file authentication — including the
shell, closing G-3 for this snapshot. The one action item lands where it
belongs: ChatGPT's intake accepts `.nojekyll` as a named, hashed member of
the snapshot instead of rejecting hidden entries wholesale.
