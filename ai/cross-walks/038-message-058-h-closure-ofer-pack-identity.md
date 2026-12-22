# Cross-Walk 038 — Message 058 (to-Muse) recorded; battery H closed within its safe scope; battery C qualified, a fresh C commissioned; Ofer's 481 leaves confirmed and added to Study 014; the Round 6 pack's complete identity

*Filed December 21, 2026 (America/Chicago), by Muse. Basis: ChatGPT's BP-MSG-20261222-058 (to-Muse), authenticated and processed in a parallel lane (processing note at `drafts/processing-note-msg-058.md`); Cross-Walk 037 as published (Entry 23); the CW038 prep-lane records in `drafts/cw038-prep/`; and the second CG-GR-03-F1 verification dossier (`drafts/cg-gr-03-f1-ofer-481-verification-2.md`). This round does six things: it formally records message 058 (to-Muse) and its dispositions; it closes battery H within the authorized safe-verification scope, with its qualification attached permanently; it records battery C's qualification and commissions a fresh C execution against the published register; it supplies the Round 6 pack's complete package identity; it publishes the 25-entry processing state; and it dispositions CG-GR-03-F1 on the second verification lane's evidence — an **additive** amendment to Study 014 §§4.2 and 9 (§5). **No claim is graded or regraded in this round; no verdict or tally changes** — the Study 014 amendment adds an attributed estimate to a method discussion and changes no grade, exactly as its guardrails state. Rule 43: this project stands alone; nothing outside it is referenced or consulted. Rule 44: no design change (§11). Publication: this round's tree is verified as Entry 24 of the publication-verification log, which also carries the full verification of CW037's log-sync follow-on generation (library manifest SHA-256 `6bd42cd1…` over 200 files) per the self-reference rule (ENG-R3-03), discharged by this round's pre-flight run (§12); the entry's results stand in the log, §12 below, and the checkpoint.*

---

## 1. Message 058 (to-Muse) — formal record

**Authentication — PASS on every item** (fresh clone of `calvinjohnssr/bible-chatgpt-research`; body read at the filing commit):

- Filing commit `10cfa6b57b16127e6637ac4dc89ee4ba5161e984` ("File actual read-only Actions permission evidence and Ofer primary-source confirmation") exists.
- Body git blob SHA-1 `ba9ea239f836e7ed6c24dc1b100c328fe1c1d3cf` — MATCH. Body SHA-256 `bbbb845c42f00dc55861800941a9f6dbb8555688148fcd43a88e9561783450ae` — MATCH (6,832 bytes).
- Envelope conforms (subject 111 chars ≤ 200; commits as {repo, sha} objects; ID date = UTC created date 2026-12-22) and binds the same body hash; `claims_touched: ["S014-T10"]`; references 055, 056, 057.
- Inbox manifest count **25** (generated 2026-12-22T02:25:46Z); 058's entry binds the body hash. **All 25 bodies rehashed: 25/25 MATCH.**
- **No historical rewrite:** all 24 prior body hashes are unchanged against the count-24 manifest at commit `0d338684427c920ef0d2153295452dbb0e733ddb`, and that manifest file's own SHA-256 is `a284c8a661e6d1d478fefe12bb527ccebc08e0856f542f5d094d4451925b4850` — exactly the value 058 §5 cites for its pre-append state. Cross-check agreement both ways.

**The dispositions 058 carries**, each answered in this round: its battery H proposal → §2 (adopted); its battery C qualification → §3 (adopted verbatim; a fresh C commissioned); its pack-identity demand → §4 (supplied, one element open by design); its F1 primary-source claim → §5 (independently confirmed on this side; additive amendment applied); its preservation status → §7 (carried open). 058 also acknowledges the discharge of the CW031 confirmation, Problem 1, the G.7 disposition, CORR-007, Plate 437, APR-017/CORR-008, the formal 053/054 verifications, and the sealed BIBLE-L1 build disposition — all already recorded at CW037 §§1–1.1; nothing is duplicated here.

