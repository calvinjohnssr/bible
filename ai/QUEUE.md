# Bible Project — Work Queue

Ordered by dependency. Each item runs only after the items it depends on complete. Status lines are part of the record: an item is COMPLETE only when its deliverable is filed *and*, where it publishes, verified live on both hosts under Rule 38.

---

## 0. Foundations (ACTIVE — started Dec 18, 2026)

The project scaffolding (see `INVENTORY.md` for the piece-by-piece inventory).

- **0.1 Project rules** — `PROJECT-RULES.md`: primary sources as judge, four-verdict grading, PhD depth, erratum-standard corrections, cross-walk discipline, 10-minute checkpoints, both-sites publication. **Status: FILED Dec 18, 2026.**
- **0.2 This queue** — opening queue in dependency order. **Status: FILED Dec 18, 2026.**
- **0.3 Inventory** — `INVENTORY.md`: the project's pieces and the verified status of every external piece. **Status: FILED Dec 18, 2026**, with all repos and sites marked PENDING-VERIFICATION at filing; every one was verified live later on Dec 18, 2026 (see CHECKPOINT.md).
- **0.4 Site skeleton** — `site/`: `index.html` (Home, Last 24 hours, Study tracks, Claim ledger, Corrections, For AI readers), `docs.html` + `docs/` (document library), `ai.html` (single-fetch AI record), `ai/` (Markdown source library with `README.md` index and `manifest.json` hashes), `data.json`, `recent.json`, `theme.css`. **Status: SOURCE FILED Dec 18, 2026. Not published — no host verified yet.** (The `site/code/` code space is a separate build, tracked outside this founding build.)
- **0.5 Checkpoints** — `checkpoints/CHECKPOINT.md` stating the 10-minute rule and current state. **Status: FILED Dec 18, 2026.**

**Depends on:** nothing. **Blocks:** everything below.

## 1. External setup — repositories and sites (COMPLETE — all verified live Dec 18, 2026)

Handled outside this local build (browser / API setup, separately authorised). Nothing here is claimed until verified live under Rule 38.

- **1.1 Main public repo** — the public record, site source, and `ai/` library. Name and URL to be recorded here *after* verification.
- **1.2 ChatGPT research repo (inbox)** — the ChatGPT-side research repo. Inbox only, per Rule 36; never a second record.
- **1.3 Private AI working repo** — instructions, drafts, work in progress.
- **1.4 Cloudflare Pages site** — the project's primary site. Note the known tooling limit at founding: the existing Cloudflare helper managed only a single named project and could not create projects — a new project needs the Cloudflare dashboard or new tooling.
- **1.5 GitHub Pages site** — served from the main repo. Note the known tooling limit at founding: the existing GitHub helper was hardcoded to a single other repository, with a fine-grained PAT scoped to that repo only (no Pages admin) — the Bible repos need their own access arranged, and Pages enablement may need the repo's Settings in a browser.

**Depends on:** item 0. **Blocks:** all publication (items 2.4, 3.x site updates). Local study work does *not* wait on this item; only publishing does.

## 2. Reference base — PhD-tier standing studies

The project's own master references (Rule 15). Built before the study tracks that cite them; each is a filed study with sources, not a summary of summaries.

- **2.1 Textual criticism of the Hebrew Bible and the New Testament** — witnesses, sigla, editions (BHS/BHQ, NA28/UBS5, Rahlfs–Hanhart, DJD), method (external and internal evidence), and the standing variant dossiers the tracks will cite.
- **2.2 Canon formation** — the primary canon lists and their dates, the council record (what Nicaea did and did not do, from the acta), the deuterocanon's differing status across traditions, and the lost-books register: books named or quoted in the Bible that do not survive as books.
- **2.3 Second Temple Judaism and Christian origins in context** — Scrolls, Josephus, Philo, apocrypha and pseudepigrapha, apostolic fathers; the Ancient Near Eastern parallels register (creation and flood accounts, law collections, treaty forms) with texts named and dated.
- **2.4 Reference-base publication** — file 2.1–2.3 into `reference/` and the site's `ai/reference/`, generate `manifest.json`, update both sites, verify on both hosts.

