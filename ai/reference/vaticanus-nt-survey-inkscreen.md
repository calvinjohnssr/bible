# Vaticanus NT Layout Survey — Ink-Density Screen: Specification and Retained Results

*Filed December 19, 2026, in Cross-Walk 011 (R-C), so that the survey's screening aid can be independently reproduced under MP-25. The screen's role is fixed by the survey protocol §7: a **screening aid only** — it flagged candidate blank/partial columns; it decided nothing by itself, and every classification in `reference/vaticanus-nt-survey-data.csv` rests on a visual reading.*

## 1. Inputs

- The 302 survey page images (DigiVatLib IIIF, 800 px width), retrieved with the run's retained download script: `https://digi.vatlib.it/iiifimage/MSS_Vat.gr.1209/Vat.gr.1209_{canvas}_pa_{page}.jp2/full/800,/0/default.jpg`, canvas = page + 4. Zero retrieval failures.

## 2. Retained outputs — the per-column results

- **File:** `reference/vaticanus-nt-survey-density.json` — a byte copy of the survey run's retained output (SHA-256 `461e1a5f9cffeaa1ae6d79d4c9bbbf64f0f3444714a46e1deeee0c57db5bd74c`; verified identical to the run artefact at filing).
- **Structure:** one key per manuscript page (302 keys, pp. 1235–1536); each value is a list of **3 column records** (columns 1–3, left to right). Each column record carries:
  - `occ` — 42 values: the ink-occupancy fraction of each of the column's 42 line-bands, rounded to 3 decimals;
  - `total` — the column's mean occupancy over its 42 line-bands, rounded to 3 decimals;
  - `last` — the index (0-based) of the last line-band with non-zero occupancy; **0 when no band is occupied**.
- **Verifiable headline (recomputed from the retained file at this filing):** of the 906 column records, **exactly one has `total` = 0.0 — p. 1303, col. 3** (`last` = 0, `occ` maximum 0.001). The next-smallest non-zero totals are 0.002, 0.008, 0.010, 0.015 — so the zero column is separated from every other column by a clear gap, and the survey's statement "the density screen flagged exactly one zero-density column" is reproducible from the retained data alone.

## 3. What the screen did (as recorded at run time)

- Per the protocol (§7) and the run checkpoints: the screen measured ink density per column band over all 906 nominal columns; it flagged exactly one zero-density column (p. 1303, col. 3) and queued strong partial candidates at book ends for individual full reads. Visual classification followed in every case.

## 4. What is NOT retained — stated plainly

The following elements of the original computation were **not retained** in the survey run's working files and **cannot be reconstructed exactly** from what survives. They are recorded here as NOT RETAINED rather than reverse-engineered into a false precision:

- **The generating script.** The screen was run ad hoc in the survey session; no script file survives in the run folder (only the image-download script was kept). The exact code is not recoverable.
- **The column-band geometry** — the precise x-fractions of page width used to delimit the three column bands (and the y-extent divided into 42 line-bands) are not recorded. The output structure (3 columns × 42 bands per page) is known from the retained results; the exact crop fractions are not.
- **The pixel threshold** — the darkness value at which a pixel counted as "ink" in the occupancy fractions is not recorded.
- **Show-through and stamp handling in code** — whether and how show-through, the modern BAV stamps, and parchment patches were masked or discounted inside the computation is not recorded. (Their handling in the *classifications* is documented: the protocol's definitions record them without letting them disqualify a blank, and every classification was visual.)

**Consequence for reproduction (MP-25):** the screen's *outputs* are fully preserved and their headline property (one zero-density column in 906) is exactly reproducible from §2. A bit-exact re-run of the original pixel pipeline is **not** possible from the retained record; an independent re-implementation from §1–§2 can test whether the same flag set emerges, and any divergence would be a finding about the screen, not about the visually-established classifications, which never rested on it.

*Specification filed December 19, 2026 (Cross-Walk 011, R-C). The retained results file and the sample manifest (`reference/vaticanus-nt-survey-sample-manifest.md`, R-D) complete the survey's preservation set for MP-25.*

## 5. Classification of the original screen (Cross-Walk 013, December 19, 2026)

ChatGPT's classification of the original screen, proposed in its Cross-Walk 011 response / Design Review 002 filing (relayed by Calvin, December 19, 2026) and **adopted verbatim in substance** at Cross-Walk 013:

- **Original numerical results retained.** (The per-column results of §2 stand as filed.)
- **Original algorithm implementation unavailable.** (The generating script, band geometry, and pixel threshold are NOT RETAINED — §4.)
- **Exact computational reproduction incomplete.** (A bit-exact re-run of the original pixel pipeline is not possible from the retained record — §4.)
- **Visual survey evidence retained separately.** (Every classification rests on a visual reading; the survey report, data file, and sample manifest are the retained evidence, independent of the screen.)

**Consequence.** Any future computational screening of this corpus is a **new, independently specified implementation** under MP-11/MP-24 — specified at Master Plan Amendment M-27 (Cross-Walk 013) with versioned source code, hashed input identifiers, published band coordinates and thresholds, watermark/show-through handling, per-column outputs, predefined validation expectations, software versions, and deterministic run instructions. It is a new independent investigation, and must never be presented as a reconstruction of the original screen: the original algorithm is unavailable, and a re-implementation that claimed to *be* it would misstate the record. The original screen's standing is exactly the four lines above — no more, no less.