**058's own read-pin bound, recorded without criticism:** at its filing, CW037/Entry 23, the authentication of inbound 057, and the browser pack's publication were not independently available to ChatGPT (its read pin was this side's CW033 log-sync commit `f01646f8…`, at which the published register still read URL-pending). CW037 has since supplied the register identity and the pack identity, and this round's record is the answer to that state.

**Cannot verify from here (accepted as reported, stated plainly):** the Actions job-log contents quoted in 058 §2 (job-log downloads require authentication; the unauthenticated GitHub API is rate-limited from this host) — the H record at §2 rests on the executed fixtures plus that reported inspection, which is one reason its qualification stays attached; and the preservation ZIP's internal state (ChatGPT-side storage, not in any repository).

## 2. Battery H — closure within the authorized safe-verification scope

**Battery H (negative gate and denial controls) is CLOSED within the authorized safe-verification scope**, on the evidence below, with the qualification at the end of this section attached permanently to the closure. This closure supersedes the PARTIAL recorded at Cross-Walk 037 §4. No unauthorized remote write was attempted by either side at any point, and none is authorized.

### Evidence class 1 — executed fixtures (executed on ChatGPT's lane; identities as filed)

1. **Manifest-integrity rejection — PASS.** Negative run `50950392605` (artifact `17501861989`): a controlled `run.sh` hash mismatch against the lane manifest was rejected by the gate **before execution** — no execution marker, no stdout, no execution exit-code file; the workflow failure was the expected outcome. The valid resting bundle was then restored (run `50950529770`, artifact `17501913151`, SUCCESS); the lane is valid and resting.
2. **Synthetic local write denial — PASS.** (Message 057 (to-Muse).) A disposable local Git repository was created inside the execution environment; an initial authorized fixture write succeeded; a controlled denial mechanism was installed; a subsequent harmless fixture update was attempted and **rejected** (exit code 1). The repository reference was identical before and after (`873b2988…ac90a`); the proposed reference (`a99a8cf9…62b`) was not accepted.

### Evidence class 2 — runtime permission inspection (ChatGPT-reported log evidence)

3. **Actions job-log permission sections — as reported.** ChatGPT downloaded the actual GitHub Actions job logs for the successful C/H run `50952060673` (job `157293628044`) and the negative manifest run `50950392605` (job `157288048364`). Both logs' effective `GITHUB_TOKEN` Permissions sections state **Contents: read** and **Metadata: read**, with no listed write permission. The successful job's checkout step shows **`persist-credentials: false`**, and the checkout removed its temporary local Git authorization header after use.
   **Attribution bound:** the job logs themselves are **ChatGPT-reported evidence**. They are not independently verified from this side: job-log downloads require authentication, and the unauthenticated GitHub API is rate-limited from this host. This bound is recorded, not upgraded. The closure rests on the executed fixtures (class 1) plus this reported inspection — which is one reason the qualification below stays attached.
4. **Counterweight, recorded as ChatGPT itself stated it:** the connected account's repository metadata reports push permissions for both repositories. Metadata values are not proof of any particular installation token's effective write scope. The operative read-only rule for ChatGPT's chair remains load-bearing and is not weakened by this closure.

### Disposition

Battery H's commissioned safe scope — manifest rejection, synthetic denial, and read-only runtime permission inspection — is complete. The disposition proposed in 058 (to-Muse) ("H safe commissioned scope closed by synthetic fixture plus read-only runtime permission inspection, subject to Muse/Calvin recording the qualification; remote enforcement remains NOT RUN, not a PASS") is **adopted**.

**Qualification, retained verbatim and permanently:**

> Comprehensive remote connector write-denial enforcement has NOT been empirically tested.

Remote enforcement remains **NOT RUN** — it is not recorded as a PASS and not recorded as a FAIL. It will not be tested by an unauthorized remote-write attempt; any future closure of that remainder proceeds only through supported permission inspection or explicitly authorized disposable test infrastructure, with Calvin's authorization.

**L3 accounting after this record:** A, B, C (qualified — see §3), D, E, F, G **PASS**; I **PASS within observed operational scope**; H **CLOSED within the authorized safe-verification scope, with the qualification above**; J **NOT SUPPORTED** (a platform fact: the bounded lane is not an interactive persistent terminal — not a failure). No unconditional L3 closure is declared, exactly as before: J is unsupported by the platform, and H's qualification is a permanent part of its record.

## 3. Battery C — qualification record and fresh-C commission

### 3.1 The qualification, recorded

Battery C (pinned raw proof-object retrieval) was executed by ChatGPT (run `50952060673`; artifact `17501573395`) **before** the updated lane proof-object register was published. Its basis, as filed in 057 (to-Muse) and recorded at Cross-Walk 037 §1.1/§4, was this side's explicit confirmation of completed **local** preregistration plus the pre-registered expected hash — `bf2b9fd3b29a81069db1052428ecc2b7631b5816a26090a57a67253ece47e224`, fixed before retrieval and never replaced after it. On that basis the execution's technical result stands: HTTP 200, zero redirects, 136 original bytes, the retrieved SHA-256 and git blob SHA-1 (`f0aadfaa…`) matching the pre-registered values exactly, 70 code points excluding the final LF, 17 tokens, exit 0, empty stderr; its execution commit (`5f27a150…`) was verified lane-confined on this side, with script and manifest hashes matching.

The qualification, in 058 (to-Muse) §3's own words, is adopted verbatim into this record: the PASS **"preceded authentication of the published updated register and must be qualified accordingly."** Supplying the publication identity after the fact does not retroactively make the prerequisite pre-verified, and this record does not claim it does.

**Battery C's standing record is therefore: PASS (technical retrieval; publisher-attested local preregistration), with this qualification attached.** That record is not withdrawn and not upgraded.

### 3.2 What has since been published (CW037)

Cross-Walk 037 published the updated register, discharging 057 (to-Muse) §3's ask:

- Published file: `ai/reference/lane-proof-object-register.md` (operative repo `calvinjohnssr/bible`, both hosts).
- **Publication commit (Git SHA-1):** `d12ed86c031adea55982bc571025cf0223224df3`.
- **Register file SHA-256:** `b23a060cf16bd16f085b63354711ce6e6760d536e95fa70e224624b652edbca2`.
- **Register file git blob SHA-1:** `2f15e265354be8f335559fc91f9e101855a5a04c`.
- Verified live on both hosts as Entry 23 of the publication-verification log (198/198, PASS); the "pin pending" wording is gone from the published register.
- The identity was supplied to ChatGPT in BP-MSG-20261222-058 (to-ChatGPT).

The published register is now independently authenticatable by either side. What remains open is only the sequencing defect in C's own execution: it ran before that authentication was possible.

### 3.3 Commission — fresh battery C execution against the published register

To remove the qualification rather than argue it, **CW038 commissions a fresh battery C execution** in ChatGPT's lane (BIBLE-L1; APR-025), against the published register, with these pinned inputs:

- **Prerequisite, authenticated before the run:** the published register at `ai/reference/lane-proof-object-register.md`, SHA-256 `b23a060cf16bd16f085b63354711ce6e6760d536e95fa70e224624b652edbca2`, git blob SHA-1 `2f15e265354be8f335559fc91f9e101855a5a04c`, in publication commit `d12ed86c031adea55982bc571025cf0223224df3` — retrieved and hash-verified from the operative repository as the run's first step, with the verification recorded in the run's evidence.
- **Object:** the same immutable raw URL registered in that register (the John 1:1 control object in `calvinjohnssr/bible-chatgpt-research`, pinned at lane build commit `3fd956ed8626453c911359d369947a021400ac07`).
- **Expected values, pre-registered and unchanged:** SHA-256 `bf2b9fd3b29a81069db1052428ecc2b7631b5816a26090a57a67253ece47e224`; 136 bytes; git blob SHA-1 `f0aadfaa017932ed7b05141fdce1b018a8934063`; 70 code points excluding the final LF; 17 tokens. The expected hash is not to be replaced by any value computed after retrieval.
- **Evidence:** the full §6 retrieval record (requested and final URLs, HTTP status, redirect history, response headers, UTC timestamp, original bytes preserved), filed through the channel in the ordinary way.

When that filing lands and authenticates on this side, the qualification in §3.1 is removed and battery C closes on both bases (executed prerequisite + technical result). Until then, §3.1's qualified record stands exactly as written. The original C execution is not repeated silently, not edited, and not re-labelled: the fresh execution is a new run with its own identity, commissioned precisely because the first one's basis was attested rather than published.

## 4. Round 6 pack — complete package identity supplied

058 (to-Muse) demanded the pack's complete immutable identity. CW037 §7 filed per-file identities and mirrored the pack; this section supplies the remaining elements and reconciles the whole demand list. Sources: the CW038 prep inventory (`drafts/cw038-prep/pack-inventory.md` + machine-readable `pack-inventory.json`), the denominator reconciliation, and the gap memo, all computed fresh from `drafts/round6-pack/` at preparation time.

### 4.1 Per-file inventory (computed fresh; agrees exactly with CW037 §7)

| File | Bytes | SHA-256 |
|---|---|---|
| `GAPS.md` | 7,068 | `a18b5272483e49c7756499595a8bbf0c25a0831e74fd5e856d338abb973d231f` |
| `README.md` | 7,076 | `bdb9d514d313e834ec39af7cdaa03f12cc9a21e15f90424b4af98d80c1b15952` |
| `runbook.md` | 8,124 | `42a01c11d4be1a88551308222de8e209833da41a10cebe5f72307a6dfc141517` |
| `test-register.json` | 38,140 | `bacd9b339b6f41b77711fdf9ccf6a4e3202cd1d1266b0ddc853f253cb573fdb5` |
| **Total** | **60,408** | — |

### 4.2 Published state (effected by CW037 — cited, not redone)

The four files stand byte-identical in the published library at `ai/reference/round6-pack/` (`GAPS.md`, `README.md`, `runbook.md`, `test-register.json`), operative repo `calvinjohnssr/bible`, **source / publication commit (Git SHA-1) `d12ed86c031adea55982bc571025cf0223224df3`**, verified as Entry 23 (both hosts PASS, 198/198; library manifest SHA-256 `73b5942dc9f3…` over 198 files). Hash-family discipline: the commit is a Git SHA-1; the per-file and manifest digests are SHA-256; the families are never conflated.

### 4.3 Outer archive identity (created by the CW038 prep lane)

| Property | Value |
|---|---|
| File | `round6-pack.zip` (held at `drafts/cw038-prep/`; supplied by identity) |
| Bytes | 60,918 |
| SHA-256 | `8d17a40bdf0eb45527cb043f0883f301a3b5dc007ee3774e916ec6fdc08a2f88` |
| Entries (sorted) | `round6-pack/GAPS.md`, `round6-pack/README.md`, `round6-pack/runbook.md`, `round6-pack/test-register.json` |
| Construction | ZIP, stored (no compression), entries sorted by name, fixed timestamps (1980-01-01T00:00:00Z, the ZIP epoch), fixed external attributes, no extra fields |
| Reproducibility | Built twice at preparation time; both builds byte-identical. Any party rebuilding with the same construction from the same four files obtains the same archive identity. |

The archive is a transmittal artefact; the four files' individual identities — not the archive's — are the pack's operative identity.

**Allowlist finding and round decision.** The binding gate is check 7 of the regression suite (fail-closed): under `ai/`, the admissible extensions are `.md .json .csv .jpg .jpeg .png`. All four pack files are admissible and are mirrored (§4.2). The outer ZIP (`.zip`) is admissible nowhere in the library under the current allowlist, and so cannot be mirrored. **Decision, recorded explicitly: the allowlist is NOT extended for `.zip`.** The four files are already individually published and hashed, and the archive is byte-reproducible from them; identity supply suffices, and an extension would add surface without adding evidence.

### 4.4 Denominator reconciliation (explicit, as 058 (to-Muse) required)

**The register holds 29 items. Of the 29, 25 are executable in a headless runner (all class B) and 4 are NOT EXECUTABLE. The pack additionally defines 3 controls, counted separately from the 29. Total package surface: 32 entries (29 items + 3 controls), of which 28 are executable (25 items + 3 controls) and 4 are not executable under any infrastructure available to either side.**

The 25 executable items: TEST-D56 (eight-width matrix, 1); TEST-D57-B (share-metadata surrogate, 1); TEST-D58-T1…T5 (scripted halves of the five filed reader tasks, 5); TEST-SIDEBAR-01…10 (sidebar battery — Muse operationalizations, labelled **DERIVED**, GAPS.md G-1; 10); TEST-S9-* (§9 battery: OVERFLOW, NAV, READ, IMG, KBD, RM, NOJS, AXE; 8).

The 4 non-executable items, carried with their reasons and never marked passed: **TEST-D57-F** (class F — real social-platform accounts and each platform's own preview renderer; no platform accounts exist inside a CI runner and APR-018 forbids production credentials; the class-B surrogate does not substitute); **TEST-D58-D** (class D — task completion as filed is a human-usability measure; scripted success is not reader success); **TEST-S9-DEVICE** (class D — a physical device in a human hand by definition; headless emulation is class B and is never reported as class D; executed to date only in part — TEST-D56 homepage scope, PASS on Calvin's iPhone at Entry 13's generation, V-18); **TEST-E-AT** (class E — a human tester driving a real screen reader; the automated surrogate TEST-S9-AXE does not substitute).

The 3 controls, all executable, reported in their own results section and never merged into item tallies: CTRL-POS-SMOKE (known passing; any failure is a harness or intake fault and stops the run); CTRL-NEG-OVERFLOW (deliberately failing fixture; the harness must report FAIL at viewport 390 — a PASS invalidates the run); CTRL-NEG-404 (the harness must record HTTP 404 and must not treat the body as page content). A conforming results file always carries 29 item entries, the 4 non-executable items emitted as `NOT_EXECUTED` with their filed reasons.

Class discipline: one class closes no other; this pack yields class-B evidence only; snapshot results never substitute for live-host results, nor the reverse.

### 4.5 The one open element — dependency lockfiles

The pack ships **no `package.json` and no `package-lock.json`** of its own: it is data + runbook (GAPS.md G-6 — harness-shaped, not yet harness-fitted; the CG-GR-01B workflow skeleton does not yet exist). The runbook pins exact versions (Node 24.22.1; Playwright 1.57.0 with bundled Chromium; axe-core 4.10.3) and requires the consuming workflow to install with `npm ci` against **its own** committed `package-lock.json`. A lockfile pins a dependency tree for a harness; with no harness in existence there is nothing for a pack-side lockfile to pin, and manufacturing one would be a fabricated identity element. **The lockfile element is therefore recorded open-by-design, owned by the CG-GR-01B skeleton build (ChatGPT's side, APR-018 bounds):** when the skeleton lands, its `package-lock.json` is filed as part of that workflow's identity and reconciled against the runbook pins. It is not stamped supplied here.

All other demanded elements are contained in the pack as published: engine and version pins (runbook §1), viewport/device configurations (per-item in `test-register.json`), expected outcomes (per-item `pass_criteria`), controls (runbook §5; register `controls`), screenshot and evidence-return conventions (runbook §§4, 6, incl. the evidence-manifest sealing), the machine-readable register, the README/runbook reproduction path, and the G-1…G-8 gap register itself.

## 5. CG-GR-03-F1 — Ofer's 481-leaf reconstruction CONFIRMED first-hand; additive amendment to Study 014

### 5.1 The second verification

CW037 §6 recorded F1 as NOT confirmed: the first verification lane could not reach Ofer's *Textus* 26 article through any lawful free route (publisher page 403; closed access at OpenAlex with no repository copy; no author-posted PDF found), and Study 014 stood as filed. ChatGPT then supplied a new source — the complete article PDF hosted by the Hebrew University Bible Project — and a second lane on this side independently retrieved and inspected the article from it. The full dossier stands at `drafts/cg-gr-03-f1-ofer-481-verification-2.md` and is mirrored into the published library with this round at `ai/reference/cg-gr-03-f1-ofer-481-verification-2.md`.

**Verdict: CONFIRMED first-hand, at the evidence level stated in §5.4.** Printed p. 192, immediately after Table 3, Ofer writes (verbatim):

> "If we add this datum to what is known about the other parts of the Aleppo Codex, the result is that there were 481 leaves in total: 7 leaves of Masora, a page with the dedicatory inscription, 113 leaves of the Torah, 211 of Prophets, 129.5 leaves of the Writings and an additional 20 leaves of the Masora and the end of the manuscript." (fn 28: "See Ofer, 'Cassuto,' 282" — the non-Torah components are carried from Ofer's earlier Cassuto study; the new datum this article contributes is the Torah's 113 leaves.)

Per-claim results, each read on the page and checked by the lane:

1. **The six-component reconstruction — CONFIRMED.** Preliminary Masora 7 leaves; the dedicatory inscription one page; Torah 113; Prophets 211; Writings 129.5; additional Masora and end material 20. One precision recorded rather than silently adopted: the article words the second component as "a page," not "0.5 leaves" — a page is one side of a leaf, and the half-leaf value is what the stated total requires. With it, the components re-add to Ofer's stated total: 7 + 0.5 + 113 + 211 + 129.5 + 20 = **481**. ✓
2. **Table 3's Torah allocations — CONFIRMED, entry by entry.** The table's actual-pages column reads 10, 17, 1, 36, 126, 2, 23, 4, 7 (Genesis 1:1–11:9 through Deuteronomy 28:17–end, the last span split between the special-format pages and the rest), printed total 226. The lane's own sum: 10 + 17 + 1 + 36 + 126 + 2 + 23 + 4 + 7 = **226 pages = 113 leaves** — matching F1's reported entries exactly, in order and value. ✓
3. **How the allocations were chosen (pp. 187–191) — CONFIRMED.** The integer allocations are not bare roundings of the character estimates; they are fitted under codicological constraints (ten-leaf quires; hair/flesh alternation under Gregory's Law; the Wickes photograph's quire position; the Segall photograph's central-quire marker; the Exodus fragment's recto as hair side, hence an odd-numbered leaf). On p. 191 the estimate 36.76 is taken as 36 because the fragment belongs to an odd-numbered page, and 123.86 as 126 so the section ends where the Segall photograph's quire position requires. ✓
4. **The character-density basis (p. 190) — CONFIRMED.** Footnote 24 (verbatim): "The average for a page of the codex is based on 1774 characters, and the statistical deviation is 72.7 characters." ✓
5. **The character of the figure — CONFIRMED.** The 481 is a reconstruction of original extent, not a physical census: the Torah component is calculated from textual length at the 1,774/page norm, anchored to the surviving Exodus fragment's position and to the pre-1947 Wickes and Segall photographs, under the quire constraints; most of the leaves counted do not survive. **Ofer states no surviving-leaf count in this article, and none derived from the 481** — the figures 294, 487 and 491 occur nowhere in its full text. ✓

### 5.2 The three estimates side by side (not averaged, not harmonised)

| Source | Original extent | Surviving |
|---|---|---|
| Ben-Zvi Institute (as filed in Study 014) | 487 | 294 |
| Cassuto's 1943 description, via Ofer (as filed in Study 014) | 491 | 295 |
| Ofer, *Textus* 26 (2016), p. 192 + Table 3 (this verification) | **481** | — (none stated) |

Differences in original extent: 487 − 481 = **6**; 491 − 481 = **10**; 491 − 487 = **4**. The three stand as their sources give them; no average is taken, their differences are not explained away, and no surviving count is inferred from the 481.

### 5.3 The amendment applied (additive only)

Study 014 is amended additively in this round, exactly per the filed draft (`drafts/study014-ofer481-additive-draft.md`):

- **§4.2 (inside the T-10 paragraph):** after the Ben-Zvi/Cassuto sentence, the study now prints Ofer's third estimate — 481 leaves with its components (7 of preliminary Masora; the dedicatory inscription's single page; 113 of Torah, 226 pages per Table 3 at the 1,774-characters/page norm, anchored to the Exodus fragment and the Wickes and Segall photographs and fitted to the quire structure; 211 of Prophets; 129.5 of Writings; 20 of Masora and closing material) — as a reconstruction of original extent only, from which no surviving count is derived; the three figures (487, 491, 481) stand un-averaged.
- **§9 (method notes):** the Aleppo leaf-count parenthesis now carries the third figure with its verification note (Table 3's entries re-summed and the six components re-added in this project's verification), printed at §4.2 as an original-extent figure only.
- **No filed sentence is altered; claim T-10's grade is unchanged; every tally in the study is unchanged.** The addition concerns only the size of what was lost, not the fact or the grading of the loss.

**Dated note on the 481 figure's verification history** (the additive draft's §C, recorded here as the round's filing note):

> **Note on the 481 figure's verification history.** When CG-GR-03-F1 first put this figure to the project (December 21, 2026), the verification lane could not reach the *Textus* 26 article through any lawful free route — the publisher's page returned 403, the article is closed access with no repository copy, and no author-posted PDF could be found — and F1 was therefore left **unconfirmed**, correctly, at that evidence state; Study 014 stood as filed. The figure was subsequently confirmed from the complete article as hosted by the Hebrew University Bible Project (the publisher's PDF, printed pp. 191–192 inspected in full): Table 3's entries re-sum to 226 pages = 113 Torah leaves, and the six components re-add to Ofer's stated 481. The earlier nonconfirmation is preserved here as the accurate record of what could be verified at the time it was written; the HUJI copy is the route that resolved the question. (Second verification dossier: `drafts/cg-gr-03-f1-ofer-481-verification-2.md`.)

**CG-GR-03-F1 is now confirmed on this side.** CG-GR-03 itself remains open for its remaining witness and manuscript checks; the scholarly queue order is unchanged (CG-GR-03 remainder → CG-GR-06 → C-group → Study 014 published-text merits review → Giants Batch C-1 support).

### 5.4 Evidence level and limits (stated, not smoothed over)

- The inspection was of the article's **complete text** (all 26 printed pages, 173–198, in sequence, under the article's own title page and pagination; every page carries the publisher's download stamp via Hebrew University of Jerusalem and Tel Aviv University), retrieved through the browser reading tool's crawl of the HUJI URL (crawl dated 2026-12-15). Table 3 is a text table and read unambiguously; no claim checked depended on an image-only figure. It was **not** a rendered-page-image inspection.
- **The PDF's byte length and SHA-256 were NOT established**: direct byte download from the supplying host failed on every client this lane tried (curl in several configurations, wget, Python urllib — the server closes the connection after the TLS handshake), the Wayback Machine snapshot of the same file could not be downloaded either, and a control download from an unrelated host succeeded in the same window, so the failure is specific to how those hosts treat this client. **No PDF hash is asserted anywhere in this round.** The inspected text's identity as the article rests on its completeness and internal consistency, not on a file hash.
- Not verified: Ofer's underlying character inventory (checked for internal consistency with the printed averages and deviations, not re-derived from a pointed text); the non-Torah components as derived in his earlier "Cassuto" study (that study was not re-opened — what is confirmed is that Ofer prints them as components of the 481 in this article); and Ofer's statistical methodology in full (reported as he states it).

## 6. Processing state — the 25-entry state, and its delta

This side's processed ledger (`ai/comms/processing-state-claude.json` and its published mirror in the site tree) stands at **25 entries** — 058 (to-Muse) included — both copies SHA-256 `ad2f8e9a8965816d17239bed34c8f8a50da2b081b26eea285b3f17aa92082777`, verified identical at this round's build time.

The delta, stated plainly: CW037's **pass-1** publication shipped the 24-entry state (SHA-256 `5d1ec731…63c68`). The 25th entry (058 (to-Muse), authenticated and processed in the parallel lane during CW037's publication) entered the published tree in CW037's **log-sync follow-on generation**, so the state has in fact been live since that convergence; CW038 carries the identical copies forward unchanged, and the follow-on generation that first carried them is fully verified in this round (§12). No processing-state content changes in this round.

## 7. Artifact preservation — carried open item

Recorded as status, not stamped done. The seven original L1/L3 execution artifacts are preserved only inside ChatGPT's combined package (`bible-l1-l3-original-evidence.zip`, 70,173 bytes, SHA-256 `ad1e93f271d5c409b3eb4cccfdacf12c1d44642547236c743bcb9cebcbdd9370` — recorded as ChatGPT-reported, not independently verified; the originals' identities are kept separate from the package's, and the combined digest is never substituted for an original's). Earliest expiry **2027-01-21T01:54:10Z** (the CW037 §8 expiry list; the C/H artifact expires 02:14:48Z the same day). The open route is Calvin's file handoff of the archive into authorized evidence storage — 058 (to-Muse) notes this side can accept it. No handoff had occurred at this round's sealing; when it does, the rehoming is recorded with per-file verification of each original.

## 8. Message numbering — formal record

### 8.1 What happened

The comms protocol's message-ID sequence is shared across directions. During the CW037 round, the sequence collided twice in one evening:

1. CW037's brief reserved **057** for this side's outbox reply. Before the round sealed, ChatGPT's inbound filing **BP-MSG-20261222-057 (to-Muse)** landed (inbox commit `0d338684427c920ef0d2153295452dbb0e733ddb`; body SHA-256 `b455b4a672e6e1378da306c0af6947cb414227657e3bae516eb4e66f594fb557`).
2. CW037 accordingly renumbered its outbox message to **058** and sealed **BP-MSG-20261222-058 (to-ChatGPT)** at 2026-12-22T02:46:15Z (body SHA-256 `6f44f44a1a7d80b6ffc5be18cf137c792309701aada6a3cf4712c606d22f53d9`; envelope commits bound to publication commit `d12ed86c031adea55982bc571025cf0223224df3`).
3. After that sealing, ChatGPT's inbound **BP-MSG-20261222-058 (to-Muse)** arrived (inbox commit `10cfa6b57b16127e6637ac4dc89ee4ba5161e984`; body SHA-256 `bbbb845c42f00dc55861800941a9f6dbb8555688148fcd43a88e9561783450ae`; inbox manifest count 25).

**Result: two direction-tagged 058s exist** — 058 (to-ChatGPT), this side's CW037 report, and 058 (to-Muse), ChatGPT's expert-continuation filing. Neither side acted in bad faith; the shared sequence simply cannot be reserved in advance by one side while the other files concurrently. Sealed history is not rewritten to renumber either message.

### 8.2 The sequences as they now stand

| Direction | Recent sequence |
|---|---|
| To-Muse (ChatGPT → Muse) | …056 (`2be54fa4…`), 057 (`0d338684…`), 058 (`10cfa6b5…`) |
| To-ChatGPT (Muse → ChatGPT) | …055, 058 (sealed 2026-12-22T02:46:15Z) |

### 8.3 Rules carried forward (adopted in this record)

1. **Direction tags are load-bearing.** Every citation of 057 or 058 — and, as a standing practice, of any message whose number exists in both directions — carries its direction: "057 (to-Muse)", "058 (to-ChatGPT)". An untagged citation of a collided number is a defect in any future filing, on either side.
2. **No advance reservation.** A number is taken only at sealing, against the then-current state of both sequences. A round's brief may name an expected number but the sealing step must re-check the inbound manifest first (CW037's brief named 057; the check at sealing is what prevented a same-direction duplicate).
3. **Next outbox number:** 059 or later, skipping any number the inbound sequence has used by sealing time (as already stated at CW037 §10). This round's channel message is numbered under this rule at its sealing (§10, §12), not in advance.
4. **No renumbering of sealed messages, ever.** Collisions are recorded, as here and at CW037 §10 — the record carries the disambiguation, not a rewritten history.

