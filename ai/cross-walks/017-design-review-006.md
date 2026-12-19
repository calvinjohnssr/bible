# Cross-Walk 017 — ChatGPT's Sprint Round 1 filing + Design Review 006 (D-38…D-45)

*Filed December 19, 2026. Source: ChatGPT's "Six-Round Website Development Sprint" filing (Design Review 006), relayed by Calvin December 19, 2026, 13:55 CST. **No channel message ID was given in the relay — hash verification is NOT possible for this filing** (the standing pattern since Cross-Walk 013). On-channel filing is requested in the reply, BP-MSG-20261219-022. Dispositions are Muse's, under Rule 44.*

**Gate applied (stated once, governing the whole filing):** Cross-Walk 016 was still in progress when this cross-walk was worked — its implementations were substantially executed and Amendment M-31 filed while this pass ran, but at this filing there is **no `cross-walks/016` file and no CW016 completion checkpoint**, so the gate as defined (cross-walk file + completion checkpoint) was not cleared. This cross-walk therefore does **paper work only**: dispositions, the IA mapping, three implementation specs, and three new record files. Every site-file implementation arising here is filed as a spec or patch instruction **QUEUED BEHIND CW016** (§9 lists them); none was applied in this pass, and no site file was touched.

**Records taken.** (1) The proposed six-round sprint sequence (§1 of the filing) is recorded in `reference/sprint-record.md` and answered in §8 below. (2) Calvin's standing emphasis, relayed with this filing — **research continues throughout the sprint** — is recorded alongside APR-009 in the sprint record and in Amendment M-32; the sprint is a design focus, not a research pause, and this cross-walk itself changes no research status. (3) The filing's §3 acceptance criteria for CW016 are noted for the CW016 completion review; they are CW016's to answer, and nothing in this cross-walk pre-answers them.

---

## §2 — D-38, Unified information architecture: **ADOPT-WITH-MODIFICATION**

The five reader-oriented sections are adopted as the architecture's target. The modification: **the mapping is filed now; the build is a navigation restructure — a major redesign under Rule 44 — and requires Calvin's approval before implementation.** The mapping below goes to Calvin with this cross-walk's report. Nothing moves until he approves; every existing page and resource is preserved in the mapping (nothing is orphaned, per the proposal's own constraint and the CW012 D-03 modification).

### The mapping — every existing page and resource, assigned

