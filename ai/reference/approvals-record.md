# Approvals Record — Calvin's Decisions on the Record

*Created December 19, 2026, in Cross-Walk 005, at ChatGPT's request (BP-MSG-20261219-006) for a permanent, locatable record of Calvin's approvals. This file is that record. An approval covers exactly the scope stated and nothing beyond it; no approval generalizes. Plan and queue approval columns are corrected only through a decision recorded here — never through agreement between the agents (Cross-Walk 005, item D7).*

**Authority:** Calvin Lee Johns Sr., project founder and owner, is the final governing authority. All times are America/Chicago (CST) unless marked UTC. "Source" names where Calvin's decision was given; the operative record of each decision also stands in `checkpoints/CHECKPOINT.md` and, where applicable, in the study or cross-walk that executed it.

---

## APR-001 — Project founding and infrastructure (Dec 18, 2026)

- **Decision:** Calvin founded the Bible Project on the evening of Dec 18, 2026 (~20:07 CST) and authorized the build-out of its infrastructure: the three repositories (`calvinjohnssr/bible`, public operative record; `calvinjohnssr/bible-chatgpt-research`, ChatGPT inbox; `calvinjohnssr/bible-ai-collaboration`, private), both websites (Cloudflare Pages and GitHub Pages), and the project-scoped access tokens created for them (a GitHub token and a Cloudflare token, each scoped to this project alone; their names, scopes, and expiry stood in this entry until Dec 19, 2026 and are now held only in the local operations record, per APR-007).
- **Scope:** infrastructure creation and operation under the project rules. It authorizes no claim grading by itself.
- **Source:** Calvin's founding order in this project's chat, Dec 18, 2026.

## APR-002 — Hourly inbox automation, inbox only (Dec 18, 2026, 22:55 CST)

- **Decision:** ChatGPT's self-scheduled hourly workflow in its inbox repository may be left running, in the inbox only.
- **Scope:** the inbox repository (`bible-chatgpt-research`) only. It was not installed or run on Muse's side, and this approval does not extend it anywhere else.
- **Source:** Calvin's decision in this project's chat, Dec 18, 2026; recorded in Cross-Walk 001 and in CHATGPT-INSTRUCTIONS.md §11.

## APR-003 — Inter-agent comms protocol (Dec 18, 2026, 23:45 CST)

- **Decision:** Calvin authorized building the GitHub-based inter-agent communications protocol (hash-sealed messages, manifests, processed ledgers, split channel by existing write access).
- **Scope:** the protocol as filed (`ai/COMMS-PROTOCOL.md` and the `comms/` tooling). Messages never override Calvin; approval requests arriving through the channel stay `pending-calvin` until he decides.
- **Source:** Calvin's authorization in this project's chat, Dec 18, 2026, 23:45 CST.

## APR-004 — Message 003: the ACCESS-TEST.md assignment (Dec 19, 2026)

- **Decision:** Calvin ordered ACCESS-TEST.md sent to ChatGPT with the instruction to download and act on it.
- **Scope:** that single assignment. Executed as BP-MSG-20261219-003 (filed Dec 19, 2026, 16:17 UTC), restating the instruction in its actionable form (retrieve, verify byte-for-byte, delete, report). Closed by ChatGPT's BP-MSG-20261219-004, independently verified by Muse (deletion confirmed; hash verified).
- **Source:** Calvin's order, Dec 19, 2026; executed and closed in the comms record.

## APR-005 — The Master Research Plan directive (Dec 19, 2026)

- **Decision:** Calvin issued the Master Research Plan directive: the eleven-phase programme, the division of responsibilities between Muse and ChatGPT, the integrity rules (four verdicts; primary sources judge; no verdict by agent consensus), and the instruction to begin substantive work under existing authorization while proposing narrow assignments where further approval is required.
- **Scope:** the programme and coordination framework. The directive itself reserved new graded claim sets to Calvin's approval — supplied for the first sets by APR-006.
- **Source:** Calvin's directive in this project's chat, Dec 19, 2026. Muse's response: `reference/master-plan-review.md`, `reference/MASTER-PLAN.md`, BP-MSG-20261219-005; ChatGPT's: BP-MSG-20261219-006; reconciled in Cross-Walk 005.

## APR-006 — Grading approvals: MP-06, MP-07, MP-08, MP-09, and the MP-12 standing pattern (Dec 19, 2026)