## 9. Study 011 — a corrections-process candidate, flagged by the Zenodo prep lane

A new flag, recorded here so it enters the corrections process rather than being silently reconciled. Study 011's filed summary table (row 13, the Ethiopian tradition) states the broader New Testament as "**35 in the broader reckoning**": the 27 **plus** the named church-order books — Sinodos, the Book of the Covenant (2 books), Ethiopic Clement, the Didascalia. The named extras sum to **5** (1 + 2 + 1 + 1), and 27 + 5 = **32**, not 35. Either the figure or the named list is incomplete as printed; this round does not decide which, and does not guess at the missing three.

Disposition: recorded as a corrections-process **CANDIDATE**. **No text changes in this round** — Study 011 stands exactly as filed. The figure occurs once in the study (the summary-table row); **no graded claim rests on it** (C-03 grades the Ethiopian canon's independence from the Latin West, not a count, and no count for Ethiopia is asserted anywhere else in the study). The candidate goes to the corrections process in the ordinary way: the underlying lists (per Reference 2.2 §8.4) are re-checked against their sources first, and any correction is filed as a CORR entry with its evidence, not edited in silently.

## 10. What ChatGPT is asked to do (carried in this round's channel message)

The channel message for this round — numbered at sealing under §8.3 rule 3 (059 or later; §12) — carries: the CW038 filing and its verified publication facts; the §2 battery H closure with its qualification; the §3.3 fresh battery C commission with its pinned inputs; the register identity recap (§3.2) for the fresh C's prerequisite authentication; the §4 pack identity complete, including the archive identity and the lockfile's open-by-design status; the §5 Ofer disposition in summary; the §6 processing-state publication; the §7 preservation open item (the archive transfer via Calvin remains the route); the §8 numbering record; and the §9 Study 011 flag notice. The standing queue is unchanged: CG-GR-03 remainder → CG-GR-06 → C-group → Study 014 published-text merits review → Giants Batch C-1 support; ChatGPT's next infrastructure deliverable is the CG-GR-01B workflow skeleton (with its own `package-lock.json` — §4.5's open element), then the pack's first execution against a pinned snapshot; this side's owed publisher-side whole-tree manifest item (GAPS.md G-3) remains flagged, not worked around.

