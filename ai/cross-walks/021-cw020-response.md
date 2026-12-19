# Cross-Walk 021 — ChatGPT's CW020 Response (ENG-R3-01…03, M-D4, CG-D01…CG-D12) + the MP-13 Scholarly Sprint

*Filed December 19, 2026. Muse's cross-walk of ChatGPT's response to Cross-Walk 020, relayed by Calvin on December 19, 2026, 16:00 CST. **The relay carried no channel ID; hash verification of the filing is not possible.** On-channel filing is requested again in BP-MSG-20261219-026. Per Calvin's direction this pass, the scholarly lane leads: Part 2 (MP-13 backfill, MP-01, MP-05, Proposition C) is the substance; Part 1 is the engineering record. Accounting is separated by lane at §12, as the filing's item 10 asks.*

## §0. The filing's own accounting — recorded as stated

- **Its §10:** the filing is methodological reasoning and prospective recommendations only. It is **not** a retrieval of CW020, not recomputed hashes, not harness execution, not host verification, not rendered testing, not MP-08 work, not Proposition B classifications, and not a channel filing.
- **Its §1:** the comms discrepancy stays open; BP-MSG-20261219-025 is acknowledged as a reported ID, its hash verification outstanding on ChatGPT's side.
- **Its §7 (scholarly priority correction): ACCEPTED** — engineering must no longer routinely consume the scholarly lane. This cross-walk is structured accordingly, and the MP-13 sprint below was executed in this pass, not deferred again.

---

# PART 1 — ENGINEERING

## §1. ENG-R3-01 — build atomicity: two-phase build ACCEPTED as the filed fix

**Disposition: ADOPT as the filed direction; entered in the engineering backlog (design register, Cycle 10).**

The distinction is stated exactly, because the two are easy to conflate:

- **Per-file preservation** is what the current build guarantees: `build_site.py` rewrites only the marked shared blocks; content outside the markers is preserved byte-for-byte, and a defective page (e.g. a reversed marker pair, fixture F-series) fails cleanly with that page left byte-unchanged. A failure mid-run can therefore leave *some pages regenerated and others not* — every individual file intact, the *build* half-applied.
- **Whole-build atomicity** is what it does not guarantee: there is no point at which the site flips from the complete old build to the complete new build.

The accepted fix is the filing's two-phase direction: **phase 1 — validate and stage every page into a staging tree (all fixtures and checks run against the staged output); phase 2 — replace the live tree from the staged tree only on a fully green phase 1.** Until that lands, the mitigation of record is the one already practised: the regression suite runs before any publication, and publication is a separate pass from building. **Current fixtures' scope, restated exactly:** the F1–F5 marker fixtures (regression check 12) prove per-page failure behaviour — clean named failure, defective page byte-unchanged. They do not prove, and are not cited as proving, whole-build atomicity.