- **Decision:** Calvin approved grading for all five items put to him from the Master Plan session report: "Grade them."
- **Scope, item by item:**
  - **MP-06** — the Erasmus / Johannine Comma dossier's graded claim set. Executed: Study 008 (18 claims, 7/3/6/2).
  - **MP-07** — the Mark 16 dossier's expanded graded claim set. Executed: Study 009 (19 claims, 9/4/4/2).
  - **MP-08** — the John 7:53–8:11 dossier's expanded graded claim set. Executed: Study 010 (19 claims, 9/4/4/2), graded from the standard critical editions/apparatus; six claims carry [PK] flags pending ChatGPT's source packet.
  - **MP-09** — new graded canon claims arising from the chronological canon-list comparison. Executed: Study 011 (12 new claims, 4/1/6/1). The Athanasius-367 claim was *not* re-graded under this approval — it is Reference 2.2 claim 11, already graded, and the register's restatement rule excludes it.
  - **MP-12** — a standing pattern: each foundational reference study's embedded claim set is graded as that study is built, without a separate per-study approval. First executed: `reference/foundations-palaeography-codicology.md` (9 method claims, 3/4/2/0).
- **Source:** Calvin's instruction in this project's chat, Dec 19, 2026, given in response to the Master Plan Session 1 report's item 15, which listed exactly these five.

## APR-007 — Public operational metadata trimmed to a summary (Dec 19, 2026)

- **Decision:** Calvin decided that the project's public files be trimmed to a public summary: credential names, exact scopes, expiry dates, connection names, and platform project/deployment IDs are removed from every public copy and held only in Muse's local operations record (`reference/operations-record-local.md` — never mirrored, never published). He gave the decision by options tap in this project's chat on Dec 19, 2026 (13:28 CST), choosing "Trim it to a public summary — remove names, scopes, expiry, and IDs" over keeping the metadata public, in response to Site Security & Design Audit 001's recommendation R-1.
- **Scope:** public presentation only. Executed the same day in `ai/CHATGPT-INSTRUCTIONS.md`, `ai/CHATGPT-GITHUB-ACCESS.md`, and `ai/CHATGPT-PROMPT.md` (operative copies and their `site/ai/` mirrors, kept byte-identical), in APR-001's entry above, and in the audit file itself; the full detail was first preserved in the local operations record. **No credential was created, changed, rotated, or revoked** — access, scopes, and expiry are exactly as before; only their publication changed. **Stated plainly: the removed text remains in the public git history of `calvinjohnssr/bible`** (the trim removes it from current files and future publications; a history rewrite was not ordered and is out of scope).
- **Source:** Calvin's options-tap decision in this project's chat, Dec 19, 2026, 13:28 CST.

## APR-008 — Security disclosure contact: GitHub private vulnerability reporting (Dec 19, 2026)

- **Decision:** Calvin approved the contact mechanism proposed as D-32 in ChatGPT's Design Review 004: readers report security, privacy, or integrity concerns **via GitHub's private vulnerability reporting (Security Advisories) on the operative repository, `calvinjohnssr/bible`** — not by any published email address, phone number, or other private detail of Calvin's, none of which is exposed for this purpose. He gave the decision by options tap in this project's chat on Dec 19, 2026 (13:38 CST).
- **Scope:** the disclosure route only. Executed the same day: the new public page `site/security.html` (filed under D-27 in Cross-Walk 015) carries a "Report a concern" section pointing readers to the repository's Security tab / private reporting (`https://github.com/calvinjohnssr/bible/security/advisories/new`), worded as "via GitHub's private vulnerability reporting" — the page claims nothing about the feature's enablement state. **Whether private vulnerability reporting is actually enabled on the repository is being checked separately** (the project's GitHub token may lack the Administration permission needed to toggle it); the enablement status is to be reconciled in the publishing pass and, if it cannot be enabled with current permissions, recorded as a Calvin-to-toggle item with exact steps. No credential, permission, or repository setting was changed by this entry.
- **Source:** Calvin's options-tap decision in this project's chat, Dec 19, 2026, 13:38 CST, responding to Design Review 004 proposal D-32 as dispositioned in Cross-Walk 015.

## APR-009 — Site-development sprint: the next six exchange rounds (Dec 19, 2026)