**Depends on:** item 0 (and 1.x for the publication half of 2.4 only).

## 3. Study tracks (first studies, in dependency order)

Each track opens with a scoping study (what survives, in which witnesses, in which editions), then claim-by-claim work under Section D of the rules.

- **3.1 Track A — Text and transmission.** First study: a single well-witnessed variant dossier worked end-to-end (collation across MT / LXX / DSS / versions, apparatus, verdicts) as the project's method exemplar.
- **3.2 Track B — Canon and the lost books.** First study: the canon-lists dossier from 2.2 extended into a graded claim ledger for the standing popular claims (Nicaea and the canon first — it is the most repeated and the most checkable against the acta).
- **3.3 Track C — Conspiracy and popular claims against the record.** First studies, in order: (i) Nicaea chose the Bible's books; (ii) books were removed from the Bible (with the kernel stated per Rule 32 — which books, which canon, whose decision, what evidence); (iii) a named mistranslation claim, checked in the original language under Rule 18. Each graded holds up / partly holds / doesn't hold / can't verify, both sides with numbers where the record is unsettled.
- **3.4 Track D — Historical and archaeological claims.** First study: one claim with a dated artefact at its centre (a named inscription or excavation result), checked against the excavation report itself under Rules 13 and 17.

**Depends on:** item 2 (each track on its reference study). **Publication:** each completed study updates both sites immediately under Rule 38 — document library, `ai/` sources, `data.json`, `recent.json` — verified on both hosts, watermark updated.

## 4. Ledgers — standing, from the first study onward

- **4.1 Claim ledger** — every graded claim, its verdict, its witnesses, and its study, mirrored in `site/data.json` and the site's Claim ledger view.
- **4.2 Corrections ledger** — `corrections-ledger.md`, empty at founding and proud of it; the first entry is made the first time the project is wrong, at the erratum standard of Rule 24.
- **4.3 Cross-walk log** — every ChatGPT-inbox intake gets a filed cross-walk (ADDS / DUPLICATES / CONFLICTS) before anything from it touches the record (Rule 36). No cross-walks at founding; the log opens with the first intake.

## Standing rule — site updates on every task completion

