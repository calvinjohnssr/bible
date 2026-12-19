# Vaticanus New Testament Layout Survey — Protocol (CH-001, Proposition B)

**Filed:** Dec 19, 2026 (this side), before any survey page was examined under it. **Type:** pre-registered survey protocol. **Purpose:** MP-22 Challenge **CH-001, Proposition B only** — whether the blank column on p. 1303 (after Mark 16:8) is unique within the New Testament portion of Codex Vaticanus (GA 03 / B, BAV Vat.gr. 1209). Proposition A was confirmed at first hand in `reference/vaticanus-mark16-inspection.md`. **Proposition C (scribal knowledge/intention) is expressly not addressed by this survey**; a layout census can neither establish nor refute it. This protocol grades nothing and changes no grade or tally: any consequence for Study 009's S009-M03a / S009-M03b goes through the MP-22 challenge process in Cross-Walk.

The requirements below adopt, point for point, the survey requirements ChatGPT set in BP-MSG-20261219-012 §3 (received via Calvin's relay and adopted by Muse): precise page range, actual denominator, missing-coverage rules, definitions fixed in advance, duplicate-count prevention, and an independent sampling procedure. Uniqueness must not be asserted beyond the surveyed corpus.

## 1. Corpus and page range

- **Source for the range:** the DigiVatLib IIIF manifest for Vat.gr. 1209 (`https://digi.vatlib.it/iiif/MSS_Vat.gr.1209/manifest.json`, 1,555 canvases), whose table of contents (Andrist loci) assigns the New Testament books to manuscript pages as follows: Matthew pp. 1235–1277; Mark pp. 1277–1303; Luke pp. 1304–1349; John pp. 1349–1382; Acts pp. 1382–1425; James pp. 1426–1430; Peter pp. 1430–1437; John (epistles) pp. 1437–1443; Jude pp. 1443–1444; Romans pp. 1445–1461; Corinthians pp. 1461–1487; Galatians pp. 1488–1493; Ephesians pp. 1493–1498; Philippians pp. 1499–1502; Colossians pp. 1502–1506; Thessalonians pp. 1506–1512; Hebrews pp. 1512–1522; Apocalypse pp. 1523–1536.
- **Survey range: manuscript pp. 1235–1536 inclusive = 302 pages.** Canvas check against the manifest (Dec 19, 2026): canvases are keyed `pNNNN` with canvas number = manuscript page + 4 (canvas p0005 = manuscript p. 1; canvas p1307 = p. 1303, as in the Mark dossier); all 302 page labels 1235–1536 are present in the manifest, with no gaps in the label sequence.
- **Two sub-corpora, reported separately and combined:**
  - **Corpus A — the original fourth-century hand: pp. 1235–1522** (Matthew through Hebrews; the original text of the codex breaks off in Hebrews 9:14). 288 pages.
  - **Corpus B — the later supplement bound in the same codex: pp. 1523–1536** (the Apocalypse locus). 14 pages, in a later hand and (to be verified on the images) a different layout. Proposition B as framed in the literature concerns the original codex; Corpus B is surveyed for completeness and reported separately so that no claim silently mixes the two production units.
- **Anchors already verified at first hand:** Mark ends p. 1303 (blank column = p. 1303, column 3); 1 John 5 stands on p. 1441. Both dossiers are prior work, not survey results; p. 1303 is nevertheless classified in this survey like every other page, in sequence, so the census does not exempt its own target.

## 2. Denominator

- Pages: **302** (Corpus A 288 + Corpus B 14), per §1.
- Columns: the New Testament portion of the original codex is written in **three columns per page** (42 lines), giving a nominal Corpus A denominator of 288 × 3 = **864 columns**; Corpus B's column count per page is to be established from its first surveyed page and recorded as a protocol observation, not assumed. The survey report states the **actual** denominator (pages and columns actually classified) and lists every exception found (pages with fewer or more columns, non-text pages, replacement leaves) individually. The nominal figure is never reported as the result.

## 3. Missing, damaged, unreadable pages

- A page whose image cannot be retrieved, or whose columns cannot be classified from the image (damage, illegibility at survey resolution after one full-resolution escalation), is recorded **NOT SURVEYED**, with the reason.
- NOT SURVEYED pages are **excluded from the denominator of classified columns** and are **never counted as negative evidence**: an unexamined page is not a page without a blank column. The report lists every NOT SURVEYED page explicitly.
- A page partly classifiable (e.g., two of three columns readable) contributes its classifiable columns and is flagged PARTIAL.

## 4. Column definitions (fixed in advance)

- **COMPLETELY BLANK:** the column contains no text letters of the main text hand. The following do **not** disqualify a column from COMPLETELY BLANK, but each is recorded when present: show-through from the other side of the leaf; modern stamps, pagination, or archival marks; parchment patches or repairs; ornaments, decorated initials standing alone, or a book subscription/title standing in the column (a subscription is recorded as a flag, since a column carrying only a subscription is layout-blank of text but not featureless — cf. p. 1303 col. 2, which carries the ΚΑΤΑ ΜΑΡΚΟΝ subscription and dotted ornament in its lower part and is therefore PARTIALLY BLANK under this scheme, while col. 3 is the COMPLETELY BLANK comparator).
- **PARTIALLY BLANK:** text ends partway down the column and the remainder carries no text. The blank extent is recorded in line-positions (of the page's line grid, nominally 42) from the last text line to the column foot.
- **NOT BLANK:** text runs to the foot of the column (within one line-position).
- Marginalia, later annotations, and retracing do not make a column blank or unblank; they are flagged when they materially affect classification.

## 5. Book transitions

- Every page on which a book ends or begins (per the §1 loci, and as observed) is flagged **TRANSITION**. Blanks at book transitions are the comparison class for the Mark 16 blank: a blank column elsewhere that is *not* at a transition would weigh differently from one that is, and the report separates the two classes.

## 6. Duplicate-count prevention

- Each page is classified **once**, keyed by its canvas identifier (`Vat.gr.1209_NNNN_pa_PPPP`), and recorded under the manuscript page number written on the leaf where visible, else by canvas order. The data file is append-only per page; a re-examination (escalation or second pass) is recorded as a separate, labelled pass against the same key, never as a second page.

## 7. Method

- Images: DigiVatLib IIIF, moderate resolution (width ≈ 700–1000 px) — sufficient for column classification (text presence/extent), which is a layout judgement, not a transcription. Any column ambiguous at survey resolution is escalated to the full-resolution image and re-classified from it; the escalation is recorded.
- An automated ink-density measurement per column band may be used as a **screening aid** to flag candidate blank/partial columns; it decides nothing by itself. Every classification in the data file rests on a visual reading of the page image (singly or in contact sheets whose per-page size keeps columns legible), and every screened candidate is visually confirmed or rejected.
- Results are banked incrementally to the survey data file (`reference/vaticanus-nt-survey-data.csv`) range by range, with checkpoints at least every 10 minutes, so an interrupted run resumes from banked data.

## 8. Independent sampling (second pass)

- After the first pass, a **random 10% sample of surveyed pages** (drawn by a stated pseudo-random procedure with its seed recorded in the report, stratified to include at least one page per book where the book's length allows) is re-examined from the page images without reference to the first-pass classifications during the re-reading. The **agreement rate** (pages whose full column classification matches the first pass) is reported, and every disagreement is resolved from the full-resolution image and recorded as a correction with its cause.

### Amendment A1 (2026-12-19, adopted via Cross-Walk 010 from ChatGPT's protocol review relayed 12:50 CST)

1. **Reproducible seed.** The random sample is drawn with Python's `random.Random(SEED).sample()` over the sorted list of surveyed page numbers, with **SEED = 20261219**, stratified per §8 (at least one page per book where the book's length allows; any stratification adjustments are listed in the report). Anyone re-running the stated procedure with the stated seed over the stated page list regenerates the identical sample.
2. **Targeted supplement, separately reported.** In addition to the random sample, every unusual or ambiguous column (all columns classified PB or CB in pass 1, plus every column escalated for ambiguity) is re-examined at full page size. Agreement for these targeted cases is reported **separately** from the random-sample agreement rate. The two rates are **never pooled** into a single figure anywhere in the survey's reporting.

### Amendment A2 (2026-12-19, adopted via Cross-Walk 011 from ChatGPT's recommendations R-A and R-B in BP-MSG-20261219-015)

1. **Dual-basis extents.** §4 as filed defined the PARTIALLY BLANK extent "from the last text line," while the survey report as filed stated its extents as "below the last writing" — and the filed figures in fact followed the last-writing basis for twelve of the fifteen rows and the last-text-line basis for one (p. 1303, col. 2; the remaining two rows coincide on both bases). From this amendment forward, every partially blank extent is recorded and reported on **both bases** — *from the last text line* and *from the last ink (subscription, ornament, or note)* — and the survey report and data file have been amended to carry both, with the originally filed basis identified per row (Survey Amendment S1; CORR-004). The completely-blank classification is unaffected: it turns on the absence of text letters, not on any extent.
2. **Agreement labelling.** A second pass by the same investigator is reported as **within-investigator repeat-pass agreement**. The label "independent" attaches to the sampling and to a re-reading blind to the first-pass classifications; it does not make the rate an independent-*investigator* agreement rate. Independent-investigator agreement requires a second investigator's own classifications (for this survey: ChatGPT's sample reproduction, open under MP-25).

## 9. Status vocabulary and fencing

- Page status: SURVEYED / PARTIAL / NOT SURVEYED. Proposition B status after the survey is stated **only over the classified corpus**: "established for the surveyed corpus (N of 302 pages, M of ~906 columns)" or "still open," with the missing coverage named. No sentence in the report asserts uniqueness over pages not classified.
- Corpus A and Corpus B results are stated separately before any combined statement.
- Proposition C is untouched by any outcome of this survey, and the report says so.

*Protocol ends. Execution results are filed separately in `reference/vaticanus-nt-layout-survey.md` with its data file.*