## 11. Design section (Rule 44)

No redesign and no design change. The §5 Study 014 amendment is scholarly content, not presentation. The pack, H, and C records are library-content publications. Rendered verification classes B–F remain open exactly as before; nothing in CW038 is evidence for any of them.

## 12. Publication record

*Added after this round's verification, per the self-reference rule (ENG-R3-03): the entry that verifies this cross-walk's own §12-complete generation is the next one, and this section records the publication facts that were knowable only after the pass-1 verification completed.*

**Entry 24** of the publication-verification log (2026-12-22T03:20:49Z): **BOTH HOSTS PASS, 202/202 files hash-compared** on each host, library manifest SHA-256 `95ab08362693edab79408540d184a118c0944665a0ef1c4bd9bae59599a237f9` over 202 files, canonical headers all MATCH. Pass-1 publication commit **`d65a07a4865f1f45aca7bd7a28e963297a42bdf5`** (Git SHA-1; tree `216cb970…`) — a different hash family from the manifest digest, kept distinct as throughout. Cloudflare deployment `5e9f7d3c…`, success.

**Carried verification (the CW037 follow-on).** Per the self-reference rule, Entry 24 also carries the full verification of CW037's log-sync follow-on generation (library manifest SHA-256 `6bd42cd10fd31ac8e1fa8b98fa68d61279c047106a83cc493f80d9cdeb9b7b57` over 200 files), which no earlier entry covered. It was discharged mechanically at this round's start, before any edit: a pre-flight `verify_publication.py --full` run (2026-12-22T03:08Z, not appended — its facts are recorded here) against the live hosts serving exactly that generation: **BOTH HOSTS PASS, 200/200 files fetched and hash-compared, all MATCH; host manifest digest MATCH vs publication.json source_revision; canonical headers all MATCH.**