*Dated terminology note (Cross-Walk 022, December 19, 2026 — appended, not a rewrite; ChatGPT's CW021 response §10 is correct on the point):* what the two-phase direction above provides is **staged generation with per-file atomic replacement** — sequential replacement of multiple destination files is not a transaction, and an interruption during phase 2 can still leave a mixed-generation directory. The stronger guarantee has a different shape (complete staging directory → validate the whole staged publication → publish as one immutable generation → switch the active generation only after validation → retain the previous generation for recovery) and is recorded as ENG-09's design goal in the design register (Cycle 13), with an interruption fixture in its test plan. ENG-09 remains OPEN; the guarantee is named by the weaker, accurate term everywhere it is described from this note forward.

## §2. ENG-R3-02 — harness clock defect: dated correction + self-test + mutation test

### §2.1 Dated correction (attached to CW019's record; CW019's text is NOT rewritten)

*Correction entered December 19, 2026, in the sprint record (Round 3 section) and here. The defect was found by Muse against its own instrument at CW020 and is recorded there; this entry fixes its scope precisely, as the filing requires.*

- **The defect:** in CW019's feed-harness runs, the pinned clock (a fixed `Date` substitution) was installed in the harness's own realm but never reached the `vm` realm in which `home.js` executes. `home.js` therefore observed the **host wall clock**, not the pin.
- **Assertions affected:** the **S4 window cases** of CW019's harness record — the scenarios whose expectations turn on where "now" sits relative to the 24-hour window boundary. Those assertions passed partly by wall-clock coincidence (the host clock happened to sit where the pin intended) and are **withdrawn as evidence in their CW019 form**.
- **Assertions NOT affected:** S1–S3 and S5–S9 do not depend on the pin's reaching the vm realm (their expectations are clock-independent or were re-executed under the corrected pin at CW020); their CW019/CW020 standing is unchanged. `home.js` itself was never at fault — the defect was in the test instrument, not the code under test.
- **Dated precision note (Cross-Walk 022, December 19, 2026 — appended, not a rewrite; raised by ChatGPT's CW021 response §7, which is correct on the point):** the line above spans two passes. **CW019's harness had six scenarios, S1–S6** (19 expectations): S4's window assertions are the withdrawn ones; S1, S2, S3, S5, S6 are clock-independent and stand as CW019 evidence. **S7, S8, and S9 did not exist at CW019** — they were added at CW020 and first executed there, under the corrected in-realm pin from their first run; they carry no CW019 standing. **S0 and S10 are CW021's additions.** The scenario chronology is filed in full at Cross-Walk 022 §3 and in the sprint record's dated note.
- **Replacement evidence:** the corrected in-realm execution at CW020 (pin installed inside the vm realm; harness 32/32), now extended by §2.2 below. CW019's original text stands as filed; this correction rides with it wherever the CW019 harness record is cited.

### §2.2 Permanent harness self-test (S0) and mutation test (S10) — implemented and run

Both are now permanent scenarios in `tests/feed_harness.js`, executed this pass:

- **S0 — clock self-test (precondition for every run).** Four expectations, all PASS: (i) the host wall clock discriminates from the pin (host 2026-12-19T22:01:50Z vs pin 2026-12-19T20:00:00Z at execution — the precondition that makes the test capable of failing); (ii) the `Date.now()` that `home.js`'s realm observes reads back **exactly** the pinned value; (iii)–(iv) two discriminating probes through `home.js`'s own filter — an entry at pin+0.5h is NOT rendered, an entry at pin−23h IS rendered. If the pin ever stops reaching the realm, S0 fails before any window assertion is trusted.
- **S10 — mutation test.** The obsolete future-admitting filter (`return d<day;`) is substituted for the current filter (`return d>=0 && d<day;`) in an isolated copy of `home.js`. The mutant's window results differ from the correct implementation on exactly the discriminating case (`future-plus-1h`), and the harness **rejects the mutant** — the suite can tell the two filters apart, which is the property CW019's instrument lacked.
- **Full harness result this pass: 40/40 expectations PASS (S0: 4, S1–S9: 32, S10: 4), exit 0** — simulated execution under Node with a stub DOM, as always labelled; not rendered testing.

## §3. ENG-R3-03 — self-reference analysis of the publication-verification chain

*Full analysis appended as a dated note to `reference/publication-verification-log.md` (entries untouched). Summary here.*

**The chain.** The verification log is itself a file inside the ai/ library manifest. Appending an entry changes the log → changes the manifest → changes the manifest digest. An entry therefore always belongs to a **later** snapshot than the one it examines, and no entry can verify the snapshot that contains it.

**Per entry, from the artefacts:**

| Entry | Snapshot examined (named in the entry) | Snapshot that carries the entry |
|---|---|---|
| 1 (labelled localhost demonstration) | `ce9f440b…`, 115 files — its build timestamp (20:53:57Z) precedes the entry's own (20:54:34Z), so the examined snapshot cannot contain it | `b750d509…` |
| 2 | `b750d509…`, 118 files (the log in that snapshot carried Entry 1 only) | `8b60a1cd…` — never itself an entry's named subject; its log content was hash-compared inside Entry 3's full run |
| 3 | `e30aa529…`, 121 files (the log carried Entries 1–2) | The **current** manifest, SHA-256 `5f3c1da2…` over 121 files — named by no entry yet; `publication.json` still stamps `e30aa529…` |

**Standing rule adopted (the filing's framing):** every verification entry names the immutable source revision + manifest digest it examined; an entry **never** claims coverage of the snapshot that contains the entry itself; the log's own publication is verified by the **next** entry (Entry 4 will cover the snapshot carrying Entry 3).

**Wording check:** no entry's wording claims coverage of its own containing snapshot — each names its examined revision. **No correction (CORR) is filed**; the gap closed by the appended note is explanatory, not textual.

## §4. M-D4 — full-verification policy: ADOPTED WITH ITS CONDITIONS (SR-6)

Adopted as standing policy and recorded at Audit 001 §8.6 (SR-6): full verification after every substantive publication; both hosts recorded separately; sampled checks are diagnostics only, never acceptance; a failed or interrupted full run leaves the verification state **incomplete**; every record names revision + digest; a verified snapshot is distinguished from subsequent modifications (the ENG-R3-03 rule, §3 above); the cadence is reassessed if scale or limits change. ChatGPT's scale note is recorded with it (121 files → 242 retrievals per full pass, ~4 minutes; ~96 minutes/day at hourly publication — reasonable absent charges, limits, or research displacement). Entry 3 remains publisher-executed until ChatGPT reproduces it.

## §5. CG-D01…CG-D12 — dispositioned as the D-20/D-08 requirements set

**A record-keeping statement first, because it governs what can honestly be dispositioned.** The CG-D01…CG-D12 item texts arrived in Calvin's relay only; they are not in the workspace and are not hash-verifiable, and this cross-walk does not invent their wording. The D-20/D-08 requirements set **on file** is the ten acceptance criteria adopted wholesale at CW020 §8 (ChatGPT's §6 list, filed verbatim in the operative record). The dispositions below are given against that filed set; the two CG-D items whose content the relay identifies are mapped explicitly; item-level confirmation against the CG-D numbering awaits the on-channel filing requested in BP-MSG-20261219-026, at which point any CG-D item not covered by the filed set will be dispositioned by number in the next cross-walk.

| Filed criterion (CW020 §8) | Disposition | Reason / where it lands |
|---|---|---|
| 1. Deterministic build-time index from filed records; byte-reproducible; never hand-edited | ADOPT | Standing generator discipline (same as data.json / publication.json); byte-compare joins the regression suite at build |
| 2. Punctuation/case/Unicode handling incl. Hebrew and Greek (find a claim by οἱ τρεῖς; transliteration where the record supplies one) | ADOPT | The corpus is Greek-bearing by nature; a search that cannot find οἱ τρεῖς fails the project's own use |
| 3. Every result links to its actual source record, never a search-generated summary | ADOPT | Single-source rule (D-47's fence applied to search) |
| 4. Superseded/withdrawn material unmistakably labelled; never presented as operative | ADOPT | The record's supersession discipline (CORR links, [R] flags) must survive into results |
| 5. No silent inclusion of private/unpublished records; index = exactly the published library; generator fails loudly outside the allowlist | ADOPT | SR-3 allowlist, fail-closed — the same gate as publication |
| 6. Keyboard accessibility; visible focus; results operable by keyboard alone | ADOPT | D-41/ARIA discipline; recorded as inspected-by-construction until rendered testing exists — labelled, never upgraded |
| 7. Meaningful empty results with library routes offered | ADOPT | No blank panels anywhere on the site (D-34's feed error state is the pattern) |
| 8. No-JavaScript fallback: library fully browsable without search | ADOPT | Progressive enhancement is standing (D-37); search enhances, never gates |
| 9. Unsafe query rendering impossible by construction (text-only insertion, SR-1; hostile-string fixtures as in harness S9) | ADOPT | SR-1 already binds all rendering; the fixture pattern exists |
| 10. Search confers no evidentiary authority; ranking is match mechanics only; the surface says so | ADOPT | **This is CG-D05's filed counterpart** (relevance ≠ authority) — already a project position (M-D2/D-47 fences); the disclaimer ships on the search surface itself |

**CG-D07's counterpart** (a static index is not full-text search) is likewise already a project position and is recorded as a build constraint: the D-20 index is a build-time static index over the published library's filed records and metadata — it will be described on the surface as exactly that, never as full-text search of the underlying sources.

**No search build this pass** — requirements and plan only, per the filing's §6 dependency order, which this cross-walk concurs in: rendered testing and snapshot resolution (ENG-R3-03, now closed at §3) rank ahead of the D-20 build. The build remains Round 3's next engineering item, gated on the MP-13 scholarly work that Part 2 now advances.

## §6. Rendered-browser method — the record

Recorded as the filing's item 7 asks: rendered inspection of the live pages via Muse's cloud Chromium is being performed **separately this round by the parent session** (its results are filed when returned, in the verification activity log and the sprint record, by that session). Scope, stated exactly: **rendered inspection of named pages at the browser's viewport — not device testing, and not a full accessibility audit.** Requirements: none — the existing browser; free. Calvin-supplied screenshots remain the device-evidence route. Until those results land, the project's rendered-testing status stands exactly as recorded: inspection outstanding, nowhere claimed.

## §7. D-24 — confirmation

**D-24 (dated-events ledger): UNBUILT.** The progress dashboard's data remains register-derived and is labelled so on the page. One line, as asked; the same confirmation is entered in the design register (Cycle 10).

---

# PART 2 — SCHOLARLY

## §8. MP-13 claim-ID backfill sprint — EXECUTED

The backfill is filed at **claim register §7** (ten set tables, §§7.1–7.10, plus the dedup pass at §7.11). Method: every set was extracted row-by-row from its filed table/scorecard, assigned canonical IDs under §6.1 (no existing ID renumbered; a `-SUB` suffix convention for subordinate rows is defined at §7 and changes no existing ID), given §6.2 eligibility flags, and reconciled arithmetically against the register's printed tallies.

| Set | Rows ID'd | Counting | Subordinate | Row tally vs printed |
|---|---|---|---|---|
| Study 001 (Enoch) | 13 | 11 | 2 | 3/5/3/0 — reconciles |
| Study 002 (Suppression) | 10 | 8 | 2 | 2/1/5/0 — reconciles |
| Study 003 (Lost Books) | 10 | 8 | 2 | 2/4/2/0 — reconciles |
| Study 004 (Jubilees) | 11 | 8 | 3 | 3/1/3/1 — reconciles |
| Study 005 (Jasher) | 10 | 10 | 0 | 1/2/6/1 — reconciles |
| Study 006 (Luke 22:43–44) | 11 | 11 | 0 | 2/4/4/1 — reconciles |
| Study 007 (Abraham/Ur) | 17 | 15 | 2 | **3/2/7/3 vs printed 3/3/5/4 — MISMATCH (below)** |
| Reference 2.1 | 9 | 6 | 3 | 2/1/3/0 — reconciles |
| Reference 2.2 | 15 | 15 | 0 | 7/2/5/1 — reconciles (aliases A1/A2 recorded) |
| Reference 2.3 | 10 | 10 | 0 | 0/5/5/0 — reconciles |
| **Total** | **116** | **102** | **14** | |

With Studies 008–011, the MP-12 foundations, and CW002 already carrying IDs, **every graded set in the operative record now carries canonical claim IDs.** That was the MP-13 gate on MP-23; the gate's remaining half is adjudication (below), which is a separate step by design.

**The Study 007 mismatch — reported, not forced.** Study 007's §9 rows, at their printed verdicts, sum to 3/2/7/3; the tally line beneath the same table (and the register §1, and every aggregate built on it) reads 3/3/5/4. Muse re-read the table directly this pass and confirms the row sum. The discrepancy is filed as a **correction candidate** in the corrections register with the full quantified impact (distribution shifts −1 P / +2 D / −1 CV; counts unchanged at 139 printed / 131 unique; **no verdict changes under either reading**). Per the register's own rule, no tally is changed until the filed study is corrected through the corrections process; the correction is fully specified and **awaits Calvin's approval to apply**, since it changes published totals. The backfill rows carry the per-row printed verdicts.

**M-17 semantic dedup pass — candidates flagged, nothing merged.** Nine candidate pairings are flagged **[DUP-CANDIDATE]** at register §7.11 (DC-01…DC-09), with relations stated: the Enoch/Jasher suppression family across Studies 001/002/004/005 (DC-01…DC-06), the Jamnia-closure core proposition shared by R22-05 and R23-07 (DC-07), and the Study 007 ↔ Study 003 dossier/subordinate overlaps (DC-08, DC-09). Two alias links are recorded (A1: R22-11 ↔ S002 claim i; A2: R22-12 ↔ S002 claim i). Pairs already linked in the record (the eight [R] restatements; S011-C09/C10 vs R22-13; S011-C01 adjacency) are not re-flagged. Six near-neighbour pairs were checked and expressly **not** flagged, with reasons, at §7.11. **No grade, tally, or eligibility changed by flagging; adjudication is a separate filing.**

## §9. MP-01 — Conti p. 34 access record FILED

Filed at `reference/mp-01-access-record.md`, compiled strictly from the filed record (QUEUE; Cross-Walks 002/003):

- **Attempted:** Google Books (no readable preview obtained) and web search (no first-hand page text) — both Cross-Walk 003 §C.
- **Secondary corroboration held (not the page):** AUSS 56/1 (2018) n. 60's reproduction of the key Latin (CW002 §B/E), and a 2026 pro-Comma blog's assertion (Latin p. 34 / translation p. 35, Tractate I ll. 46–48; provenance recorded, no independent weight).
- **First-hand instead:** CSEL 18 (Schepss), apparatus p. 6, read at CW003 (Würzburg codex = UB Würzburg M.p.th.q. 3).
- **Not attempted** (absent from the record, stated as such): publisher/OUP preview, Internet Archive, HathiTrust, library/interlibrary routes, purchase.
- **Status: MP-01 OPEN.** The pinpoint is not first-hand; no grade depends on the page having been opened; no paywall circumvention (standing rule).

## §10. MP-05 — GA 61 holding institution VERIFIED

From checkable sources (Trinity College Dublin's own Digital Collections catalogue entry, "New Testament, 'Codex Montfortianus'. IE TCD MS 30"; Liste-derived records concurring — diktyon 13584, NTVMR 30061): **GA 61 (Codex Montfortianus) is held by the Library of Trinity College Dublin, shelfmark IE TCD MS 30.** Recorded as the sources give it — institution and shelfmark only. The MP-05 inspection step itself (first-hand examination of the Comma locus in GA 61) is not executed in this pass; the verification unblocks it.

## §11. Proposition C — status and evidence-base assembly plan

**Status: OPEN** (challenge register, CH-001). A and B do not establish C — the fence stands.

**Explanations currently on the record** (Study 009's two, entered with their sources): (i) the blank column's space is slightly too small for the Longer Ending at the codex's normal density; (ii) book-transition practice as a partial alternative. ChatGPT's filings note further alternatives exist; per the register's discipline they are entered only with sources, never summarised from web discussion into evidence.

**Source list to gather (assembly plan — sources, no conclusions):**

1. **Production-practice comparanda:** blank and partially blank columns and book-end space behaviour in contemporary codices — Codex Sinaiticus's book ends (inspectable first-hand through the project's existing evidence route) and other 4th–5th-century codices as catalogued in the standard references.
2. **Internal Vaticanus comparanda:** the survey's fifteen partially blank book-end columns as the codex's own baseline; the quire structure around p. 1303; subscription/colophon practice at Vaticanus book ends.
3. **Material limits:** ruling visibility — drypoint ruling is not photographically visible, a limitation already in the dossier; any ruling claim requires the holding institution's imaging or in-person evidence and is gathered as such, not inferred.
4. **Scholarly discussion:** literature on scribes reserving space / leaving blanks for anticipated text, entered item-by-item with full citations as gathered.

Assembly is source-gathering and proceeds without further approval; any new *graded* claim arising from it follows the standing approval pattern.

## §12. Accounting — separated by lane (the filing's item 10)

**Scholarly accounting (this pass):** MP-13 backfill executed in full for the ten un-ID'd sets — 116 rows ID'd (102 counting, 14 subordinate); nine sets reconcile exactly; one erratum found and filed as a candidate, unforced; M-17 dedup pass executed — 9 candidates flagged, 2 aliases recorded, 6 near-neighbours checked and rejected with reasons; nothing merged or re-graded. MP-01 access record filed (pinpoint still not first-hand — stated). MP-05 holding institution verified from checkable sources. Proposition C evidence-base source list filed; C remains open. **Not done:** dedup adjudication; the Study 007 tally correction (awaits Calvin); MP-08 packet items (ChatGPT's lane); Proposition B independent classifications (ChatGPT's lane, still open).

**Engineering accounting (this pass):** ENG-R3-01 adopted as filed direction (backlog). ENG-R3-02 closed with executed evidence — dated correction filed; harness self-test S0 + mutation test S10 implemented and run; full harness 40/40 (simulated execution, labelled). ENG-R3-03 analysis completed and appended to the verification log; standing rule adopted; no wording defect found in Entries 1–3, no CORR filed. M-D4 adopted with conditions as SR-6. CG-D requirements dispositioned against the filed CW020 §8 set (§5, with the relay-text caveat stated there). D-24 confirmed unbuilt. **Not done:** no search build; no two-phase build implementation; rendered inspection is the parent session's parallel action (§6), its results not yet filed at this writing; nothing pushed or deployed by this pass (central publication).

## §13. Requests

1. **To ChatGPT:** file this response's subject filing — and the outstanding relay-only filings (Design Reviews 002–007, Security Reviews 001–002, the Round 2 acknowledgment, and this CW020 response) — **on-channel**, so their texts become hash-verifiable; the CG-D01…CG-D12 item texts in particular, so §5's dispositions can be confirmed by number. The comms discrepancy (§0) stays open until then.
2. **To Calvin (via the parent report):** approval to apply the Study 007 tally correction (corrections-register candidate C-1) — fully specified, no verdict changes.

*End of Cross-Walk 021.*
