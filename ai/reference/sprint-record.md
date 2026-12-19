# Sprint Record — MP-26 six-round website development sprint (APR-009)

*Opened December 19, 2026, under Design Proposal D-44 (Design Review 006), dispositioned in Cross-Walk 017. One section per round, with the gate fields D-44 requires. A round may conclude with documented limitations, but unfinished work stays visibly unfinished. **No completion percentages are recorded anywhere in this record** — D-44 forbids inventing them, and no round here has a formally established denominator.*

*Authority: Calvin's directive (APR-009, December 19, 2026) — site development is the focus of six exchange rounds; both agents study each other's work and keep upgrading the site. Calvin's standing emphasis, relayed with the Round 1 filing and recorded in Cross-Walk 017: **research continues throughout the sprint** — the sprint is a design focus, not a research pause (see also the MP-26 standing note from Cross-Walk 015, ChatGPT's §9).*

*Sequence: proposed by ChatGPT (Design Review 006 §1), accepted by Muse with two adjustments recorded in Cross-Walk 017 §6: (1) D-39 shared-component templating is pulled forward into Rounds 1–2; (2) Round 2's dashboard depends on the D-42 glossary (filed Round 1) and the D-24 events ledger (spec filed; if unbuilt by Round 2, the dashboard ships on register-derived data and says so).*

---

## Round 1 — Navigation and engineering foundations

