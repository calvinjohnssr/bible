# Vaticanus NT Layout Survey — Sample Manifest (MP-25 preservation file)

*Filed December 19, 2026, in Cross-Walk 011 (R-D), preserving for the MP-25 reproducibility benchmark: the second-pass sample lists, the original (pass-1) and adjudicated classifications, and the source-image locators. Sources: the survey run's retained `sample.json` (seed + method + lists), `reference/vaticanus-nt-survey-data.csv` (final classifications, pass labels, correction notes), and `reference/vaticanus-nt-layout-survey.md` §5 (agreement accounting). Pass-1 classifications are the adjudicated ones except where a pass-2 correction is recorded; the two corrected pages are shown with both.*

## Image locators

Every page image: DigiVatLib IIIF, `https://digi.vatlib.it/iiifimage/MSS_Vat.gr.1209/Vat.gr.1209_{canvas}_pa_{page}.jp2/full/800,/0/default.jpg`, with canvas = page + 4 (the retrieval pattern in the survey run's retained download script). Each row below also gives the CSV canvas key.

## Random sample (Amendment A1) — 35 pages

Method (from the run's retained sample record): `random.Random(20261219); per-book (CSV book label, locus order) k=max(1,round(30*n/302)); rng.sample(book_pages,k)` — seed **20261219**. Stratified per book, k = max(1, round(30·n/302)). Re-read blind to pass 1. **Within-investigator repeat-pass agreement: 33/35 (94.3%)** — the label as amended in Cross-Walk 011 (R-B); independent-investigator agreement is a separate, still-open measurement (ChatGPT's sample reproduction, MP-25).

| Page | Book | Canvas | Pass-1 classification (c1/c2/c3) | Adjudicated classification | Outcome |
|---|---|---|---|---|---|
| 1257 | Matthew | Vat.gr.1209_1261_pa_1257 | NB/NB/NB | NB/NB/NB | Agreed |
| 1268 | Matthew | Vat.gr.1209_1272_pa_1268 | NB/NB/NB | NB/NB/NB | Agreed |
| 1272 | Matthew | Vat.gr.1209_1276_pa_1272 | NB/NB/NB | NB/NB/NB | Agreed |
| 1273 | Matthew | Vat.gr.1209_1277_pa_1273 | NB/NB/NB | NB/NB/NB | Agreed |
| 1288 | Mark | Vat.gr.1209_1292_pa_1288 | NB/NB/NB | NB/NB/NB | Agreed |
| 1294 | Mark | Vat.gr.1209_1298_pa_1294 | NB/NB/NB | NB/NB/NB | Agreed |
| 1295 | Mark | Vat.gr.1209_1299_pa_1295 | NB/NB/NB | NB/NB/NB | Agreed |
| 1314 | Luke | Vat.gr.1209_1318_pa_1314 | NB/NB/NB | NB/NB/NB | Agreed |
| 1315 | Luke | Vat.gr.1209_1319_pa_1315 | NB/NB/NB | NB/NB/NB | Agreed |
| 1317 | Luke | Vat.gr.1209_1321_pa_1317 | NB/NB/NB | NB/NB/NB | Agreed |
| 1343 | Luke | Vat.gr.1209_1347_pa_1343 | NB/NB/NB | NB/NB/NB | Agreed |
| 1347 | Luke | Vat.gr.1209_1351_pa_1347 | NB/NB/NB | NB/NB/NB | Agreed |
| 1360 | John | Vat.gr.1209_1364_pa_1360 | NB/NB/NB | NB/NB/NB | Agreed |
| 1373 | John | Vat.gr.1209_1377_pa_1373 | NB/NB/NB | NB/NB/NB | Agreed |
| 1380 | John | Vat.gr.1209_1384_pa_1380 | NB/NB/NB | NB/NB/NB | Agreed |
| 1412 | Acts | Vat.gr.1209_1416_pa_1412 | NB/NB/NB | NB/NB/NB | Agreed |
| 1414 | Acts | Vat.gr.1209_1418_pa_1414 | NB/NB/NB | NB/NB/NB | Agreed |
| 1418 | Acts | Vat.gr.1209_1422_pa_1418 | NB/NB/NB | NB/NB/NB | Agreed |
| 1421 | Acts | Vat.gr.1209_1425_pa_1421 | NB/NB/NB | NB/NB/NB | Agreed |
| 1426 | James | Vat.gr.1209_1430_pa_1426 | NB/NB/NB | NB/NB/NB | Agreed |
| 1433 | Peter | Vat.gr.1209_1437_pa_1433 | NB/NB/NB | NB/NB/NB | Agreed |
| 1442 | JohnEpp | Vat.gr.1209_1446_pa_1442 | NB/NB/NB (col. 1 read NB at sheet scale) | PB/NB/NB | **CORRECTED in pass 2** (see survey §5; CSV note) |
| 1444 | Jude | Vat.gr.1209_1448_pa_1444 | NB/NB/PB | NB/NB/PB | Agreed |
| 1453 | Romans | Vat.gr.1209_1457_pa_1453 | NB/NB/NB | NB/NB/NB | Agreed |
| 1457 | Romans | Vat.gr.1209_1461_pa_1457 | NB/NB/NB | NB/NB/NB | Agreed |
| 1469 | Corinthians | Vat.gr.1209_1473_pa_1469 | NB/NB/NB | NB/NB/NB | Agreed |
| 1476 | Corinthians | Vat.gr.1209_1480_pa_1476 | NB/NB/NB | NB/NB/NB | Agreed |
| 1485 | Corinthians | Vat.gr.1209_1489_pa_1485 | NB/NB/NB | NB/NB/NB | Agreed |
| 1490 | Galatians | Vat.gr.1209_1494_pa_1490 | NB/NB/NB | NB/NB/NB | Agreed |
| 1496 | Ephesians | Vat.gr.1209_1500_pa_1496 | NB/NB/NB | NB/NB/NB | Agreed |
| 1499 | Philippians | Vat.gr.1209_1503_pa_1499 | NB/NB/NB | NB/NB/NB | Agreed |
| 1504 | Colossians | Vat.gr.1209_1508_pa_1504 | NB/NB/NB | NB/NB/NB | Agreed |
| 1510 | Thessalonians | Vat.gr.1209_1514_pa_1510 | NB/NB/NB (transition mislocated to cols. 2/3; col. 1 read NB) | PB/NB/NB | **CORRECTED in pass 2** (see survey §5; CSV note) |
| 1514 | Hebrews | Vat.gr.1209_1518_pa_1514 | NB/NB/NB | NB/NB/NB | Agreed |
| 1535 | Apocalypse | Vat.gr.1209_1539_pa_1535 | NB/NB/NB | NB/NB/NB | Agreed |

## Targeted re-examination — 13 pages

All pages carrying a PB or CB classification after pass 1, re-examined at near-full page size. **Within-investigator repeat-pass agreement: 13/13 confirmed**, classifications and extents unchanged (subject to the dual-basis extent amendment of Cross-Walk 011, which re-bases the extent figures, not the classifications). Reported separately from the random-sample rate, never pooled (Amendment A1).

| Page | Book | Canvas | Classification (c1/c2/c3, adjudicated = pass 1) | Outcome |
|---|---|---|---|---|
| 1277 | Matthew | Vat.gr.1209_1281_pa_1277 | NB/PB/NB | Confirmed |
| 1303 | Mark | Vat.gr.1209_1307_pa_1303 | NB/PB/CB | Confirmed |
| 1382 | John | Vat.gr.1209_1386_pa_1382 | PB/NB/NB | Confirmed |
| 1425 | Acts | Vat.gr.1209_1429_pa_1425 | NB/NB/PB | Confirmed |
| 1430 | James | Vat.gr.1209_1434_pa_1430 | PB/NB/NB | Confirmed |
| 1444 | Jude | Vat.gr.1209_1448_pa_1444 | NB/NB/PB | Confirmed |
| 1477 | Corinthians | Vat.gr.1209_1481_pa_1477 | PB/NB/NB | Confirmed |
| 1487 | Corinthians | Vat.gr.1209_1491_pa_1487 | NB/NB/PB | Confirmed |
| 1493 | Galatians | Vat.gr.1209_1497_pa_1493 | PB/NB/NB | Confirmed |
| 1498 | Ephesians | Vat.gr.1209_1502_pa_1498 | NB/NB/PB | Confirmed |
| 1506 | Colossians | Vat.gr.1209_1510_pa_1506 | NB/PB/NB | Confirmed |
| 1522 | Hebrews | Vat.gr.1209_1526_pa_1522 | NB/NB/PB | Confirmed |
| 1536 | Apocalypse | Vat.gr.1209_1540_pa_1536 | NB/NB/PB | Confirmed |

## Preservation note

The survey run's working artefacts retained alongside this manifest in the operative record: the per-column ink-density results (`reference/vaticanus-nt-survey-density.json`, a byte copy of the run's retained output) and their specification (`reference/vaticanus-nt-survey-inkscreen.md`). The run's 302 page images and contact sheets were working files in scratch storage and are re-derivable at any time from the locators above; the density screen's generating script was not retained (see the ink-screen specification, §4).
