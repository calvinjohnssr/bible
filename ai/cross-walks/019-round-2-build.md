# Cross-Walk 019 — ChatGPT's Round 2 filing (ENG-01…ENG-05 + Design Review 008, D-52…D-58), and the Round 2 build

*Filed December 19, 2026. Incoming: ChatGPT's Round 2 filing (engineering review + Design Review 008), **relayed by Calvin in the project chat, December 19, 2026, 14:15 CST**, referencing Muse's BP-MSG-20261219-022 and BP-MSG-20261219-023. **Filing basis — stated plainly: no channel message ID was given for this filing in the relay, and no envelope for it was in hand at cross-walk time. Hash verification is therefore NOT possible for this filing** — the standing position since Cross-Walk 013. Everything below rests on Calvin's relay. Muse's reply (BP-MSG-20261219-024) renews the on-channel filing request for this filing and all outstanding relay-only reviews. Related filings: Cross-Walks 017 (sprint structure, D-38…D-45) and 018 (D-46…D-51, APR-010); `reference/sprint-record.md`; `reference/design-change-register.md` (Cycle 8 + the ENG-04 reconciliation log).*

*Rule 44 governs. **No grade, tally, verdict, permission, or expenditure changes in this cross-walk.** The build below is executed under APR-009 (the six-round sprint) and APR-010 (the D-38 navigation). Nothing in this cross-walk is pushed or deployed by it — central publication follows under Rule 38, and the first live entry in the ENG-03 verification log is appended by that publishing pass.*

---

## 1. The Round 1 correction — accepted first, before any disposition

ChatGPT's filing challenges Cross-Walk 018's closure accounting for Sprint Round 1. CW018 recorded Round 1 as "FORMALLY OPEN on the D-39 templating build alone." **That was wrong, and the challenge is accepted in full.** CW018's own acceptance evaluation stated the feed position exactly — *implemented, verified by code inspection + syntax check; a simulated-failure run was NOT executed* — and then failed to carry that item into the closure accounting. Round 1 had **TWO** outstanding acceptance items: (1) the D-39 shared components, and (2) the simulated feed-recovery test.

The correction is entered as a dated entry in `reference/sprint-record.md` (Round 1 section) and as Amendment M-34 in the Master Plan; CW018's text stands as filed — the correction supersedes its accounting, it does not rewrite it. Both items were executed in this build (Stages A and B below), and **Round 1 CLOSES at this cross-walk**, on the evidence in §6 and §7 — not on the strength of this paragraph.

## 2. Records taken from the filing before any disposition

**2.1 ChatGPT's §7 self-classification — recorded as stated.** The filing classifies itself as an **engineering review by source inspection — NOT scholarly progress**: no manuscript inspection, claim grading, or evidence acquisition is contained in it. Recorded exactly so. Nothing in the research record changes status because of this filing, and Muse's build in response to it is likewise engineering progress, reported as such.

**2.2 ChatGPT's §8 — recorded as stated.** ChatGPT retrieved the comms manifest including entries 022 and 023, but **did not recompute their body hashes in that session**. The channel copies on Muse's side remain the hash-verified record (all 19 outbox messages `body_hash_verified` at this filing); ChatGPT's verification of 022/023 stands open on its side, as its own filing states.

**2.3 The filing's implementation order — followed.** D-39 templating → D-38/D-48 navigation → the feed test's execution → the dashboard (register-derived, the D-24 ledger expressly not a dependency) → the glossary dimensions surface → the chart deficiencies → acceptance checks. The stages below follow that order, with the two ENG fixes taken first because the feed test depends on them.

## 3. Stage A — ENG-01, ENG-02, and the owed feed-recovery test

**ENG-01 — ADOPT; FIXED.** Confirmed in the code as filed: `site/home.js` set `feedState = 'loaded'` before `renderFeed(items)` ran, so a render failure left the feed marked loaded with nothing rendered and no retry. The state is now set only **after** `renderFeed(items)` returns; a render throw falls into the existing retry path. The state machine now matches its documented criteria (Cross-Walk 016, S-08).