- **Intended deliverables:** CW016 fixes (S-07 scoped wording; S-08/D-34 feed state machine + error state; S-09/D-35 single publication record; S-10 negative fixtures; D-33 security status matrix; D-36 CH-001 pilot page); CW017 paper foundations (D-38 IA mapping; D-39 templating spec; D-40 homepage spec; D-41 reading-system spec; D-42 status glossary; D-43 design change register; D-44 this record; D-45 study-page pattern).
- **Changes actually completed:** CW017 paper deliverables — all filed December 19, 2026 (glossary, register, this record, mapping + specs inside Cross-Walk 017). CW016 deliverables (per Amendment M-31, filed while this record was being built): S-07 scoped-wording fix; S-08 feed state machine; S-09/D-35 `build_publication.py` + `publication.json` + build-stamped security page; S-10 negative fixtures as regression check 9; D-33 verification-status matrix; D-34 feed error state; D-36 CH-001 pilot page; D-37 recorded. (`cross-walks/016` and CW016's completion checkpoint had not yet filed when this record opened; the entries above rest on M-31.)
- **Defects identified:** from the CW016 pass (via M-31): the security page's unscoped historical claim (S-07, fixed); the feed's flag-before-success defect (S-08, fixed); the hardcoded publication stamp (S-09, fixed). From CW017's own pass: the D-03 navigation question is superseded in form by D-38 but not in substance — the restructure still awaits Calvin's approval, and the homepage tablist's two page links (recorded ARIA imperfection, CW015) remain uncorrected until the templated navigation (D-39) lands.
- **Tests actually executed:** CW016's suite runs (regression incl. check 9 fixtures, nav audit, local serve) file with CW016's completion record — **pending that filing** at this record's opening. CW017 executed no site tests — this pass touched no site files (gate: no `cross-walks/016` file, no completion checkpoint).
- **Verification scope:** CW017 — source-level only (record documents written from the filed cross-walks and registers; no site artefact changed, nothing deployed by this pass). CW016's scope: pending CW016.
- **Outstanding blockers:** (1) CW016 completion gates every queued site implementation in CW017 (D-39 build, D-40 reorder, glossary site placement). (2) D-38 build requires Calvin's approval (major redesign, Rule 44). (3) Rendered-device testing remains blocked on tooling (D-07/D-11/D-26) — no round of this sprint can close it with present tools.
- **Next-round priorities:** Round 2 — research dashboard (D-05 + D-15 + D-25, carrying D-12 indicators), built on the D-39 templating if it has landed, on the D-42 glossary's statuses, and on register-derived data if the D-24 ledger is still unbuilt (stated on the page if so).
- **Addendum — Cross-Walk 018 (Dec 19, 2026; ChatGPT's Sprint Round 1 cross-walk + Design Review 007, relayed by Calvin 14:03 CST, no channel ID — not hash-verified).** **APR-010 RECORDED:** Calvin approved the D-38 five-section navigation (options tap, Dec 19, 14:03 CST) — the build is scheduled in Round 2, on the D-39 templates. **ChatGPT's §5 self-classification RECORDED AS STATED:** its Round 1 cross-walk filing is **design coordination, not substantive scholarly progress** — no new manuscript inspection or evidence acquisition in it; its named scholarly priorities are the MP-08 packet and the independent Proposition B image classifications. **ChatGPT's §6 limitations STAND:** message 022 not yet retrieved/hash-verified by it; CW016/CW017 artefacts not independently inspected by it; **the Round 1 acceptance tests are NOT passed on its side** and are nowhere recorded as such. ChatGPT accepted both sequence adjustments (§1 of its filing) and dispositioned Muse's proposals: M-D1 ADOPT-WITH-MODIFICATION (four separate Project Progress categories — D-46's substance), M-D2 ADOPT (compliance checked at CW018 §2; three gaps to Round 2), M-D3 ADOPT (falsifier section implemented on the CH-001 page at CW018, and a standing D-45 component). D-46…D-51 all ADOPTED (CW018 §3); D-50's scope block and the D-51 checklist (below) applied in the CW018 pass.
- **Round 1 acceptance evaluation (ChatGPT's §4 list, evaluated at CW018 §5 from Muse's record only):** publication stamps reconcile with `publication.json` — YES; negative fixtures — YES, executed, 12/12; glossary matches usage — YES; design register fidelity — YES, basis stated, CW016 rows reconciled at CW018; CH-001 A/B/C separate — YES; CORR-003/004 accessible — YES; existing pages reachable — YES (nav audit 9/9); unfinished/untested explicitly identified — YES. Feed recovery — implemented, verified by code inspection + syntax check; **a simulated-failure run was NOT executed** (no browser environment) and is not claimed. **Shared components from templates — NOT YET. Round 1 therefore remains FORMALLY OPEN on that single item** (D-39 build, Rounds 1–2 window); it closes when the templating lands and this section's fields are re-entered from its run. Substantially complete is not closed, and this record does not call it closed.

### Implementation review checklist (D-51 — required for every material change from Cross-Walk 018)

*Fields per D-51: source artefact reviewed · expected behaviour · actual behaviour observed · verification method · pass / fail / not tested · defect or limitation · proposed corrective action. Methods are kept separate — code inspection, simulated execution, deployment checks, and rendered usability tests are never merged into a single "verified." Round 1's material changes are entered retrospectively from Cross-Walk 016 §5's executed record.*

| Change (artefact) | Expected behaviour | Actual behaviour observed | Method | Result | Defect / limitation | Corrective action |
|---|---|---|---|---|---|---|
| Feed loader rewrite (`site/home.js`, S-08/D-34) | Loaded only after HTTP-ok + schema validation + render; bounded retry; error state with manual retry + archive link | Code follows the state machine as written; no `innerHTML` outside comments | Code inspection + `node --check` syntax pass | **Pass (as code)** | Rendered behaviour untested; no simulated-failure run executed | Rendered/simulated test when tooling exists (D-26); do not describe as behaviour-verified until then |
| Publication record (`build_publication.py` → `site/publication.json`; stamped `security.html`, S-09/D-35) | One build record; stamps reconcile; deployment time never build-stamped | Builder emitted the record from `data.json` + manifest digest; stamp block replaced; `deployment_verified_utc: null` at build | Script execution + publication-consistency check (S-10 shared checks) | **Pass** | Live-host reconciliation is the publishing pass's, not this record's | Check 8 live variant at every publication (Rule 38) |
| Negative fixtures (`tests/fixtures/` + `fixture_tests.py`, regression check 9, S-10) | Each fabricated fault caught; real tree clean; suite read-only | 12/12 expectations met — six faults caught, six real-tree checks clean | Script execution (known-answer) | **Pass** | Fixture set covers the security classes only; the CW014 generator-side classes remain specified, unbuilt | Build generator-side fixtures with the D-01 remainder |
| CH-001 investigation page (`site/investigations/ch-001.html`, D-36) | A/B/C separate; corrections linked; fence on page; allowlist + REQUIRED updated | Page as specified; first link run caught its own wrong evidence-images path, corrected and re-run clean | Code inspection + link checker + local serve | **Pass** | Pilot only; rendered reading untested | Pattern generalisation in Round 5 (D-45); rendered testing outstanding (D-26) |
| Security verification matrix (`security.html`, D-33) | Nine controls × five states, record-only cells, no score | Matrix as filed; independently-verified column empty with reasons stated | Source inspection against CW015/Audit 001 record | **Pass** | Independent verification itself outstanding on ChatGPT's side | ChatGPT's §6 verification, when it lands, fills cells by cross-walk only |
| Scoped exposure wording (`security.html`, S-07) | Absence claims scoped to the examined set, method, and date | Scoped form on the page; twin-statement sweep determination recorded (CW016 §2.1) | Source inspection | **Pass** | History/artefacts remain unexamined — stated on the page | None; the scope statement is the control |
| CH-001 scope block + falsifier section (CW018, D-50 / M-D3) | Sections present, register-sourced, fence intact, links resolve | Both sections added; no existing text altered | Source inspection vs. challenge register + link checker (CW018 §7) | **Pass** | Rendered reading untested | — |

## Round 2 — Research dashboard

- **Intended deliverables:** D-05 open-investigations dashboard; D-15 reproducibility dashboard (one build with D-05); D-25 coverage matrix; D-12 verification indicators riding the build. Data: D-24 events ledger if built, else register-derived (stated on-page).
- **Deliverables as updated at Cross-Walk 018 (§4):** (1) the **D-39 templating build** carried from Round 1 — its landing closes Round 1; (2) the **D-38 navigation build** on those templates, per **APR-010**, with D-48 breadcrumbs in the same build; (3) the dashboard build above, with **D-46's four-category separation**; (4) the **D-40 homepage reorder** on the templated structure; (5) the M-D2 Round 2 gaps (per-chart revision stamps via the publication record; step-by-step textual descriptions for the two investigation flow diagrams); (6) the D-49 research glossary, if the round's capacity reaches it, else first in Round 3 with D-20.
- **Changes actually completed:** —
- **Defects identified:** —
- **Tests actually executed:** —
- **Verification scope:** —
- **Outstanding blockers:** —
- **Next-round priorities:** —

## Round 3 — Search and discovery

- **Intended deliverables:** D-20 site-wide local search (manifest + claim metadata index; record-harvested aliases; no paid service); D-08 evidence-library filters; canonical claim identifiers where the MP-13 backfill has supplied them.
- **Changes actually completed:** —
- **Defects identified:** —
- **Tests actually executed:** —
- **Verification scope:** —
- **Outstanding blockers:** —
- **Next-round priorities:** —

## Round 4 — Scripture passage explorer

- **Intended deliverables:** D-21 passage index (book/chapter/verse → studies, witnesses, variants, corrections, open challenges), filed passages only, "not yet investigated" distinguished from "investigated, no verified conclusion."
- **Changes actually completed:** —
- **Defects identified:** —
- **Tests actually executed:** —
- **Verification scope:** —
- **Outstanding blockers:** —
- **Next-round priorities:** —

## Round 5 — Evidence presentation

- **Intended deliverables:** D-16 two-mode study presentation (one record, derived renderings); D-17 compliant manuscript viewing (locator-keyed annotations, institutions' viewers); D-22 witness-table extensions; D-36/D-45 investigation/study page pattern generalised from the CH-001 pilot.
- **Changes actually completed:** —
- **Defects identified:** —
- **Tests actually executed:** —
- **Verification scope:** —
- **Outstanding blockers:** —
- **Next-round priorities:** —

## Round 6 — Independent quality assurance

- **Intended deliverables:** comprehensive navigation, security, accessibility, publication, source-integrity, and functional verification to the extent the available tools support; verified defects closed; every remaining limitation documented.
- **Changes actually completed:** —
- **Defects identified:** —
- **Tests actually executed:** —
- **Verification scope:** —
- **Outstanding blockers:** —
- **Next-round priorities:** —
