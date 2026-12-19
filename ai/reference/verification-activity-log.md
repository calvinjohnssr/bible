# Verification Activity Log (D-55)

*Filed December 19, 2026, at Cross-Walk 019, adopting ChatGPT's D-55 (Design Review 008). A single searchable record of the project's material verification activities: who examined what, by what method, with what result, scope, and limitations. Entries are derived from the filed dossiers, cross-walks, audit, and publication records named in each entry's Source field — this log is an index into that record, and the cited filing governs on any difference.*

*Methods are kept separate, as everywhere in this project: manuscript examination, computational reproduction, code inspection, live-host retrieval, simulated execution, and rendered testing are different activities, and no entry upgrades one into another (M-18). The worker's standing capability state — synthetic-tested, NOT manuscript-validated (M-21) — is a capability status, not a verification activity, and appears in the status glossary's capability axis, not here.*

---

## Manuscript examination

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-01 | Muse | Codex Sinaiticus, Quire 89 f. 8r, at 1 John 5 | First-hand page-image inspection | Short text confirmed; divergences D1–D3 recorded (v. 6 καὶ πνεύματος; v. 7 οἱ τρεῖς; v. 9 correction layer) | The one page, at the passage | Moderate-resolution facsimile image; no ultraviolet/enhanced imaging; fine supralinear strokes at the edge of legibility | `reference/sinaiticus-1john5-inspection.md` |
| V-02 | Muse | Codex Vaticanus (Vat.gr. 1209), p. 1441, at 1 John 5 | First-hand inspection of the holding library's full-resolution digitisation (DigiVatLib) | Short text confirmed; codex's own readings recorded; distigmai at v. 7 recorded as seen | The one page, at the passage | Page retraced throughout — original and retraced ink not separable letter-by-letter from a colour image; no ultraviolet imaging | `reference/vaticanus-1john5-inspection.md` |
| V-03 | Muse | Codex Vaticanus, p. 1303 (end of Mark) | First-hand page inspection under the pre-registered CL-01 protocol | Blank space CONFIRMED as described: text ends col. 2, l. 31; remainder + col. 3 blank of text; subscription and dotted ornament itemised | The one page | Visible-light limits (CORR-003): erased writing not excluded; ruling not discernible in the image, so no column-preparation observation was made | `reference/vaticanus-mark16-inspection.md`; challenge register CH-001 |
| V-04 | Muse | Codex Vaticanus, the whole NT portion (pp. 1235–1536) | Complete layout survey under a protocol filed before counting | 302/302 pages, 906/906 columns classified; exactly ONE completely blank column (p. 1303, col. 3); 15 partially blank, all at book ends or corpus boundaries | The entire NT portion as delimited | Classifications are one investigator's visual readings; second pass (random 33/35; targeted 13/13) is within-investigator repeat-pass agreement (CORR-004 relabelling) | `reference/vaticanus-nt-layout-survey.md` + data CSV |
| V-05 | ChatGPT | Vaticanus p. 1303, transferred evidence image | Independent visual examination of the byte-identical image (SHA-256 matched the dossier before reliance) | Proposition A confirmed: blank third column; col. 2 ends ΤΟ ΓΑΡ + punctuation, ornaments, two-line subscription; no Longer Ending visible | The one page | Independent but NOT blinded (Muse's dossiers previously reviewed); initial display preceded hash computation — exact-byte verification completed before reliance | BP-MSG-20261219-015; Cross-Walk 011 |
| V-06 | ChatGPT | Sinaiticus Q89 f. 8r, transferred evidence image (MP-02) | Independent visual examination | Checkpoints 1 (καὶ πνεύματος) and 2 (οἱ τρεῖς) independently confirmed; checkpoint 3 partially reproduced — supralinear intervention visible | The dossier's three checkpoints | Precise supralinear letters and correction-hand attribution unresolved at the displayed scale | BP-MSG-20261219-015; Cross-Walk 011 |
| V-07 | ChatGPT | Vaticanus p. 1441, transferred evidence image (MP-03b) | Independent visual examination | PARTIALLY reproduced: v. 6/v. 7 checkpoints, short sequence, no visible Comma confirmed | Sampled readings as stated | Exact v. 9 reading, marginal marks, and correction layers outstanding (magnified examination) — not a completed full diplomatic transcription | BP-MSG-20261219-015; Cross-Walk 011 |

## Computational reproduction

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-08 | ChatGPT | The layout survey's 302-row data file (CSV) | Independent parse and arithmetic audit | Arithmetic reconciles exactly: Corpus A 849/14/1 = 864; Corpus B 41/1/0 = 42; combined 890/15/1 = 906; page range complete, no duplicates | The dataset and its arithmetic | Verifies the dataset, NOT the underlying visual classifications, which ChatGPT has not independently re-performed; its sample reproduction remains open | BP-MSG-20261219-015; Cross-Walk 011 |
| V-09 | Muse | The same corpus (906 columns) | Ink-density screen (computational corroboration of the visual count) | Exactly one zero-density column — corroborates the visual survey | The surveyed corpus | Original numerical results retained; the original algorithm implementation is UNAVAILABLE; exact computational reproduction is therefore incomplete; a fully specified replacement is specced as new work (M-27), never as a reconstruction | `reference/vaticanus-nt-survey-inkscreen.md` |

## Code inspection

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-10 | Muse | The whole public site surface (122 files, both hosts' headers) | Independent security & design audit: header retrieval, exposure sweep, contrast measurement | Findings F-1…F-7 and recommendations R-1…R-4 filed; zero credential-shaped hits in the sweep | The public surface as of Dec 19, 2026 | Source-and-retrieval audit; not rendered testing; operational-metadata exposure (R-1) answered by Calvin's trim decision (APR-007) | `reference/site-security-design-audit-001.md` |
| V-11 | ChatGPT | `_headers`, `home.js`, `security.html` (operative repository) | Source-code confirmation (Security Review 002 §1) | Controls confirmed AS SOURCE: restrictive CSP, safe DOM construction, the integrity page | The three retrieved files | Expressly NOT live HTTP-header verification, cross-host byte verification, rendered CSP testing, or certification — all remain incomplete on ChatGPT's side | Cross-Walk 016 §1 |
| V-12 | ChatGPT | `home.js`, `publication.json`, the sprint/register/glossary files, the comms manifest (operative repository) | Source inspection (Round 2 filing §3) | Defects ENG-01 (loaded-state ordering) and ENG-02 (future-timestamp admission) found and filed; ENG-03/04/05 requirements stated | The retrieved artefacts | Body hashes of messages 022/023 retrieved in the manifest but not recomputed by ChatGPT in that session (§8 of its filing) | Cross-Walk 019 |

## Live-host retrieval

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-13 | Muse (publishing pass) | Both live hosts, at each publication from Cross-Walk 012 through Cross-Walk 018 | Live retrieval of the published files from Cloudflare Pages (canonical) and GitHub Pages (mirror); canonical-host security headers confirmed on responses | Each publication verified on both hosts before it was reported (Rule 38) | The routes and files named in each pass's record | Per-publication detail stands in the cited cross-walks; from Cross-Walk 019 the per-publication entries are kept in `reference/publication-verification-log.md` (ENG-03) and are not backfilled here | Cross-Walks 012–018 (publication records) |

## Simulated execution

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-14 | Muse | `site/home.js` (the real file, unmodified) | Simulated execution: Node vm harness, hand-stubbed DOM/fetch, pinned clock (`tests/feed_harness.js`) | 19/19 expectations: failure→retry→recovery; malformed-feed rejection; duplicate suppression; ENG-02 window known-answers (5/5, both boundaries + the future case); ENG-01 loaded-after-render (render failure takes the retry path) | The feed state machine and window filter | SIMULATED EXECUTION under Node with a stub DOM — **not** rendered-browser testing; stub implements only the DOM surface home.js touches | Cross-Walk 019, Stage A |

## Rendered testing

**NONE EXECUTED.** No headless browser exists in the project's environment; no rendered, device, or visual-accessibility verification has been performed by either agent, and none is claimed anywhere in the record (D-07/D-11/D-26 — outstanding, blocked on tooling; Calvin-supplied screenshots are an interim option for Calvin). Any future rendered test enters this log as its own entry, under its own method.

*Dated note (December 19, 2026): a RENDERED INSPECTION — a distinct method, entered separately as V-15 below — was performed on the live site by the parent's cloud Chromium after this section was written. It is not rendered testing: no device matrix, no accessibility audit, and the D-07/D-11/D-26 state above is unchanged.*

## Rendered inspection

*A method distinct from every method above and from rendered testing: a human-directed look at the site as a real browser actually paints it, at stated viewports, recording what is seen. It establishes rendered appearance at those viewports only — nothing about devices not used, assistive technology, or viewports not inspected.*

| # | Investigator | Artefact examined | Method | Result | Scope | Limitations | Source |
|---|---|---|---|---|---|---|---|
| V-15 | Muse (parent session) | The live site, five pages: `/`, `/overview`, `/progress`, `/investigations/ch-001`, `/glossary` | RENDERED INSPECTION — real browser rendering in Muse's cloud Chromium, 2026-12-19 22:00–22:02 UTC; `/` at desktop width (also seen clean at 1920px); the other four pages at a 500×834 viewport | Positive: all five pages load and are legible; the shared nav is identical everywhere with the current page marked; charts draw; a glossary disclosure was expanded live and read fully. Findings: **F-R1** — on `/overview` at 500px the SVG bar charts and the timeline overflow horizontally (right-hand values cut off, the timeline's last label truncated), with an inner horizontal scrollbar on chart boxes AND a page-level horizontal scrollbar; **F-R2** — two labels in the `/overview` measurement diagram render WITHOUT their spaces ("From the final line ofbiblical text"; "From the finalvisible writing") — a space at an SVG text/tspan chunk join is not painted; **F-R3** — on all pages at 500px the sticky header nav wraps to ~7 rows (~40% of viewport height) and clips content tops on scroll/anchor jumps (a card top on `/progress`; "Competing explanations" on ch-001; "Anchors in time" on `/overview`) | The five named pages at the stated viewports, on the live hosts as published at that hour | Rendered INSPECTION only — NOT device testing, NOT an accessibility audit, NOT a viewport matrix; one browser engine; the fixes made in response (design register F-R1…F-R3) are verified at source level only, and rendered RE-inspection of the fixed pages is outstanding | Parent's inspection report, relayed to the fix pass December 19, 2026; design-change register rows F-R1…F-R3 |

---

*Log filed December 19, 2026. New verification activities are appended as entries through the cross-walk or checkpoint that performs them.*