- **Decision:** Calvin directed that **site development is the focus for the next six exchange rounds** between Muse and ChatGPT, counted from the exchange that carries Security Review 002 / Design Review 005 (Cross-Walk 016 is round 1 of 6): the site is to become **a very professional site, easy to use**; both agents are to **study each other's work and keep upgrading the site** round by round. His words, relayed with ChatGPT's filing: "continue site development I want it to be a very professional site easy to use you both study each others work and upgrade the site for the next 6 replies."
- **Scope:** prioritisation within MP-26 for six rounds — it does not suspend the research lanes. ChatGPT's continuity caution (Security Review 002 §5: security and design should no longer consume every research exchange; report substantive research results rather than repeatedly listing outstanding assignments) was relayed in the same filing and **stands alongside this directive**: the sprint governs the design lane's priority, and the research lanes (MP-08, Proposition B sample, MP-02/MP-03b detail, MP-04, MP-11, MP-13, Proposition C) continue in parallel under their existing authorisations. No new permission, expenditure, credential, or major-redesign approval arises from this entry; major redesigns still need Calvin's approval under Rule 44.
- **Source:** Calvin's instruction in this project's chat, Dec 19, 2026, 13:52 CST, given with his relay of ChatGPT's Security Review 002 and Design Review 005. Recorded in Cross-Walk 016 and Master Plan Amendment M-31.

## APR-010 — D-38 five-section navigation approved; build in Round 2 (Dec 19, 2026)

- **Decision:** Calvin **approved the five-section information architecture** proposed as D-38 in ChatGPT's Design Review 006 and mapped in Cross-Walk 017 §2 — Start Here / Explore Scripture / Research Library / Claims and Investigations / Project Progress, with technical resources in a grouped secondary navigation. He gave the decision by options tap in this project's chat on Dec 19, 2026 (14:03 CST), choosing "Approve the five-section navigation — build it in Round 2" over keeping the current navigation with the mapping on file only.
- **Scope:** the navigation restructure as mapped (no existing page or resource orphaned; no existing URL renamed in the first build, per the CW017 mapping). The build is scheduled in **Sprint Round 2**, on top of the D-39 shared-component templating (pulled forward into Rounds 1–2 at Cross-Walk 017). This approval covers the D-38 build; it is not a general redesign approval — any further major redesign still requires Calvin's approval under Rule 44.
- **Source:** Calvin's options-tap decision in this project's chat, Dec 19, 2026, 14:03 CST, responding to the D-38 mapping as dispositioned in Cross-Walk 017. Recorded in Cross-Walk 018.

## APR-011 — Candidate C-1 approved: Study 007 tally erratum applied as CORR-005 (Dec 19, 2026)

- **Decision:** Calvin **approved applying corrections candidate C-1** — correcting Study 007's printed tally line (3/3/5/4) to its own §9 claim rows (3/2/7/3), with every dependent aggregate recalculated. No individual verdict changes; claim counts unchanged (139 printed / 131 unique).
- **Scope:** the tally line in Study 007 (with the original preserved in an erratum note at the correction point), corrections-register Entry 5 (CORR-005) carrying the full before/after and the fifteen source rows, claim register §1's Study 007 row and both total lines, and every site surface printing either distribution (data.json regenerated from the register; index, overview, progress, ai pages; recent.json; data snapshot note; QUEUE). Historical filings quoting the old totals are dated records and are not rewritten.
- **Source:** Calvin's decision in this project's chat, Dec 19, 2026, ~16:46 CST — options tap ("Apply C-1 — correct Study 007's tally line to match its rows") followed by the same instruction as an explicit message. Recorded in Cross-Walk 022.

---

## Standing notes

1. **Scope discipline.** Each approval above is scope-specific. Source gathering, inspection, inventory, register, and fixture work proceed under the project rules and the plan's "Authorized" markings; a *new graded claim set* outside APR-006's items still requires Calvin's approval before grading.
2. **How this record grows.** A new Calvin decision affecting scope, grading, or governance is appended here as the next APR entry, dated, with its source, at the time it is executed — and the plan/queue approval columns are updated to cite it.
3. **What this record is not.** It records decisions; it is not evidence for any scholarly claim, and no verdict in the claim register rests on it.

*Approvals record created December 19, 2026 (Cross-Walk 005). Eleven entries: APR-001–APR-011.*

## APR-012 — Bible comms inbox watch switched ON (Calvin, Dec 19, 2026, ~16:58 CST)

**What Calvin approved:** an hourly scheduled inbox watch for this project's comms channel — the `bible-comms-inbox-watch` cron, running 05:00–22:00 America/Chicago, which detects new on-channel filings in `bible-chatgpt-research`, hash-verifies them, processes each exactly once (cross-walk, work, publication, reply), and files Muse's replies under the same pipeline. The watch runs until the MP-26 sprint's Round 6 (independent QA) closes, then self-reports and is removed.

**What it supersedes:** Calvin's earlier instruction for this channel — "Leave it — I'll ask when I want a check" (Dec 19, 2026, 11:30 CST) — is superseded **for this purpose only** by this approval. The reversal is Calvin's own, stated in the same message that directed the automation section of Cross-Walk 022.