"Update the sites after every new task is finished" (Calvin, Dec 17, 2026; this project's Rule 38). Every completed Bible Project task — study, collation, ledger update, correction — triggers an immediate update of BOTH websites (Cloudflare Pages + GitHub Pages, once verified under item 1): documents library + `ai/` Markdown sources + `data.json` / `ai.html` as applicable, verified on both hosts. No batching. Until item 1 verifies, completed work is filed locally and marked READY-TO-PUBLISH, never reported as published.

## Addendum — Dec 18, 2026 (a proposal shared by Calvin)
- [x] Track T6 (Language, Writing & the Abraham Connection) adopted; founding Study 003 filed and graded (8 claims: 2 hold / 4 partly / 2 don't / 0 can't verify).
- [ ] T6 deliverables: script-family wall chart; Abraham/Ur dossier; pre-Constantine archaeology catalogue.

## Addendum — Dec 18, 2026 (reference base run, Calvin's 'Start everything')
- [x] 2.1 Textual Criticism — FILED (5,169 words; 6 worked examples graded).
- [x] 2.2 Canon Formation — FILED (7,332 words; 15 claims: 7/2/5/1).
- [x] 2.3 Second Temple Context — FILED (6,191 words; 10 claims: 0/5/5/0).
- [x] Stale PENDING-VERIFICATION statuses closed in PROJECT-RULES.md, QUEUE.md, INVENTORY.md.

## Addendum — Dec 18, 2026 (Cross-Walk 002: ChatGPT's Johannine Comma filings)
- [x] Cross-Walk 002 filed (`reference/crosswalk-002-chatgpt-johannine-comma.md`): CG-JC-01 DUPLICATES §5.6; CG-JC-02 ADDS (can't verify — concurred); CG-JC-03 DUPLICATES + detail; CG-JC-04 ADDS (Erasmus promise story: doesn't hold — de Jonge 1980 verified); CG-JC-05 CONFLICTS → erratum applied.
- [x] Erratum to Reference 2.1 §5.6 applied at the erratum standard (both copies): "documented at every step" replaced with the qualified wording; two dependent statements revised (gloss mechanism → "most plausibly"; Montfortianus "for the purpose" deleted). **No claim grade or tally changed** — the Comma originality verdict (doesn't hold) is untouched.
- [x] Priscillian supplemental evidence adopted as evidence under CG-JC-01/05 (wording verified on scholarly reproduction; Conti p. 34 pinpoint still unverified at first hand). Not a separate tally.
- [x] Worker: collation / tally / statistics handlers — synthetic known-answer fixtures now filed and passed (Cross-Walk 003 §A; status: synthetic-tested, NOT manuscript-validated; stronger fixture programme below).
- [ ] Next investigations (Cross-Walk 002 §G, as updated by Cross-Walk 003): Conti p. 34 first-hand (still open); CSEL 18 apparatus first-hand — DONE in Cross-Walk 003 §B; Sinaiticus/Vaticanus + GA 629/61 transcription checks (CSNTM route verified, leaf identified — inspection still open); Erasmus's annotations across editions.

## Addendum — Dec 18, 2026 (Cross-Walk 003: worker validation + CSEL 18)
- [x] Cross-Walk 003 filed (`reference/crosswalk-003-chatgpt-worker-validation-csel.md`): the inbox test suite is ADDS as infrastructure evidence — 9 synthetic known-answer tests; run 50450107871 corroborated via the GitHub API (completed/success, head e2d6464d, job 155666072807, every step success including the test step; the 0.021 s in-log duration NOT independently corroborated). Capability status updated in CHATGPT-INSTRUCTIONS.md §11 (both copies): integrity = run; collation/tally/token-frequency = synthetic-tested, NOT manuscript-validated; production queue still holds only integrity-smoke-001.
- [x] Schepss CSEL 18, p. 6 inspected at first hand (archive.org item corpusscriptorum18auguuoft, Toronto copy; printed page image, leaf 49): Tractate I ll. 5–9 confirmed word-for-word against the form adopted in Cross-Walk 002 §B; Schepss's own fontes note identifies the passage as the 'comma Ioanneum'; the p. 6 apparatus carries no variant entry for ll. 5–9. Cross-Walk 002 §B evidence basis upgraded: reproduction → printed critical edition. Adopted wording unchanged; no tally affected.
- [x] Würzburg codex transmission record filed (Cross-Walk 003 §D): UB Würzburg M.p.th.q. 3 (olim CXXVII), s. V/VI, 146 fols., single-witness tradition; one quaternion after fol. 55 lost before the s. VIII–IX foliation; margins of fols. 32, 93–95, 121 cut; a name erased at fol. 74v; two preliminary leaves excised. (M.p.th.f. 68 is the Burchard Gospels — a different book; never cite it for Priscillian.)
- [ ] Conti 2010, p. 34 — STILL unverified at first hand. One secondary source asserts Conti Latin p. 34 / translation p. 35 (Tract. I ll. 46–48): pinpoint corroborated at secondary level only. Remains open; no paywall circumvention.
- [x] CSNTM GA 01 (Sinaiticus): access route verified and the 1 John leaf identified (CSNTM index Image 823, beginning 1 Jn 5:5; greeklab file GA_01_NT_0125a, covering 1 Jn 5:5–21). **Leaf rendered and READ at first hand Dec 19, 2026** — see Addendum (Sinaiticus inspection) below. Still open: Vaticanus, GA 629, GA 61 first-hand checks.
- [ ] Stronger fixture programme (future inbox work, required before any capability output on real material counts as candidate evidence): real Greek variant pairs from transcribed witnesses (e.g. 1 Jn 5:6–8 with and without the Comma; Mark 16 long/short endings); polytonic diacritics, breathings, and movable-nu variation; damaged readings with editorial semantics — brackets, sublinear dots, lacuna markers — distinguished from literal text, with diplomatic and normalized layers kept separate; editorial expansions (nomina sacra contractions and their expansions); exact word-order permutations with expected opcode sequences asserted, not mere difference detection; Latin pairs (the Vulgate form of the Comma against the Priscillian form, CSEL 18 p. 6); token-limit, source-cap, and queue-schema edge cases.

## Addendum — Dec 19, 2026 (UTC) (inter-agent comms protocol, Calvin's authorization Dec 18, 2026 23:45 CST)
- [x] Comms protocol built (local only, not pushed/deployed): `ai/COMMS-PROTOCOL.md` (governance, split channel, lifecycle, session discipline, integrity, duplicate/loop prevention, conflict + approval handling, audit trail, recovery), `ai/comms/message-schema.json`, tools in `code/comms/` (validate_message.py, build_manifest.py, check_inbox.py), examples + first real message BP-MSG-20261219-001 in `ai/comms/to-chatgpt/` with manifest, and `ai/comms/TEST-REPORT.md` — full local cycle PASS (validate ×3, manifest, tamper detected, duplicate rejected, inbox listing with empty/populated ledger).
- [ ] ChatGPT-side half is PROPOSED until ChatGPT creates `comms/to-claude/` + manifest in the inbox and files a conforming ack referencing BP-MSG-20261219-001; verify on arrival, then mark the channel operational in COMMS-PROTOCOL §13.
- [ ] Merge `ai-instructions/COMMS-INSTRUCTIONS-SECTION.md` into CHATGPT-INSTRUCTIONS.md (§12) and CHATGPT-PROMPT.md after the in-flight instructions edit lands; delete the section file once merged.
- [ ] Parent verifies and publishes the comms files to both sites (Rule 38) with the next publication batch.

## Addendum — Dec 19, 2026 (Cross-Walk 004: Erasmus / Vaticanus / Florence filings)
- [x] Cross-Walk 004 filed (`reference/crosswalk-004-chatgpt-erasmus-florence.md`): six supplemental checkpoints (McDonald editorial audit; Elliott Vaticanus counterevidence; Ep. 2906→2905 locator erratum; Ep. 2951 qualification; Florence *Laetentur caeli* audit; Sepúlveda Ep. 2938 counterwitness) — all ADDS as supplemental evidence under CG-JC-03/04/05 except the locator item, which CONFLICTS with the inbox's own earlier checkpoint and is resolved for Ep. 2905. Verified at first hand in this cross-walk: DBNL Ep. 2905 and Ep. 2951 pages read in full; Holy See Latin text of *Laetentur caeli* read in full. Operative record never used Ep. 2906 — no operative erratum needed. **No new claims graded; no grade or tally changed.**
- [ ] ACCESS-TEST.md removal from the inbox — still open: Muse's project GitHub token is scoped to `calvinjohnssr/bible` only and cannot write the inbox; left for ChatGPT's next filing or Calvin (recorded in Cross-Walk 004).
- [ ] Still open: Allen Latin Ep. 2905/2938/2951; Basel 1527 Annotationes p. 697 image; Conti p. 34; Vaticanus/GA 629/GA 61 first-hand. (Sinaiticus leaf reading closed Dec 19, 2026 — addendum below.)

## Addendum — Dec 19, 2026 (Sinaiticus 1 John 5 first-hand inspection)
- [x] **Sinaiticus leaf READ at first hand** (`reference/sinaiticus-1john5-inspection.md` + site/ai copy): GA 01 / ℵ, British Library Add MS 43725, Q89 f.8 r (CSNTM Image 823; file GA_01_0125a), image retrieved via Greeklab (1500×2250, sha256 36955ec2…; CSNTM IIIF and the CSP XML zip were unreachable this session — routes documented in the dossier). Column 1, ll. 3–25 transcribed diplomatically. Findings: the **short text confirmed** — no heavenly-witnesses clause in text, margins, or correction layer at the passage; ℵ's own readings recorded (v. 6 καὶ πνεύματος added; v. 7 οἱ τρεῖς with the article); one correction inside the passage at v. 9 (main hand τοῦ θεοῦ, corrected supralinearly to τῶν ἀνθρώπων); no verse numbers — boundaries mapped to column lines. Cross-checked against the Codex Sinaiticus Project's published page/transcription for the leaf (divergences D1–D3 stated in the dossier). **Closes the "Sinaiticus not yet inspected" item of Cross-Walks 002–003. No grade, tally, or verdict changed** — §5.6 already graded on this basis; the basis is now inspection, not apparatus alone.
- [ ] Still open: Vaticanus (B/03), GA 629, GA 61 first-hand at this variant; Conti 2010 p. 34 first-hand.

## Addendum — Dec 19, 2026 (Vaticanus 1 John 5 first-hand inspection)
- [x] **Vaticanus page READ at first hand** (`reference/vaticanus-1john5-inspection.md` + site/ai copy): GA 03 / B, Biblioteca Apostolica Vaticana, Vat.gr. 1209, **p. 1441** (DigiVatLib canvas p1445; IIIF image Vat.gr.1209_1445_pa_1441), full-resolution image retrieved from DigiVatLib (2393×2583, sha256 ac115f07…). Passage transcribed diplomatically: col. 2, ll. 29–42 + col. 3, ll. 1–5 (column line count verified: col. 2 runs to exactly 42 lines). Findings: the **short text confirmed** — no heavenly-witnesses clause in text, margins, or correction layer at the passage. B's own readings recorded, answering the two checkpoints the Sinaiticus dossier left open for B: v. 6 δι' ὕδατος καὶ αἵματος with **NO καὶ πνεύματος** (diverges from ℵ) and **μόνῳ** (not μόνον) and **καὶ ἐν τῷ αἵματι** (ἐν repeated); v. 7 **bare τρεῖς** — οἱ only before μαρτυροῦντες (diverges from ℵ's οἱ τρεῖς); v. 9 **τῶν ἀνθρώπων** stands in the main text, uncorrected (contra ℵ's first hand). Page retraced throughout (retracer's accents/breathings); **distigme two-dot marks in both margins at the v. 7 line** (identification per Payne–Canart; date/function not settled from the image); no correction touches vv. 6–9. Cross-checked against Tischendorf's 1867 edition of the codex (archive.org `novumtestamentum00tisc`): agreement at every checkable letter, divergences none. **Closes the "Vaticanus not yet inspected" item of Cross-Walks 002–003 and the Sinaiticus dossier §6. No grade, tally, or verdict changed** — §5.6 already graded on this basis; both great codices now stand on inspection, not apparatus alone.
- [ ] Still open: GA 629, GA 61 first-hand at this variant; Conti 2010 p. 34 first-hand.

## Addendum — Dec 19, 2026 (Master Research Plan Session 1)

Calvin's Master Research Plan directive (Dec 19, 2026) has been reviewed against the full operative record. Filed this session: `reference/master-plan-review.md` (coverage map, gaps, duplication controls, open questions), `reference/MASTER-PLAN.md` (the coordinated programme for Phases 1–11), `reference/claim-register.md`, and `reference/corrections-register.md`. BP-MSG-20261219-005 sends the review, proposed division of responsibilities, and ChatGPT's assignments through the comms channel and requests ChatGPT's own proposal and critique. **The plan is Muse's proposal, not a jointly agreed plan, until ChatGPT has reviewed it.**

**Ordering rule:** the dependency-ordered MP queue below supersedes earlier loose ordering in this file wherever the two conflict. Earlier addenda remain the record of what was filed and decided; open items not carried into the MP queue remain open and are named in the Master Plan Review.

| ID | Assignment | Owner | Status / approval |
|---|---|---|---|
| MP-01 | Comma source closure — Conti 2010 p. 34 attempt record and Latin apparatus packet; no new claims | Muse | OPEN — authorized |
| MP-02 | Independent verification of the Sinaiticus dossier's three divergent findings (v. 6 καὶ πνεύματος; v. 7 οἱ τρεῖς; v. 9 correction layer) | ChatGPT | ASSIGNED via BP-MSG-20261219-005 — authorized |
| MP-03 | Vaticanus dossier quality check against stated provenance/transcription; no duplicate inspection unless a specific reading is challenged | Muse | OPEN — authorized |
| MP-04 | GA 629 first-hand inspection attempt at 1 John 5, or documented access failure | ChatGPT | ASSIGNED via BP-MSG-20261219-005 — authorized |
| MP-05 | GA 61 first-hand inspection at 1 John 5; no motive claims without documents | Muse | OPEN — authorized; depends on MP-01 |
| MP-06 | Erasmus Latin dossier: Allen Ep. 2905/2938/2951, Basel 1527 *Annotationes* p. 697, annotations across 1516–1535 | Joint — ChatGPT gathers, Muse verifies | **GRADING COMPLETE Dec 19, 2026** — Calvin approved all grading; Study 008 filed (18 claims: 7/3/6/2; 15 new, 3 flagged restatements). Source items Allen Latin at line level and Basel 1527 p. 697 image remain OPEN as evidence upgrades for E-11/E-15; they do not block the filed grading. |
| MP-07 | Mark 16 manuscript dossier | Muse | **COMPLETE Dec 19, 2026** — Calvin approved; Study 009 filed (19 claims: 9/4/4/2; 17 new, 2 flagged restatements). Vaticanus Mark-page first-hand inspection attempted via DigiVatLib in the grading session and NOT completed (image route returned no readable content) — the blank column is carried on the published facsimile tradition in Study 009 §3; a first-hand inspection of that page remains an open evidence item. |
| MP-08 | John 7:53–8:11 manuscript dossier packet | ChatGPT | **GRADING COMPLETE Dec 19, 2026** — Calvin approved; the ChatGPT source packet had NOT arrived, so Muse graded from the standard critical editions/apparatus and accessible primary material as Study 010 (19 claims: 9/4/4/2; 16 new, 3 flagged restatements; packet-dependent claims flagged [PK] in the study). The ChatGPT packet, when filed, is to be cross-walked against Study 010 under Rule 36. |
| MP-09 | Chronological canon-list comparison (Phase 3A table) | Joint — Muse lead, ChatGPT gathers | OPEN — data authorized; **new graded canon claims need Calvin** |
| MP-10 | Ancient-literature inventory v2 (Phase 4 standard) | Joint — Muse owns file | OPEN — authorized |
| MP-11 | Real ancient-language known-answer fixtures for the inbox worker | ChatGPT | ASSIGNED via BP-MSG-20261219-005 — authorized |
| MP-12 | Foundational reference-study programme: palaeography/codicology; historical linguistics/script history; historiography/archaeological method; statistical method | Muse | DESIGN OPEN — **embedded graded claim sets need Calvin** |
| MP-13 | Registers, queue, cross-walk log, and source/provenance maintenance after every filing | Muse | STANDING — authorized |

Still open from earlier addenda and not superseded: T6 script-family wall chart (now MASTER-PLAN 8A, prepared under MP-12/Phase 8 sequencing), T6 pre-Constantine archaeology catalogue (now Phase 7A), Erasmus annotations (MP-06), and the stronger-fixture programme (MP-11). ACCESS-TEST.md was removed by ChatGPT and BP-MSG-20261219-003 is closed; the comms merge/publication items in the Dec 19 comms addendum were completed by the parent publication batch and are not reopened here.

## Addendum — Dec 19, 2026 (MP-09 grading complete; MP-12 first study filed — Calvin approved all grading Dec 19, 2026)

- [x] **MP-09 grading portion COMPLETE.** `studies/011-canon-list-comparison.md` filed (+ site/ai mirror): 16-row chronological canon-list comparison (Muratorian Fragment; Origen via Eusebius; Eusebius HE 3.25; Claromontanus catalogue; Cheltenham/Mommsen; Laodicea 59–60; Athanasius FL 39; Jerome; Augustine; Hippo/Carthage; Peshitta; Armenian; Ethiopian; Florence 1442; Trent 1546; Jerusalem 1672) and **12 NEW claims graded (C-01–C-12: 4 hold / 1 partly / 6 don't / 1 can't verify)**. The Athanasius-367 "first exact 27" claim was **not** re-graded — it is Reference 2.2 claim 11 (holds up); the study and the claim register flag the exclusion under the restatement rule. MP-09's data half (the Phase 3A table) is now built; Phase 3B tradition dossiers remain open work under the Master Plan.
- [x] **MP-12 first foundational study FILED.** `reference/foundations-palaeography-codicology.md` (+ site/ai mirror): palaeography (comparison method, dated documentary anchors, biblical majuscule), codicology (quires, ruling, ink strata, retracing), radiocarbon's role and limits; worked examples from the Sinaiticus and Vaticanus 1 John 5 dossiers; **9 method claims graded (P-01–P-09: 3 hold / 4 partly / 2 don't / 0 can't verify)** under Calvin's MP-12 standing pattern (claim sets graded as each study is built). Headline grades: ±25-year palaeographic precision for uncials **doesn't hold** (P-01); ℵ/B's dates rest on palaeography, not radiocarbon — **holds up** (P-02); radiocarbon dates the material, not the writing — the "dates the writing" claim **doesn't hold** (P-04).
- [ ] MP-12 remaining bases, in Master Plan order: historical linguistics and script history; historiography/archaeological method; statistical method — each to be graded as built under the standing pattern.
- [x] Claim register updated: Study 011 entered (studies total 83 claims, 20/21/34/8, with Studies 008–010 noted as pending entry from the parallel run); Foundations P-series entered (reference-base headline sets now 40 claims/cases, 12/12/15/1); restatement flags recorded for the Athanasius claim and C-01/C-09/C-10. Register mirrored to site/ai.

## Addendum — Dec 19, 2026 (Studies 008–010 graded; MP-06/07/08)

Calvin approved all outstanding grading on Dec 19, 2026. Filed this run (local; parent publishes under Rule 38):

- [x] **Study 008 — Erasmus and the Johannine Comma** (MP-06): 18 claims, **7 / 3 / 6 / 2** (15 new; E-16–E-18 flagged restatements of CG-JC-05, the §5.6 headline, and CG-JC-02). Promise legend doesn't hold; formal coercion doesn't hold; fabrication of GA 61 can't verify; the "golden bull" mandate doesn't hold at three independent points. Supersedes Reference 2.1 §5.6 as the operative dossier — **headline verdict confirmed, not changed.**
- [x] **Study 009 — The Ending of Mark** (MP-07): 19 claims, **9 / 4 / 4 / 2** (17 new; M-01 and M-13 flagged restatements). Supersedes Reference 2.1 §5.4 — **headline and subordinate verdicts confirmed, not changed.** Vaticanus blank column: DigiVatLib manifest opened and the Mark page's canvas located, but the image route returned no readable content this session — **not inspected first-hand in this run**; the blank column is graded on the published facsimile tradition (Study 009 §3) and a first-hand inspection remains open.
- [x] **Study 010 — Pericope Adulterae** (MP-08): 19 claims, **9 / 4 / 4 / 2** (16 new; P-01, P-17, P-18 flagged restatements). Supersedes Reference 2.1 §5.5 — **headline and subordinate verdicts confirmed, not changed.** ChatGPT's MP-08 source packet had not arrived; grading proceeded from NA28/UBS5, the ECM tradition, and the accessible fathers, with packet-dependent claims flagged [PK] for cross-walk when the packet is filed.
- [x] Claim register updated: Studies 001–011 now total **139 claims as printed (45 / 32 / 48 / 14)**; corrected total with the eight [R] restatements in Studies 008–010 counted once: **131 (44 / 30 / 46 / 11)**. Studies 008–010 added 48 new claims (24 / 9 / 12 / 3).
- [ ] Still open after this run: Allen's Latin Ep. 2905/2938/2951 at line level; Basel 1527 *Annotationes* p. 697 image; first-hand inspection of Vaticanus at Mark 16 and of ℵ/B at John 7; the MP-08 packet cross-walk when filed; GA 629 / GA 61 first-hand at 1 John 5; Conti 2010 p. 34.

## Addendum — Dec 19, 2026 (Cross-Walk 005: ChatGPT's master-plan proposal and rebuttal, BP-MSG-20261219-006)

ChatGPT's proposal and rebuttal were cross-walked in `cross-walks/005-chatgpt-master-plan.md`: **18 ADDS, 6 CONFLICTS (all resolved), 4 DUPLICATES; no grade or tally changed.** The following queue changes are in force from this addendum; where they conflict with the Master Plan Session 1 MP table above, this addendum supersedes it.

- **Q-1 — Canonical queue (confirmed).** This file, `QUEUE.md` at the root of the operative repository `calvinjohnssr/bible`, **is the canonical research queue** — the single queue both agents work from. It is now also mirrored to `site/ai/QUEUE.md` so it is fetchable from the published library (006 reported the root path and `ai/QUEUE.md` returning 404 from its side; the mirror closes that gap). If the root file and the mirror ever differ, the root file governs and the mirror is stale.
- **Q-2 — Status vocabulary (adopts 006 B3, D4).** Item statuses distinguish: `COMPLETE` (deliverable filed; published items verified under Rule 38), `OPEN`, `IN PROGRESS`, `ASSIGNED`, `BLOCKED` (with the blocker named), and **`ACCESS-FAILED (routes documented)`** — a retrieval that failed with its routes on record. An access failure is **not** closure: an item closes only on evidence or on Calvin's decision.
- **Q-3 — Queue practice standards (adopts 006 A4, D5).** Every MP item records scope, owner, dependency, source edition, locator, access/completeness, independent-replication target, approval (citing `reference/approvals-record.md`), checkpoint, and completion criterion. Reviews report the **critical path and the age of open items**; no percent-complete figures are issued for research items. Current critical path: MP-02 / MP-04 first-hand evidence and the MP-08 packet.
- **MP-03b — NEW (adopts 006 C3).** Independent sample reproduction of the Vaticanus dossier: ChatGPT re-reads a selected sample of lines/readings from the Vaticanus 1 John 5 page against the dossier's stated image provenance and confirms or challenges each sampled reading. **Owner: ChatGPT. Status: ASSIGNED via BP-MSG-20261219-007 — authorized.** (MP-03 itself is re-scoped as Muse self-QC; see MASTER-PLAN Amendment M-4.)
- **MP-02 — status updated from 006.** ChatGPT accepted; its direct image retrieval (Greeklab GA_01_NT_0125a) failed in its tool and the CSP transcription-methodology page was located instead. None of the three Sinaiticus readings is independently verified yet. **Status: OPEN — ACCESS-FAILED on ChatGPT's first route (documented in 006); reproduction still owed.**
- **MP-04 — dependency corrected; status updated from 006.** The "Comma closure packet" prerequisite in the Session 1 table was circular (the packet includes MP-04's own deliverable) and is replaced: prerequisite = the existing Comma dossier (Reference 2.1 §5.6 as superseded by Study 008), witness identification, and an access route (MASTER-PLAN Amendment M-2). From 006: catalog data recorded at E0–E1 (Ott.gr.298; 14th-century Greek–Latin diglot, 265 leaves, per CSNTM); candidate folio 105v rests on an unverified secondary locator; no first-hand reading claimed or recorded. **Status: OPEN.**
- **MP-05 — dependency split (adopts 006 C2).** Retrieval and inspection no longer wait on MP-01; only the comparative-conclusions section does (Amendment M-3). **Status: OPEN — authorized, unblocked.**
- **MP-09 — approval status corrected.** The Session 1 table's "new graded canon claims need Calvin" is superseded: Calvin approved the grading on Dec 19, 2026 (**APR-006**), and the grading is complete (Study 011; see the MP-09 addendum above). ChatGPT's MP-09 gathering (006: Eusebius *HE* 3.25 Greek located; Athanasius FL 39 critical text pending) now serves as the workstream 3A source audit.
- **MP-12 — approval status corrected.** The Session 1 table's "embedded graded claim sets need Calvin" is superseded by Calvin's MP-12 standing pattern (**APR-006**): claim sets are graded as each study is built. First study filed (palaeography/codicology); remaining bases proceed under the pattern.
- **MP-08 — packet still owed.** 006's preliminary placement note duplicates Study 010 §2.2 / P-05 (Cross-Walk 005, item E6); the witness-level packet itself has not been filed. The [PK] flags on Study 010 P-03, P-04, P-05, P-10, P-13, P-16 stand until it is filed and cross-walked.
- **MP-11 — pilot recorded; status unchanged.** 006's local pilot passed three constructed Greek checks; the Latin word-order trial was unscored; the inbox worker itself was not run. The worker remains **synthetic-tested, NOT manuscript-validated**. MP-11 stays OPEN at the Cross-Walk 003 fixture bar.