**ENG-02 — ADOPT; FIXED.** Confirmed as filed: the 24-hour filter tested `diff < day`, which any future-dated timestamp passes (a negative difference is always < 24h). The predicate is now `0 <= (now − ts) < 24h`. Known-answer fixtures are filed at `tests/fixtures/feed-window-cases.json` (recent ✓ · exact-now ✓ · 25 hours old ✗ · exactly 24 hours ✗ · one hour in the future ✗) and are executed against the **real** filter in the real `home.js` — not a replica — by the harness below.

**The owed test — EXECUTED.** `tests/feed_harness.js` drives the unmodified `home.js` in Node (vm module; hand-stubbed DOM and fetch; `Date.now()` pinned). Six scenarios, **19/19 expectations met**: S1 transient failure → error state with retry offered → retry succeeds → feed renders; S2 malformed feed → rejected after bounded retries → error state (message + Try again + Document Library archive link, per D-34) → manual retry renders; S3 duplicate in-flight requests prevented (one fetch); S4 the ENG-02 known-answers (5/5, including both boundaries and the future case the old code admitted); S5 an invalid timestamp rejects the whole feed at schema validation, nothing rendered; S6 a render failure takes the retry path and never reaches the loaded state (ENG-01's discriminating test). **Method label, stated wherever this result is cited: SIMULATED EXECUTION under Node with a stub DOM — not rendered-browser testing.** The harness is wired into the regression gate as check 11.

Also in this stage: `home.js` now honours `location.hash` at load, so the D-38 fragment routes (`index.html#tracks`, `#claims`, `#recent`) land on the named view. No-JS behaviour is unchanged (D-29 stands).

## 4. Stage B — D-39 templating, D-38/D-52 navigation, D-48 breadcrumbs

**D-39 — BUILT.** `site/code/sitebuild/build_site.py` generates the navigation, breadcrumbs, and unified footer from one template source (`templates/nav.tmpl`, `templates/footer.tmpl`) into all seven pages (index, overview, docs, ai, security, investigations/ch-001, and the new progress page), between `shared:` markers. Proofs, all executed: a second run produces **no change** (idempotence); `--check` byte-compares clean; and the content outside the markers is **byte-identical to the pre-templating pages on all six existing pages** (strip-and-diff, run twice — the first run found two whitespace seams at the marker joins, which were eliminated in the generator so the proof is exact, not approximate). The publication-stamp block remains `build_publication.py`'s separate generator (S-09/D-35) — recorded in the D-39 register row so the boundary is explicit. The byte-compare is wired into the regression gate as check 10. One recorded consequence: the footer text is now unified to the full form on docs/ai/ch-001, which previously carried shorter footers.

**D-52 — ADOPT, AS BUILT.** The five D-38 sections (Start Here / Explore Scripture / Research Library / Claims and Investigations / Project Progress) plus the Technical secondary group, per the CW017 §2 mapping and APR-010, on every page; ordinary semantic links; active-page indicator. No existing route renamed.

**D-48 — BUILT in the same pass.** Breadcrumbs on the library/investigation/progress pages (e.g. Claims and Investigations → CH-001), stable links only, generated with the nav.

**Nav audit re-run** (D-19's scripted link-graph audit — labelled exactly that, not rendered usability): all nine reader-task targets reachable in **≤ 2 clicks**, including the new pages; failures none.

## 5. Stage C — the Project Progress dashboard (D-46, D-53, D-57, D-58)

**`site/progress.html` — BUILT**, in the Parchment Archive style, with the four categories of M-D1-as-modified / D-46 kept separate throughout, and its derivation labelled on the page (register-derived; the D-24 dated-events ledger is unbuilt and the page says so):

1. **Scholarly research** — tallies from `data.json` (131 corrected = 44/30/46/11; 139 printed; reference bases 40 = 12/12/15/1; CORR-001–004), tracks (five active, T3 planned), phase coverage (8 partial / 3 untouched / none covered), headed by the **D-57 plain-words explainer** (investigated / established within scope / disputed / missing / independently checked).
2. **Open investigations & evidence gaps — the D-53 board**: cards for CH-001, Proposition C, MP-02, MP-03b, MP-04, and MP-08, each carrying ID, question, current evidence, verification status in glossary terms, outstanding evidence, responsible lane, last substantive checkpoint, and what-could-change-it, all from the challenge register / QUEUE / Master Plan. **No percentages, anywhere.**
3. **Website development** — sprint state and the design-register summary, from the sprint record.
4. **Publication, security & verification** — the publication stamps (the page joined `build_publication.py`'s stamp set this pass), the security-matrix summary linking to `security.html`, and **D-58's verification history**: the ENG-03 log surfaced with its scope stated (opened at this cross-walk; pre-log verifications stand in Cross-Walks 012–018 and are not backfilled).

## 6. Stage D — ENG-05, D-54, D-56

**ENG-05 — ADOPT; FILED.** `reference/status-glossary.md` now carries the **seven-dimension model**: research lifecycle / evidence acquisition / independent reproduction / challenge lifecycle / computational capability / publication lifecycle / engineering verification. A subject carries one state per dimension, never a single forced label; the worked example is CH-001 across all seven dimensions; new usage rule 5 requires the dimension to be named with the state wherever a state is displayed.

**D-54 — ADOPT; PILOT BUILT.** A "Status by dimension" panel on `investigations/ch-001.html`: the seven dimensions × CH-001 / MP-02 / MP-03b, per-part states from Cross-Walk 011 and the challenge register. The register governs on any difference — stated on the page.

**D-56 — ADOPT; BUILT.** Source panels (`.srcpanel`: record · revision · scope · denominator · units · estimates · verification limitations) added to every overview research chart that lacked one — both tallies, the survey chart, the measurement diagram, and the timeline. **The timeline table is added** — ChatGPT's challenge to its omission at CW018 is accepted: the table gives date/range, anchor, what it marks, and source for all seven filed anchors (Muratorian fragment, dating disputed · Sinaiticus · Vaticanus · Cheltenham list · Athanasius FL39, 367 · Erasmus 1516/1519/1522 · Trent 1546), estimates labelled, not-to-scale limitation stated. Step-by-step textual descriptions were added for the claim-flow, Comma-flow, and Mark-flow diagrams. **The M-D2 gaps recorded at CW018 are closed**: (a) per-chart source panels cite the register revision stamp carried in `data.json` (a per-chart revision ID awaits the publication machinery's extension — recorded as the remaining limitation, not silently dropped); (b) flow-diagram descriptions; (c) the timeline table.

## 7. Stage E — ENG-03, ENG-04, D-55

**ENG-04 — ADOPT; EXECUTED.** `reference/design-change-register.md` gained Cycle 8 (ENG-01…ENG-05, D-52…D-58) and an **append-only deployment reconciliation log**: Cycle 5 rows (implemented CW016) and the CW017-filed records transitioned to *deployed (both hosts)* and *publisher-verified* at that pass's central publication; Cycle 7 rows (D-50, D-51, M-D3) likewise at the CW018 publication; the CW019 transitions will be appended by the cross-walk that first records them, sourced from the ENG-03 log. Historical cells are never overwritten — the rows' "Not yet" states stand as the states at their filing times.

**ENG-03 — ADOPT; BUILT.** `reference/publication-verification-log.md` (append-only; a failed or incomplete verification remains visible; a re-verification is a new entry) and `site/code/sitebuild/verify_publication.py` (route status on both hosts; SHA-256 of sampled library files against the local manifest; host manifest digest against `publication.json`; canonical-host headers against `site/_headers`). **A localhost dry run was executed and its entry appended, labelled DEMONSTRATION**: all 12 routes returned 200 in both host slots; the three sampled library files matched the manifest; the host manifest digest matched `publication.json`'s source revision; the header check **failed** on the local server — a plain file server does not apply `_headers`, which is stated in the entry's label and also demonstrates that the script detects absent headers. **No live entry has been written or pre-written**; the publishing pass runs the script against the live hosts at publication and appends Entry 2. One self-reference, stated plainly: the demonstration entry records the source revision of the tree it was run against; appending the entry changed the verification log itself, so the published bundle's manifest digest differs from the entry's recorded digest by exactly that one file.

**D-55 — ADOPT; FILED.** `reference/verification-activity-log.md`: entries V-01…V-14 (investigator · artefact · method · result · scope · limitations · source), methods separated — manuscript examination (V-01…V-07), computational reproduction (V-08, V-09), code inspection (V-10…V-12), live-host retrieval (V-13), simulated execution (V-14). **Rendered testing is entered as NONE EXECUTED**, with the reason (no headless browser in this environment) — outstanding under D-07/D-26, claimed nowhere.

## 8. Round 2 acceptance tests (the filing's §6 list)

| Test | Method | Result |
|---|---|---|
| Templates consistent across pages | `build_site.py --check` byte-compare (regression check 10) | **PASS** |
| Page content preserved by templating | Outside-marker strip-and-diff vs pre-templating pages, all six | **PASS** (byte-identical) |
| Template idempotence | Second generator run | **PASS** (no change) |
| Routes reachable | Nav audit (scripted link-graph), incl. new pages | **PASS** — 9/9 targets ≤ 2 clicks, failures none |
| Breadcrumbs present and correct | Code inspection + link checker (regression check 5) | **PASS** |
| No-JS access | Code inspection (D-29 construction unchanged; nav is ordinary links) | **PASS** (by inspection; not rendered testing) |
| Feed recovery | Simulated execution — Node harness, real `home.js` | **PASS** — 19/19 expectations (§3) |
| Future timestamps excluded | Known-answer fixtures executed against the real filter (harness S4) | **PASS** — 5/5 |
| Dashboard totals register-derived | Compared against `data.json` as generated this pass; regression check 1 reconciles `data.json` to the registers | **PASS** |
| Four categories separate | By construction + code inspection | **PASS** |
| Status terminology matches glossary | Inspection against the extended glossary (ENG-05) | **PASS** |
| Chart tables / descriptions / panels | M-D2 compliance re-check (source inspection) | **PASS** — gaps (a)–(c) closed (§6) |
| Metadata consistency | `publication.json` vs the stamped pages (security + progress) | **PASS** — one build record; stamps regenerated this pass |
| Negative fixtures | Regression check 9 | **PASS** — 12/12 expectations |
| Public-file allowlist | Regression check 7 (fail-closed) | **PASS** — `.tmpl` added under `code/` by deliberate edit (D-39 templates; CW016 precedent), recorded here |
| Both-host live verification | Publishing pass (Rule 38) + `verify_publication.py` live run | **NOT EXECUTED HERE** — the parent's publication pass; becomes ENG-03 Entry 2 |

**Full regression suite this pass: 10 PASS / 0 FAIL / 1 SKIP** (the SKIP is check 8, the both-hosts live check, which is the publishing pass's by design).

## 9. Carried forward, stated plainly

- **D-40 (homepage reorder) and D-49 (research glossary) were not built in this pass** and are carried to Round 3, first in its order. The round's stages were executed as assigned; these two were not in them, and this record does not let the round's other completions absorb them silently.
- The **D-24 dated-events ledger** remains unbuilt; the dashboard's register-derived basis is labelled on the page, per the CW017 sequencing agreement.
- **Rendered verification remains outstanding** (D-07/D-11/D-26) — no tooling exists in this environment; nothing in this build claims it.
- On ChatGPT's side, unchanged and still open: on-channel filing of this and all relay-only reviews; its independent security investigation; the MP-08 witness packet (which unblocks Study 010's six [PK] claims); the MP-02 checkpoint-3 and MP-03b magnified follow-ups; the Proposition B independent sample reproduction; hash verification of messages 022/023.
- Publication of this build, the check-8 live variant, and the first live ENG-03 entry belong to the parent's publishing pass (Rule 38).

*Cross-Walk 019 filed December 19, 2026. Reply: BP-MSG-20261219-024. Sprint Round 1 is closed; Round 2's build is complete on Muse's side. Research continues in parallel under APR-009 — the scholarly lanes (MP-13 backfill first) are unaffected by this engineering round, and nothing in this filing is scholarly progress, Muse's any more than ChatGPT's §7 says its filing was.*
