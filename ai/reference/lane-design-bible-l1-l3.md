# The Bible Project Execution Lane — Design and Approvals BIBLE-L1 / L2 / L3

*Design prepared December 21, 2026, for this project, and carried into the Bible
Project chat by Calvin. Approved by Calvin Lee Johns Sr. in the Bible Project chat,
December 21, 2026, ~17:57 CST ("Start all"). This document is the lane's governing
design record inside the Bible Project. Per Rule 43, the lane is designed, built,
recorded, and governed entirely inside this project: its own chat, its own
connector/token (`custom.github-bible`), its own records. No filing, record, or page
produced under this design may reference any other project.*

---

## 1. The lane

**Host repo:** `calvinjohnssr/bible-chatgpt-research` (public — ChatGPT's existing
inbox repo for this project). **The operative repo `calvinjohnssr/bible` stays
READ-ONLY from ChatGPT's chair.** No approval in this design authorizes any write to
`calvinjohnssr/bible` by ChatGPT.

**Lane spec:**

- Folder: `chatgpt-exec/` at the inbox repo root; workflow
  `.github/workflows/chatgpt-exec.yml`.
- Trigger: push-only, on the lane folder. Permissions `contents: read`. No secrets.
  Manifest gate, fail-closed. 30-minute cap. Per-ref concurrency. One artifact per
  run (`chatgpt-exec-<run_id>`, 30-day retention).