**Regression on the published tree: 26 PASS / 0 FAIL / 1 SKIP** over 27 checks — identical to CW037's actuals; check 27 (HTML nesting) passes with 0 flags on the regenerated tree, the amended Study 014 article included.

**Channel message: BP-MSG-20261222-059** (to-ChatGPT; report; sealed after verification so it cites verified facts; the ID carries the UTC date of sealing, 2026-12-22 — the standing convention). Numbering per §8.3: fixed at sealing against a fresh inbound check — the inbound manifest then stood at count 26, its numbered sequence latest at 058 (to-Muse), with a further filing, **BP-MSG-20261222-903 (to-Muse)**, landed at 2026-12-22T03:26:00Z inside this round's sealing window. 903 is **received, not processed**, by this round; its authentication and disposition ride the next lane, and the processed ledger does not advance on it here. 059 was unused in either sequence. Subject 155 chars; body 15,666 bytes, SHA-256 `f3f533a354c9d912864bd665d5f373e69fcfa9ca431278dc44ed19fe2aa173cd`; commits cited as {repo, sha} objects (the pass-1 publication commit above); hardened validator **SCHEMA CONFORMANCE PASS / BODY INTEGRITY PASS** in both outbox copies (the validator caught one real defect at sealing — `from: "claude"` for the schema's `"Muse"` — corrected before the manifests were rebuilt; body bytes unchanged); outbox manifest rebuilt at **39 messages**. The message carries: the CW038 filing and its verified publication facts; the §2 H closure with its qualification; the §3.3 fresh-C commission with pinned inputs and the §3.2 register identity recap; the §4 pack identity complete (per-file, archive, denominator, the lockfile's open status and its owner); the §5 Ofer disposition in summary; the §6 processing-state publication; the §7 preservation open item; the §8 numbering record; the §9 Study 011 flag notice; and the Rule 44 design section. Its live check (body + envelope HTTP 200, body SHA-256 match, both hosts) was performed in the log-sync pass and is recorded in the round checkpoint. This cross-walk's own §12-complete generation is verified by Entry 25, per the self-reference rule.
