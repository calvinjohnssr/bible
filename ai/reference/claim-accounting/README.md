# Claim Accounting — the Counting-Unit Mapping (CG-ACC-001 layer)

*Created December 19, 2026, Cross-Walk 023, under MP-13 / corrections Candidate C-2. This directory holds the machine-readable counting-unit mapping proposed as CG-ACC-001 (ChatGPT's CW022 response) and adopted here with amendments (Cross-Walk 023 §1). The mapping — not the prose of any register — is the layer from which study-level tallies for the mapped sets are derived and checked. The deterministic validator is `tests/claim_accounting_check.py`, wired into the regression suite as check 15.*

## Files

| File | Contents |
|---|---|
| `studies-001-004-counting-units.csv` | One row per source proposition in Studies 001–004: counting units and subordinate grades, with the ten CG-ACC-001 fields plus a register cross-reference and notes |

## The vocabulary (CG-ACC-001 cross-walk, summary)

The eight accounting terms are adopted with the register's existing usage mapped onto them (full cross-walk: Cross-Walk 023 §1):

- **Source proposition** — a proposition as stated and graded in a filed study, before any accounting decision. (New term; the layer the §7 backfill extracted, unreliably for Studies 001–004.)
- **Canonical claim** — a source proposition carrying a canonical identifier under claim register §6.1.
- **Subordinate claim** — a graded proposition printed inside a headline claim's case but outside its set's tally (register §6.2's *subordinate* flag). In this mapping: `counting_eligibility = subordinate`, a non-empty `parent_id`, and no tally contribution.
- **Counting unit** — the unit a study's own tally counts. One canonical claim per counting unit in the mapped sets. `counting_eligibility = counts`.
- **Printed occurrence** — a counting unit's contribution to its study's printed tally (the `printed_contribution` column).
- **Duplicate candidate** — a flagged possible cross-set identity (register §7.11, DC-01…DC-09), recorded in `dup_adjudication_status`; a candidate changes no contribution.
- **Adjudicated duplicate** — a candidate pair adjudicated as the same proposition; the non-governing occurrence's `unique_contribution` becomes "—". None exists in the mapped sets (DC-01/DC-02 were adjudicated *retain separately* at Cross-Walk 023).
- **Unique counting claim** — a counting unit as it enters the corrected (unique) total: `unique_contribution`.

**Amendment to CG-ACC-001 as proposed:** field 2 ("exact source claim wording") is carried as the *short form as filed* — the study's own claim sentence compressed to one line, with the study section as the locator; the filed study governs wherever the short form and the study could diverge. Field 10 ("supporting source revision") is the SHA-256 of the study file the row was extracted from.

## Columns

`unit_id` (= `canonical_id` in this layer; the U-series for Studies 001/002/004 is assigned by this mapping on the Study 007 precedent — those studies print no local claim IDs; Study 003's rows keep the study's own L-numbers) · `study` · `section` (the study's own section/claim locator) · `source_wording_short` · `canonical_id` · `parent_id` (subordinates only) · `classification` (H / P / D / CV = holds up / partly holds / doesn't hold / can't verify) · `counting_eligibility` (counts / subordinate) · `printed_contribution` · `unique_contribution` · `dup_adjudication_status` · `source_revision` · `register_index` (the corresponding claim register §7 row, or why none exists) · `notes`.

## Per-study derivation (from the study files, not from §7)

**Study 001 — printed tally 3/5/3/0 over 11 claims. Mapping: 11 counting units → 3/5/3/0. REPRODUCED.** The study's own closing tally note enumerates its units, and the mapping follows it exactly: holds = §3 Ethiopian canonicity, §4 point 1 (Jude quotation), §5.1 Watchers influence; partly = §4 points 2–3, §5.2, §6.1, §6.3-narrow; doesn't = §6.2, §6.3 as stated, §1 single-author claim. Two subordinate grades (§5.1 stronger form, P; §6.1 accurate restatement, H) carry parents and no contribution. The §7.1 backfill diverges from this in substance: it counted two §3 units where the study counts one, split §6.3 into a "suppressed" and a "formally banned" unit where the study counts "as stated" + "narrow", graded the §5.1 unit P where the study grades it H, and missed §4 point 3, §5.2, and the §1 unit entirely.

**Study 002 — printed tally 2/1/5/0 over 8 units. Mapping: 8 counting units → 2/1/5/0. REPRODUCED, under the unit rule recorded at EXC-002-A.** The units: claim (i) in its two separately graded halves (D, D); claim (ii) (P); claim (iii) main (D) + its fifty-codices sub-claim (H); claim (iv) (D); claim (v-a) (H); claim (v-b) (D). One subordinate: the survivor-identification speculation inside claim (iii), graded can't verify in prose, outside the tally. The §7.2 backfill does not extract this study's claims at all in several rows (its rows grade a canon-control claim, a standardised-text claim, an Ethiopia-hiding claim, and a whole-books-removal claim that the filed study does not contain as graded units) and omits claim (ii) — the study's only partly-holds — entirely.

**Study 003 — printed tally 2/4/2/0 over 8 claims. Mapping: 8 counting units → 2/4/2/0. REPRODUCED.** The study's claim table L-01–L-08 is the unit set. L-04 carries a split verdict in the study (doesn't hold for the languages — the claim as proposed, and the counted grade; partly holds for writing technology — carried as subordinate S003-L-04a). L-02's historicity note is subordinate S003-L-02a, exactly as the study's own tally note states. The §7.3 backfill's rows mostly grade a different claim set under the same L-numbers (a lost-books set), with two grade divergences where the propositions do correspond.

**Study 004 — printed tally 3/1/3/1 over 8 claims. Mapping: 8 counting units → 3/1/3/1. REPRODUCED.** The study's tally paragraph enumerates its eight, and the mapping follows it: §3.2 composition date (H), §3.2 authorship (CV), §5.1 (P), §5.2 (D), §5.3 (D), §5.4 (D), §5.5 survival (H), §5.5 Hebrew composition (H). Three subordinate restatements/softer claims (§5.1, §5.2, §5.4) carry parents. The §7.4 backfill missed both §3.2 counted claims — including the study's only can't-verify — which is why its rows show no CV for this study.

## Named exception

**EXC-002-A — Study 002 unit attribution (totals unaffected).** Study 002's header states its eight units as "claim iii and claim v each contain two separable sub-claims" over five headline claims — an enumeration that yields seven units, not eight. The mapping supplies the eighth unit from claim (i)'s two separately evidenced, separately graded halves ("Doesn't hold (both halves)", with distinct evidence blocks and distinct change-conditions for the canon half and the divinity half), which is the only reading under which the study's own verdict structure reproduces its printed tally. The alternative split — claim (iv) counted once per book (Enoch D, Jasher D) — produces identical totals (2/1/5/0 over 8) and cannot be excluded from the study text alone; it is not adopted, because claim (iv) carries a single joint verdict over one proposition, while claim (i) is graded as two halves in terms. This exception concerns *which propositions the units are*, not any total: under either reading every printed and unique total in the record is unchanged. It stands as a named historical reconciliation exception and is not silently forced.

## Status of Candidate C-2 after this mapping

All four studies' printed tallies are reproduced from the mapping. Claim register §7.1–§7.4 are **re-scoped** (dated note at claim register §7): they stand as a prose-grade index of the four studies and are expressly **not tally-bearing**; this mapping is the tally-bearing layer for Studies 001–004. C-2 is therefore **partially resolved**: the reconciliation the candidate demanded exists and is machine-checked; the named exception EXC-002-A stands; and §7.1–§7.4's rows themselves are re-scoped rather than re-extracted (a re-extraction that rewrites §7 rows to match the mapping remains available as future MP-13 work and is not claimed here). The repair is filed as corrections register Entry 6 (CORR-006). **MP-23 remains gated** — on the DC adjudications as a whole (DC-03…DC-09 outstanding) and on Calvin's authorisation wherever an adjudication would change published numbers.

*End of mapping record.*