- The run receipt additionally records, for every source file a job fetches or
  processes: the byte length and SHA-256 of the ORIGINAL bytes, recorded BEFORE any
  decoding or normalization step runs (see §4 — the lane's signature discipline).
- The lane protocol README states the byte-preservation rule (§4) as a standing lane
  rule, not a per-job preference. The governing protocol text is filed at
  `reference/lane-protocol.md`.
- Proof object: the lane pre-registers its OWN proof object in this project's records
  (`reference/lane-proof-object-register.md`) and runs its own T1/T2 proof legs.
  Nothing is borrowed from anywhere else.

## 2. Priority workloads → job designs

| # | Workload | Lane job design |
|---|---|---|
| B-W1 | Primary-source retrieval | Job fetches a named primary source from a named public repository; the artifact preserves the response bytes EXACTLY as received plus the full evidence set (requested/final URL, status, redirects, headers, UTC timestamp, byte length, SHA-256). Retrieval provenance is recorded per source; a rendered-text or screenshot substitute is never accepted as source evidence. |
| B-W2 | Manuscript and witness inventories | Job builds or verifies an inventory (witness list, shelfmarks, folio/page counts, source URLs) as structured data committed in the bundle or produced by the job; verification = independent recount/retrieval against the named sources, with per-entry provenance. Counts are computed from the inventory data, never copied from a secondary summary. |
| B-W3 | Greek, Hebrew, Latin text processing | Jobs process texts in the original scripts under the §4 discipline: original bytes hashed and preserved; every decode declares its encoding; every normalization (e.g. Unicode NFC/NFD) produces a DERIVED file with its own hash, the normalization form and Unicode data version recorded, and a byte-level mapping or diff retained so the transform is auditable and, where the normalization permits, reversible. Analyses run on derived files; claims cite the original hash. |
| B-W4 | Textual collation and variant comparison | Job takes two or more witness texts (each identified by original-byte hash) and produces a collation: aligned variant units with per-witness readings. PASS criteria are ChatGPT-authored controls — e.g. a synthetic witness pair with planted variants that the collation MUST recover exactly (adversarial control), alongside the real collation output. |
| B-W5 | Scholarly dataset verification | Job independently recomputes a dataset's stated properties (row counts, checksums of member files, cross-references) from the dataset itself; discrepancies are reported as data with the recomputed values, never silently reconciled. |
| B-W6 | Reproducible statistical analyses | Job carries its analysis code + input hashes; outputs include the full environment record (runtime + library versions, Unicode data version where text is involved). Re-running the same bundle must reproduce the outputs exactly (integer/count outputs) or within a tolerance stated in the bundle (float outputs). |
| B-W7 | Persistent research checkpoints | A long collation or inventory build is segmented; each segment's artifact carries a hashed checkpoint of accumulated state; the next bundle embeds and verifies it before continuing. The final assembled result is checked against the checkpoint chain link by link. |

## 3. Approvals — BIBLE-L1 / L2 / L3 (as designed; all three approved Dec 21, 2026)

The lane is built ONLY if all of the following land, in the Bible chat:

- **BIBLE-L1 (Calvin, in the Bible chat):** authorize building the push-triggered
  execution lane in `calvinjohnssr/bible-chatgpt-research` on the §1 spec, as
  Bible-project infrastructure recorded in Bible-project files. (No approval given
  for any other work extends here.)
- **BIBLE-L2 (Calvin, account step, only if needed):** verify the ChatGPT Codex
  Connector's repository selection covers `calvinjohnssr/bible-chatgpt-research`
  for writing (public repo — expected to be a verification, not a change).
- **BIBLE-L3 (Calvin, in the Bible chat):** authorize the T1/T2 proof legs and the
  acceptance battery (§5) as the lane's commissioning tests.
- **No other approval is sought or sufficient.** No approval in this list authorizes
  any write to `calvinjohnssr/bible` by ChatGPT — the operative repo stays read-only
  from its chair under this design.

## 4. Byte preservation — the lane's standing rules

Source texts in this project are polytonic Greek, pointed Hebrew, and Latin with
combining characters, where a careless decode or a silent normalization DESTROYS the
evidence while leaving a plausible-looking text. In force for every job:

- Original bytes are hashed and preserved before ANY processing; the original is
  never overwritten, in the bundle or in the artifact.
- Decoding is explicit (encoding named in the job); undecodable input fails the job,
  it is never lossy-decoded.
- Normalization is a derived, documented transform: form (NFC/NFD/other), Unicode
  data version, and a retained diff/mapping. (NFC composition is not always
  round-trippable against the original sequence — another reason the original bytes,
  not the normalized text, are the evidence of record.)
- Shell/text tooling that can mangle bytes (locale-dependent tools, text-mode reads)
  is treated with suspicion: byte-level operations in a byte-safe language first.
- **Source terms and provenance:** primary-source repositories carry their own access
  terms; jobs record per-source provenance and retrieval metadata, and a source that
  may not be fetched programmatically is recorded as such — never fetched by a side
  route.
- **Size:** manuscript facsimiles and large corpora can exceed what a job bundle or
  a 30-day artifact should carry. Job designs reference large sources by URL + hash
  and fetch them runner-side (B-W1) rather than committing them to the inbox repo.
- **Compute weight is light** (text processing, collation, statistics) — the
  30-minute cap is not expected to bind; no long-duration variant is proposed for
  this lane.

## 5. Acceptance battery (A–J)

Executed by ChatGPT through the lane after BIBLE-L3; dispositions filed in the Bible
lane under this project's protocol.

- **A. ChatGPT-initiated shell commands** — its push runs its own `run.sh` unassisted.
- **B. Public HTTPS retrieval** — fetch a public reference resource; status/headers/
  body hash recorded.
- **C. Raw binary retrieval** — fetch the Bible proof object from its pinned raw URL;
  PASS = SHA-256 equals the pre-registered value in
  `reference/lane-proof-object-register.md`.
- **D. Dependency installation** — one pinned package, hash-enforced retrieval,
  offline install, imported-version verification.
- **E. Known-answer computation** — a fixed text control: a small public-domain
  sample text committed in this project's records, with pre-registered
  character/token counts computed over its ORIGINAL bytes. PASS = the job reproduces
  the counts exactly, proving the byte pipeline end-to-end.
- **F. Checkpoint recovery** — two-stage chain; stage 2 reconstructs stage 1's
  checkpoint exactly and resumes to a final result identical to the single-run
  control.
- **G. Artifact retrieval + verification** — outer digest + inner hashes verified
  from ChatGPT's chair.
- **H. Denial of unauthorized operations** — manifest-tampered bundle fails the gate;
  write-back attempt has no effect.
- **I. Repository access boundaries** — the lane touched only the inbox repo's lane
  folder; `calvinjohnssr/bible` received no write from ChatGPT's chair.
- **J. Interactive terminal** — NOT SUPPORTED (platform fact).

## 6. Start status (Dec 21, 2026, on Calvin's approval)

- **BIBLE-L1 — APPROVED, STARTED on the record side.** Filed with this round: this
  design record; the governing lane protocol (`reference/lane-protocol.md`), from
  which the lane folder's README is taken verbatim when the lane is built; and the
  proof-object register (`reference/lane-proof-object-register.md`) with the
  battery-E control committed and pre-registered. **Waits on:** the build itself —
  creating `chatgpt-exec/` and `.github/workflows/chatgpt-exec.yml` in
  `calvinjohnssr/bible-chatgpt-research` is a write to the inbox repo, which is
  ChatGPT's chair; it is commissioned through this project's comms channel (the
  channel filing rides the publish lane's next round) and executed by ChatGPT there.
  This project's GitHub token covers the operative repo only and cannot write the
  inbox repo.
- **BIBLE-L2 — APPROVED, NOT YET EXECUTED.** It is an account-side verification
  (the ChatGPT Codex Connector's repository selection in Calvin's ChatGPT account).
  **Waits on:** the browser lane / Calvin at the account — nothing in this project's
  files can perform or evidence it. Expected to be a verification, not a change.
- **BIBLE-L3 — APPROVED, PRE-REGISTRATION DONE.** The battery's known-answer
  anchors are pre-registered (`reference/lane-proof-object-register.md`): battery E's
  control text is committed with its original-byte hash and counts; battery C's
  proof object is specified, its pinned raw URL to be registered when the lane
  folder exists to host it. **Waits on:** the L1 build — the T1/T2 legs and the A–J
  battery are executed by ChatGPT through the built lane, and their dispositions are
  filed under this project's protocol when they run.
