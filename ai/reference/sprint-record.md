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

## Round 2 — Research dashboard

- **Intended deliverables:** D-05 open-investigations dashboard; D-15 reproducibility dashboard (one build with D-05); D-25 coverage matrix; D-12 verification indicators riding the build. Data: D-24 events ledger if built, else register-derived (stated on-page).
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