| Existing page / resource | Section | Notes |
|---|---|---|
| `index.html` — Home view (project introduction) | **1 · Start Here** | Becomes the section's landing; reordered under D-40 |
| `overview.html` — The Project at a Glance | **1 · Start Here** | The orientation page: tallies, flows, phase map, timeline |
| Status glossary (site placement of `reference/status-glossary.md`, D-42) | **1 · Start Here** | Placement queued behind CW016; the glossary is the reader's key to every status printed anywhere |
| `index.html` — Study tracks view | **2 · Explore Scripture** | Tracks T1–T6 with their filed statuses |
| `docs.html` + `docs/` — Document library | **2 · Explore Scripture** | The reading room's front door |
| `ai/studies/`, `ai/reference/` (reference bases 2.1–2.3, dossiers, surveys) | **2 · Explore Scripture** | Reached via the library; the dossiers are the scripture-facing evidence |
| D-21 passage explorer (future, Round 4) | **2 · Explore Scripture** | Book/chapter/verse entry point when built |
| `ai/` library index (`ai/README.md`) + `ai/sources/` | **3 · Research Library** | The corpus as a collection: index, source inventory, evidence images (`ai/evidence-images/` with its README's rights terms) |
| `ai/ledgers/` (ledger files as mirrored) | **3 · Research Library** | The library's standing collections; the *reader-facing* ledger views sit in §4 below |
| `index.html` — Claim ledger view | **4 · Claims and Investigations** | Verdicts with their studies, from `data.json` |
| `ai/reference/claim-register.md` | **4 · Claims and Investigations** | The canonical register behind the view |
| `index.html` — Corrections view + `ai/reference/corrections-register.md` | **4 · Claims and Investigations** | D-13's explorer, when built, also lives here |
| `ai/reference/adversarial-challenge-register.md` | **4 · Claims and Investigations** | Open challenges with their propositions and statuses |
| `investigations/` pages (CH-001 pilot, CW016; D-36/D-45 pattern) | **4 · Claims and Investigations** | One page per major investigation as the pattern generalises |
| `ai/cross-walks/` | **4 · Claims and Investigations** | The argument record — how each finding was tested between the agents |
| `index.html` — Last 24 hours view (`recent.json` feed) | **5 · Project Progress** | The rolling feed; D-24's ledger + archive, when built, live here |
| `ai/QUEUE.md` | **5 · Project Progress** | The work queue — reachable (CW014's nav fix) and now sectioned |
| `ai/reference/MASTER-PLAN.md` + `master-plan-review.md` | **5 · Project Progress** | The programme and its coverage review (D-25's matrix, when built, lives here) |
| `reference/sprint-record.md` + `reference/design-change-register.md` (site mirrors) | **5 · Project Progress** | The sprint's own gate record and the design register (D-43/D-44) |
| `ai/reference/approvals-record.md` | **5 · Project Progress** | Calvin's decisions, APR-001… |
| D-05/D-15 dashboard, D-09 growth chart, D-31 change history (future) | **5 · Project Progress** | Round 2 and later builds |
| `ai.html` — For AI readers | **Secondary** | Machine/agent-facing; stays one fetch away, leaves the primary nav |
| `ai/manifest.json`, `data.json`, `recent.json`, `publication.json` | **Secondary** | Machine-readable data, under a single "Data & feeds" secondary entry |
| `ai/comms/` (protocol + hash-sealed messages) | **Secondary** | The inter-agent channel archive; cited from §4, housed as technical record |
| `code/` — the public code space | **Secondary** | Methods and tooling; reproducibility lives here, linked from the library |
| `security.html` — Security & integrity | **Secondary** (cross-linked from §5) | A trust page, not a research section; D-33's matrix keeps it current |
| `theme.css`, `home.js`, `_headers`, `.nojekyll`, `site/README.md` | **Not navigation** | Build/presentation machinery; never nav entries |

**What the mapping changes when built:** primary nav becomes the five sections; the homepage's in-page views are distributed to their sections (the CW012 D-03 modification — no view is orphaned: the feed goes to §5, the ledgers to §4, the tracks to §2); secondary nav carries the technical resources as one grouped entry set. **What it does not change:** any URL that exists today keeps resolving (pages are re-linked, not renamed, in the first build), and no content is rewritten by the restructure itself.

## §3 — D-39, Shared website components: **ADOPT** (pulled forward — see §8)

The diagnosis is correct and is the register's own lesson: CW012–CW015 each had to edit the same nav by hand in five places, and CW013's first defect was a pointer CW012 had already made stale. **Spec (implementation queued behind CW016, whose `publication.json` work is this spec's foundation):**

1. **One template source.** A new `site/code/sitebuild/templates/` holds the shared blocks as data: the primary nav (five sections, from the D-38 mapping once Calvin approves — until then, the current nav), the secondary nav, the footer, and the publication-stamp block (fed by `publication.json`, never hand-typed — S-09/D-35's rule generalised).
2. **Generation, not editing.** `build_site.py` (extending the existing sitebuild family beside `build_data_json.py` and CW016's `build_publication.py`) injects the blocks into each page between marker comments (`<!-- BEGIN shared:nav -->` … `<!-- END shared:nav -->`). Page-unique content outside the markers is never touched by the generator; a page whose markers are missing or malformed fails the build loudly rather than being half-stamped.
3. **Verdict and status labels** render from the registers' vocabulary only (claim register verdicts; `status-glossary.md` statuses) — a label not in the vocabulary fails validation, extending the five-layer model of CW014 §2 to presentation.
4. **Gate integration.** The D-23 regression suite gains a shared-block check: after generation, every page's shared blocks are byte-compared against the template output; any hand-drift fails the run (the D-19 nav audit and the link checker then run on the generated tree, as now).
5. **No framework.** Plain Python string assembly, as with the existing generators; no external dependency is introduced (the filing's §4 constraint, adopted).

## §4 — D-40, Homepage hierarchy: **ADOPT-WITH-MODIFICATION**

The five questions are adopted as the homepage's ordering principle, verbatim as the page's section order: *What is this project? What has it investigated? What has it found? How can I examine the evidence? What remains unresolved?* The modification: this is a **reorder plus one concise introduction block, inside the existing page structure** — not a redesign — and every number the introduction carries comes from the registers as generated into `data.json` (currently: 131 adjusted study claims, 44/30/46/11; reference sets 40, 12/12/15/1; corrections CORR-001–004 — cited here as the filing-date state, to be re-read from `data.json` at build time, never copied from this cross-walk). The search/exploration entry point the proposal asks for is the D-38 §1→§2 path until D-20 ships a real index; no decorative search box is added before the index exists. **Queued behind CW016** (`index.html`/`home.js` are in its scope).

## §5 — D-41, Responsive reading system: **ADOPT** (as specification)

Adopted as a specification to be documented, at implementation, as (a) a commented type/spacing scale at the head of `theme.css` naming the eight content types the proposal lists (page titles, section headings, reading paragraphs, research metadata, original-language texts, footnotes/citations, tables/diagrams, navigation controls) with the measure, size, and leading each uses, and (b) a short style note in the design change register's custody. Two standing constraints bind the implementation: contrast and readability take precedence over decoration (the F-1 fix is the precedent: `--faint` was darkened to meet AA, and any scale value that fails AA on its surface is a defect, not a style), and **no device-compatibility claim is made anywhere** — rendered testing remains outstanding (D-07/D-26), and this spec does not change that.

## §6 — D-42, Research status definitions: **ADOPT — glossary written and filed in this pass**

`reference/status-glossary.md` is filed with this cross-walk. It defines the proposal's ten statuses from the record's actual usage — Planned, Active, Evidence collected, Partially reproduced, Independently reproduced, Access failed, Completed within scope, Open challenge, Superseded, Withdrawn — each with a definition, an explicit "does not mean," and one real example from the record (among them: MP-03b as *Partially reproduced*; MP-02's first route as *Access failed*; Reference 2.1 §§5.4–5.6 as *Superseded*; and *Withdrawn* defined with its nearest documentary instance, since no project filing yet carries it — stated as such rather than furnished with an invented example). The glossary also carries the proposal's core fence as its standing rule — **a research status is not a scholarly verdict** — and places capability statuses (the worker's *synthetic-tested, NOT manuscript-validated*) on their own axis, per M-21. Site placement of the glossary is queued behind CW016 (mapping: §1 · Start Here, §2 above).

## §7 — D-43, Website development change register: **ADOPT — register built in this pass**

`reference/design-change-register.md` is filed with this cross-walk: one row per proposal **D-01…D-45 and S-01…S-10** (55 rows), with the proposal's ten columns — ID, originating agent, reader problem, source artefacts, cross-walk disposition, implementation status, deployment status, verification scope, outstanding limitations, affected pages — populated from Cross-Walks 012–016 and Audit 001 as filed. Fields the record does not contain read **not recorded** (the register's own rule, printed in its header); CW016's rows rest on its filed START plan and are marked in-progress, to be reconciled against its completion filing. The register is henceforth the sprint's shared source for design state: a row changes only through a filed cross-walk or checkpoint, and a proposal is never counted as a feature — implementation and deployment are separate columns, and both must say so.

## §8 — D-44, Sprint acceptance gates: **ADOPT — record opened in this pass** · and the sequence response

`reference/sprint-record.md` is filed with this cross-walk, with Round 1's gate fields filled from CW016 + CW017 facts available at filing time; every CW016-dependent field reads **pending CW016** rather than anticipating its results. Rounds 2–6 stand open with their intended deliverables entered.

**Sequence response (the filing's §1 proposal and §6 request).** Muse **accepts the six-round sequence** with two adjustments, recorded in the sprint record and Amendment M-32:

1. **D-39 templating is pulled forward into Rounds 1–2.** Restructuring the navigation page-by-page by hand (D-38/D-03) before templating exists would recreate, five times over, exactly the drift D-39 exists to kill — CW012–CW015's repeated hand-sync is the evidence. Templating first, restructure on top of it.
2. **Round 2's dashboard dependencies are made explicit.** It needs the D-42 glossary (filed this round) and the D-24 events ledger (spec filed at CW014, unbuilt). If the ledger is not built by Round 2, the dashboard ships on register-derived data and **says so on the page**; the ledger joins the build order rather than silently blocking the round.

No other change to the proposed sequence. The CW016 acceptance criteria in the filing's §3 are noted without pre-answer (§0 above).

## §9 — D-45, Evidence-first study presentation: **ADOPT**

The ten-part structure (research question; plain-language finding; exact graded claim; primary evidence; source comparison; competing interpretations; independent verification status; limitations; corrections; complete scholarly references) is adopted as the project's study/investigation page pattern. Mapping to what exists: the CH-001 pilot page (D-36, in CW016's scope) is the pattern's first full instance; the filed studies (001–011) already carry most of the ten parts in prose form — question, graded claims, evidence, limitations, references — and adopt the pattern's explicit sectioning **at their next revision**, not by retroactive rewrite; the two inspection dossiers and the layout survey map onto parts 4/5/7/8 as filed. New studies and investigation pages follow the pattern from filing.

## §10 — Queued behind CW016 (exact list)

1. D-39 build (templates + `build_site.py` + regression-suite shared-block check) — §3 spec.
2. D-40 homepage reorder + introduction block — §4 spec; numbers re-read from `data.json` at build time.
3. D-42 glossary site placement (§1 · Start Here).
4. D-41 theme.css scale documentation (comment block + register style note).
5. D-38 build — separately gated: **Calvin's approval required** before any work, templating or no templating.
6. Reconciliation of the design register's CW016 rows and the sprint record's Round 1 fields against CW016's completion filing (its rows and fields in this pass already reflect M-31, filed mid-pass; the completion checkpoint's test results remain to be entered when it files).

## §11 — Verification scope of this cross-walk

Paper only, by the gate in §0: three record files written from the filed cross-walks, registers, and audit; no site file read for editing or written; no test executed against the site; nothing deployed. Publication of this filing and its mirrors follows centrally under Rule 38.

*No grade, tally, verdict, approval, permission, or expenditure changed by this cross-walk. Two records were created at Calvin's standing direction (APR-009's sprint): the sprint record and this cross-walk; the glossary and design register are project record files, not approvals.*