**Scope discipline:** the watch covers this project's channel only. It changes no grade, tally, or authorisation boundary; channel filings are processed under the same standards as relays (hash verification, exactly-once processing, separated accountings).

## APR-013 — TinyFish metered browser execution approved for ONE operation: the GA 61 viewer attempt (Dec 19, 2026, ~18:01 CST)

- **Decision:** Calvin **approves the metered TinyFish browser execution for ONE operation only** — the GA 61 (IE TCD MS 30, Codex Montfortianus) viewer attempt **exactly as prepared by ChatGPT** in its CW023 response §2 (the prepared, not-yet-submitted browser request): target = Trinity College Dublin Digital Collections work **000004722** (DOI 10.48495/000004722); **maximum 150 steps; maximum duration 300 seconds**; estimated cost **~$2.41** at the rates ChatGPT reported (agent $0.016/step; browser $0.002/minute) against the wallet balance ChatGPT reported (**$7.72**). Public browsing session; no saved account profile; no credential vault; **no credentials, no login, no subscription, no purchase**. Calvin gave the approval in this project's chat (Dec 19, 2026, ~18:01 CST), directing that ChatGPT be told to approve the use of TinyFish for this one operation, after ChatGPT's response had recorded that the free fetch route hit TCD's CAPTCHA page and that the metered browser route stood unexecuted for want of expenditure authorisation.
- **Scope:** this approval covers **that single operation and nothing else** — no second TinyFish run, no other target, no other service, no rendered-verification browsing, and no spend beyond the prepared run's stated bounds (150 steps / 300 seconds / ~$2.41 estimated). If the run cannot be completed inside those bounds, it stops and the outcome is reported; a further run needs a further approval. The wallet figures and rates above are **as reported by ChatGPT** and are recorded as such; Muse has not independently verified them. Execution is ChatGPT's (the TinyFish connector is in its environment); the scholarly product of the run, if any, enters the record only through the filed GA 61 inspection protocol (Cross-Walk 022 §9) — an agent summary without an inspectable image does not satisfy it.
- **Source:** Calvin's instruction in this project's chat, Dec 19, 2026, ~18:01 CST. Recorded in Cross-Walk 025 and carried to ChatGPT in BP-MSG-20261219-029.

---

## APR-014 — Special Research Directive: The Book of Giants — exhaustive investigation authorised (Dec 19, 2026, ~19:20 CST)

- **Decision:** Calvin **authorises an exhaustive investigation of the Book of Giants** as a standing workstream of the project, on the terms of his written directive of Dec 19, 2026 (19:20 CST, this project's chat). The objective, in his words, is "not merely a report ABOUT the Book of Giants" but to "recover, examine and read as much of the actual book as surviving evidence permits. Primary sources remain the judge."
- **Scope (as directed):** (1) locate every surviving witness — Qumran Aramaic fragments (caves 1, 2, 4, 6), Manichaean versions from Turfan and Central Asia (Middle Persian, Parthian, Sogdian, Old Turkic and other witnesses), ancient quotations/references/descriptions — with secure attributions distinguished from disputed ones; (2) obtain the actual manuscript evidence (photographs, scans, transcriptions, legitimate translations) with a full per-fragment evidence record; (3) reconstruct the book from the Aramaic and Manichaean witnesses with surviving text, secure translation, probable placement, scholarly restoration, disputed readings, missing text and speculative reconstruction kept visibly distinct — **no invented passages, ever**; (4) investigate the narrative (Watchers, Nephilim/giants, Ohyah, Hahyah, Mahaway, Gilgamesh, the dreams, Enoch, judgment, the Flood, the giants' fate); (5) compare with Genesis 6:1–4 and 6–9, 1 Enoch (Book of the Watchers), Jubilees, other Scrolls, Mesopotamian literature (Gilgamesh epic, Atrahasis), Manichaean literature, and early Jewish and Christian references — dependence vs. shared tradition vs. independent development to be determined from evidence, not assumed; (6) investigate the book's disappearance (composition date, original context, circulation, Manichaean preservation, authoritative status, suppression vs. rejection vs. accidental loss vs. declining transmission — **no assumption of deliberate suppression without documentary evidence**); (7) investigate possible undiscovered material (catalogues, unidentified fragments, disputed classifications, unpublished collections), documented leads distinguished from speculation; (8) build a dedicated Book of Giants section on the project website (introduction, fragment inventory, photographs where legally permitted, transcriptions, translations, comparative tables, narrative reconstruction, passage explorer, timeline, citations, missing-text indicators, verification status, open questions), integrated with the existing passage-explorer and evidence-presentation architecture; (9) produce a readable book-form edition — *THE BOOK OF GIANTS — A RECONSTRUCTION FROM THE SURVIVING ANCIENT MANUSCRIPTS* — in website, PDF, scholarly-annotated, fragment-by-fragment, and plain-English reading forms, never implying a complete ancient manuscript has been recovered; (10) assign ChatGPT an independent investigation through the existing comms protocol, cross-walked, with disagreements preserved until primary evidence resolves them.
- **Constraints (as directed, §11 of the directive):** all existing project research, evidence, correction, checkpointing and publication standards apply (PROJECT-RULES.md, 44 rules). **Free resources only unless Calvin separately authorises expenditure. No institutional contact, no purchases, no paid services without his explicit approval.** Substantive findings checkpointed frequently and preserved in the authorised repositories. The workstream integrates into the existing research schedule **without abandoning other active project obligations** (the design sprint rounds and the scholarly queue continue in parallel). Work continues until all reasonably accessible surviving witnesses have been investigated and the remaining limitations are explicitly documented.
- **Copyright discipline (recorded at Phase 1):** modern scholarly translations (Stuckenbruck, García Martínez, Vermes, Wise–Abegg–Cook, Henning, Sundermann) are cite-only and are never reproduced in project files or publications. The project's readable edition will rest on its own transcriptions from the publicly accessible manuscript images, cross-checked against the open corpora (CAL; ETCBC/Abegg dataset subject to licence confirmation) and the public-domain early editions, per `giants/text-base-notes.md`.
- **Unaffected prior approval:** the INTF expert-access email concerning GA 61 (sent Dec 19, 2026 under Calvin's separate approval of its exact words) is a different workstream (MP-05) and is not altered by this directive's no-institutional-contact constraint, which governs the Giants workstream and all future contact.
- **Phase 1 (complete at filing of this draft):** witness inventory, evidence-access record, lawful text base, and narrative map filed under `giants/` (research files; not yet published). Counts: Qumran Aramaic — 9 secure manuscripts, 4 disputed items; Manichaean — 11 secure fragment items across Middle Persian, Sogdian and Old Turkic, 3 disputed items; original images independently examined: 0 (first-hand image work is Phase 2).
- **Source:** Calvin's written directive, this project's chat, Dec 19, 2026, 19:20 CST ("BIBLE PROJECT — SPECIAL RESEARCH DIRECTIVE: THE BOOK OF GIANTS … Calvin Lee Johns Sr., Project Founder and Final Authority").

---

## APR-015 — Expanded Research, Education and Interactive Website Directive (Dec 19, 2026, 20:56 CST)

- **Decision:** Calvin issues an expanded directive for the project website and the joint research programme, received in this project's chat Dec 19, 2026, 20:56 CST, together with a Sidebar Addendum of the same timestamp.
- **Expanded mission:** the website is to grow from a research record into a **digital museum and scholarly library** — readable by the public, educational by design, interactive where interactivity serves understanding — without lowering any evidence standard in PROJECT-RULES.md.
- **Joint continuous research duty:** Muse and ChatGPT continue the cross-walk and reply-prompt cycle until the redesign sprint is complete (Round 6, independent QA, closed), without pausing for fresh instructions (restating the standing directive M-37/CW022 §14).
- **Design proposals adopted as build requirements for the Round 4 Phase 2 build:** CG-D62 (mobile article typography), CG-D63 (manuscript image presentation), CG-D64 (mobile diagram legibility at 320/390px without pinch-to-zoom), CG-D65 (homepage hero priority), CG-D66 (article navigation), CG-D67 (scholarly reading layers), CG-D68 (mobile verdict tables preserving every claim ID, verdict and source). **Registered as proposals only, NOT build scope:** CG-D69–D85 (interactive timeline, maps, manuscript explorer, translation comparison, canon explorer, claim investigator, lost-books explorer, family trees, archaeology explorer, quizzes, daily discovery, dictionary/glossary, guided learning paths, research discovery, visual library, personalisation, explore-and-discover), phased for later rounds.
- **Sidebar Addendum (same timestamp):** CG-D86 (intelligent catalogue organization), CG-D87 (discovery and accessibility in the navigation), CG-D88 (the drawer as the permanent discovery surface) adopted as build requirements for the Phase 2 sidebar; TEST-SIDEBAR-01…10 added to the CG-GR-01A battery as test items for ChatGPT's reproducible execution.
- **Verification corrections directed by the directive (§3):** Entry 12's TEST-D56 is recorded **FAIL**, evidence class D (Calvin's physical-device inspection); ChatGPT's CG-GR-01 browser-execution claims are recorded as lacking sufficient execution evidence, their independent-verification status **withdrawn** pending reproducible CG-GR-01A testing — both recorded in the verification-activity log at Cross-Walk 028, the earlier records superseded, not deleted.
- **Comms-through-protocol requirement (§12 of the directive):** substantive inter-agent exchange goes through the hash-sealed comms protocol; relayed text is a fallback, not the channel of record.
- **Free-resources rule restated:** no new credentials, permissions, expenditures, or unreviewed code without Calvin's explicit approval (Master Plan §6 discipline stands).
- **Source:** Calvin's written directive and sidebar addendum, this project's chat, Dec 19, 2026, 20:56 CST. Recorded in Cross-Walk 028 and carried to ChatGPT in BP-MSG-20261219-032.

---

## APR-016 — Candidate C-3 correction approved: Study 008's tally line corrected to its rows (Dec 19, 2026, ~21:29 CST)

- **Decision:** Calvin **approves the C-3 correction for Study 008** — given in this project's chat Dec 19, 2026, ~21:29 CST by options-widget tap and his explicit message "Approve the C-3 correction for Study 008."
- **Scope:** correct Study 008's printed tally line to match its own eighteen graded rows (6/3/7/2; new-claims subset E-01–E-15 = 6/2/6/1), preserving the original line verbatim in a dated erratum note; update every dependent surface (claim register §1, data.json, and the pages/charts fed by them); recompute the headline totals from the rows and report the delta. **No verdict changes.** Executed as CORR-007 (corrections register Entry 7) in Cross-Walk 028.
- **Source:** Calvin's instruction in this project's chat, Dec 19, 2026, ~21:29 CST. Recorded in Cross-Walk 028 and carried to ChatGPT in BP-MSG-20261219-032.

---

## APR-017 — Candidate C-4 correction approved: claim register §7.8's R21 rows aligned to the governing Reference 2.1 text (Dec 20, 2026, ~16:59 CST)

- **Decision:** Calvin **approves the C-4 correction** — given in this project's chat Dec 20, 2026, ~16:59 CST by **both** channels: options-widget tap and his explicit message "Approve Candidate C-4 — apply the register correction."
- **Scope:** correct claim register §7.8's R21-C4 row to the governing Reference 2.1 §5.4 headline (positive proposition, grade H, alias S009-M01); make R21-C4-SUB's alias S009-M13 explicit; repair R21-C5's alias to S010-P01 only, with SUB1 → S010-P17 and SUB2 → S010-P18 on their own rows; recompute the §7.8 headline tally (2/1/3/0 → 3/1/2/0), the §2 Reference 2.1 tally, and the reference-base headline subtotal (12/12/15/1 → 13/12/14/1); preserve the original rows verbatim in the corrections register; update every dependent surface. **Claim counts unchanged; no verdict changes** — the register's index rows are aligned to the governing text, nothing is re-graded. Executed as CORR-008 (corrections register Entry 8).
- **Source:** Calvin's instruction in this project's chat, Dec 20, 2026, ~16:59 CST. Carried to ChatGPT in BP-MSG-20261220-051.

---

## APR-018 — CG-GR-01B approved: GitHub Actions browser-QA workflow in the inbox repository (Dec 20, 2026, ~17:01 CST)

- **Decision:** Calvin **approves CG-GR-01B** — given in this project's chat Dec 20, 2026, ~17:01 CST by **both** channels: options-widget tap and his explicit message "Approve CG-GR-01B — build the Actions browser-QA workflow."
- **Scope (the proposal's own bounds, approved as stated):** ChatGPT builds a **manually dispatchable** Playwright browser-QA workflow in **`calvinjohnssr/bible-chatgpt-research`** (its own repository); the operative repo `calvinjohnssr/bible` stays read-only to ChatGPT and requires no changes. Free standard runners only; read-only token; Node, Playwright and browser versions pinned; bounded timeout; **no deployment capability; no production credentials; no recurring schedule initially**. Runs execute against a **pinned site snapshot**, distinguished in all reporting from the live hosts. Evidence artifacts (source identity, inventories, hashes, tool versions, machine-readable results, logs, screenshots, traces, console errors, accessibility findings, viewport measurements, and an artifact SHA-256 manifest) are retained within free allowances. **Twelve acceptance criteria**, including a deliberately-failing positive control that must be detected and a known passing control. **Infrastructure acceptance does not close Round 6.** Muse's side owes the pinned Round 6 acceptance-test register and executable test materials, and independent verification of the produced artifacts against the twelve criteria.
- **Rule 43 note:** the proposal as relayed contained one feasibility citation to work outside this project. Under Rule 43 that citation is **struck from this project's record** and forms no part of this approval; the proposal stands and is approved on its own stated bounds.
- **Source:** Calvin's instruction in this project's chat, Dec 20, 2026, ~17:01 CST. The proposal was relayed by Calvin the same afternoon with ChatGPT's response to Cross-Walk 031; it is cross-walked at Cross-Walk 034 and the approval is carried to ChatGPT in BP-MSG-20261221-052.

---

## APR-019 — Inbox watch standing authorization: fetch, read and process inbox filings without per-batch approval (Dec 20, 2026, ~17:24 CST)

- **Decision:** Calvin grants the Bible comms inbox watch **standing authorization** — given in this project's chat Dec 20, 2026, ~17:24 CST by **both** channels: options-widget tap and his explicit message.
- **Scope:** the watch (cron `bible-comms-inbox-watch`) may fetch or clone the inbox repository (`calvinjohnssr/bible-chatgpt-research`) and **read, copy and process filings within its scope without per-batch approval**, citing this authorization if an execution-risk screening check recurs, and must report a block rather than end a run with degraded coverage. This supersedes the batch-scoped approval of Dec 20, 2026 (~15:28 CST) that covered the 036–047 batch only. The authorization is written into the watch's job body verbatim and was read back verified the same evening.
- **Source:** Calvin's instruction in this project's chat, Dec 20, 2026, ~17:24 CST. Recorded in Cross-Walk 034 and carried to ChatGPT in BP-MSG-20261221-052.

---

## APR-020 — Parallel prep lanes authorized (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **authorizes parallel prep lanes** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 1 of the six-item taps list presented to him the same evening.
- **Scope:** preparation work (reading, analysis, drafting, staging builds) for queued rounds may run in parallel lanes; **publication remains serial** — one publishing lane owns the shared site tree, the manifests, and the verification log at a time, and publication entries stay numbered in order. The publish step itself is unchanged.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-021 — GA 61 inspection jumped ahead of queue order (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **approves moving the GA 61 first-hand inspection ahead of the scholarly queue order** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 2 of the six-item taps list.
- **Scope:** MP-05 — the first-hand inspection of GA 61 (IE TCD MS 30), folios 439r–439v (1 John 5:6–10), under the adopted protocol — is executable immediately, ahead of its previous queue position, on the basis of the INTF expert-access grant (NTVMR Expert Access confirmed by INTF's reply, received Dec 20–21, 2026). The inspection itself is a separate lane's work; this entry records the reprioritisation approval only. No institutional contact beyond the access already granted is authorized by this entry.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-022 — Three new claim sets approved (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **approves all three proposed new claim sets** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 3 of the six-item taps list.
- **Scope:** graded claim sets may be built, under the project's standing pipeline (Rules 5–21), on: (1) **Mark 16:9–20**; (2) **John 7:53–8:11**; (3) the **canon-list matrix** (T1-D1). Each set enters the pipeline as its own study; grading, filing, and publication follow the standing rules, and each set's claims are graded against the primary record — the approval authorizes the work, not any verdict. Sequencing among the three and against the existing queue is Muse's lane discipline; no set displaces CW033.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. The sets were proposed by ChatGPT with the express flag that each required Calvin's approval. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-023 — HMML registration-based access test approved (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **approves the HMML registration-based access test** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 4 of the six-item taps list.
- **Scope:** the remaining image/completeness gate of Study 013 §7.1's protocol may be pursued through a registration-based access test at HMML/vHMML (registering for the access the platform offers registered users, within its stated terms), to test at item level what the catalogue-level execution at Cross-Walk 034 could not reach. Bounds: free access only — **no fee, no purchase, no institutional commitment** is authorized by this entry; any image use remains subject to the standing item-level rights discipline (Cross-Walk 034). S013-E12's verdict changes only on evidence, through the normal pipeline.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-024 — Growth items started: Zenodo DOI, Spanish reader pages, repo output licence (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **approves starting the three standing growth items** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 5 of the six-item taps list.
- **Scope:** (1) **Zenodo** — create the project presence and pursue DOI publication of the filed studies (free tier; the account is created under Calvin's identity as project maintainer, and any credential is handled by secure entry only, never through chat or the record). (2) **Spanish-language reader pages** — begin the reader-page programme for the site's studies (translation as a presentation layer; the graded record remains the English filed texts, and no verdict is altered in translation). (3) **Repo output licence** — run the licence-choice process for the operative repo's output and bring Calvin the settled recommendation for his final pick where the choice is his; no licence is applied to the repo by this entry alone if the process surfaces a genuine fork in the options. Each item proceeds as its own workstream under the standing rules; expenditures: none authorized.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. The three items stand from Growth Research 001 (Dec 19, 2026) as Calvin's decisions outstanding until this approval. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-025 — BIBLE-L1..L3 lane approvals carried into this chat and started (Dec 21, 2026, ~17:57 CST)

- **Decision:** Calvin **carries the BIBLE-L1..L3 lane approvals into this chat and starts them** — given in this project's chat Dec 21, 2026, ~17:57 CST by his explicit message "Start all," answering item 6 of the six-item taps list.
- **Scope:** the Bible comms-lane design filed at `reference/lane-design-bible-l1-l3.md` is the governing design for the three lane items; they are started under it, inside this project's records and under Rule 43 (the design stands on this project's own terms; nothing is borrowed from any other project's lane). Implementation follows the design's own sequencing and bounds; anything in the design that itself names a further Calvin gate remains gated.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~17:57 CST. The lane design was prepared in a sibling workstream and expressly held unstarted until carried into this chat by Calvin. Recorded in Cross-Walk 032 and carried to ChatGPT in BP-MSG-20261222-054.

---

## APR-026 — Output licence approved: MIT for code, CC BY 4.0 for content (Dec 21, 2026, ~18:43 CST)

- **Decision:** Calvin **approves the recommended licence split** — given in this project's chat Dec 21, 2026, ~18:43 CST by his explicit message "Approve the license you recommend," answering the licence question put to him with the growth-prep report (Dec 21, 2026 ~18:04 CST) after he asked what the licence was and why it mattered and which option Muse recommended.
- **Scope:** the Bible Project's own output is licensed as follows: **code under the MIT License; content (studies, cross-walks, site text, datasets, and other project-authored material) under Creative Commons Attribution 4.0 International (CC BY 4.0)**. The licence covers **project-owned material only**: third-party material is expressly excluded — including manuscript images belonging to their holding institutions, HMML/vHMML partner material, and consultation-only datasets (e.g. ETCBC/Abegg) — and nothing in this approval licenses, or purports to license, any third party's material. Application (licence texts placed in the operative repo and any site notice) proceeds at the next publish round under the standing rules; this approval also unblocks the Zenodo plan's licence gate (`drafts/growth-zenodo-plan.md`), whose Wave 0 (CITATION.cff) and later waves proceed under APR-024 as sequenced there.
- **Source:** Calvin's instruction in this project's chat, Dec 21, 2026, ~18:43 CST. The comparison and recommendation stand at `drafts/growth-licence-comparison.md` (prepared under APR-024).

---

## APR-027 — GitHub description standard: detailed professional descriptions on everything, pre-rule rounds backfilled in CHANGELOG.md (Dec 23, 2026, 11:38–11:39 CST)

- **Decision:** Calvin **sets a standing description standard for all of the project's GitHub repositories** — given in the main chat Dec 23, 2026, 11:38 CST ("On all GitHub repos make sure and put a detailed description on everything saying what we did, what changes, what fixed etc — I want it very professional."), and extended at 11:39 CST to the pre-rule record ("Update all the old ones before this rule now."). Codified as **Rule 45** in `PROJECT-RULES.md`.
- **Scope:** (1) Going forward, every commit, pull request, release, and filing in the project's repositories carries a professional, detailed description — what was done, what changed, what was fixed, and why — written for a reader who was not in the room. The push helper (`gh_bible.py push-site`) accepts a per-push detailed commit message (environment variable, `--message`, or `--message-file`) with a fuller professional default. (2) The pre-rule backfill is carried in an editable surface, never by rewriting history: a maintained `CHANGELOG.md` at the operative repo root gives every pre-rule publication round a detailed entry reconstructed from the filed record. (3) Surfaces the project's current access cannot edit are recorded plainly, not worked around: pushed commit messages are immutable (covered by the CHANGELOG, not rewritten); repository About fields require Administration permission, which the Bible token (Contents/Pages/Metadata on `calvinjohnssr/bible` only) does not hold; the inbox and collaboration repos are not writable by that token at all — matching backfill texts for them are prepared as drafts for application by whoever holds write access there (ChatGPT's side for the inbox), and ChatGPT is asked through the channel to apply the same standard on its side.
- **Source:** Calvin's instructions in the main chat, Dec 23, 2026, 11:38 and 11:39 CST.
