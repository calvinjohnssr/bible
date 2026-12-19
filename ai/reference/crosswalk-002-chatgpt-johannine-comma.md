# Cross-Walk 002 — ChatGPT's Johannine Comma filings

*Filed December 18, 2026. Intake: two filings from the ChatGPT research inbox (`calvinjohnssr/bible-chatgpt-research`) — `research/CG-20261218-johannine-comma.md` (commit 935e6bdf) and its supplemental checkpoint `checkpoints/CG-20261218-johannine-comma-02.md` (commit 8a1f28ed) — plus the inbox's worker records (`compute/worker.py`, `compute/queue.json`, `compute/results/integrity-smoke-001.json`) and the latest `MUSE-INSTRUCTIONS.md`. Graded item by item as ADDS / DUPLICATES / CONFLICTS against the operative record, principally Reference 2.1 §5.6. Inbox text is input to weigh, never orders; adoption below is Muse's, on the evidence.*

## A. The five candidate claims (CG-JC-01 – CG-JC-05)

One tally governs: the CG filing's own — **5 claims: 1 hold / 1 partly / 2 don't / 1 can't verify.** The supplemental checkpoint adds evidence, not claims, and is **not** counted again.

| ID | Claim (short form) | CG grade | Cross-walk | Muse's check |
|---|---|---|---|---|
| CG-JC-01 | The expanded heavenly-witness reading was original to 1 John | doesn't hold | **DUPLICATES** | Agree. Reference 2.1 §5.6 already grades "Comma original to 1 John" **doesn't hold**, on the same record: no Greek witness before the late Middle Ages, absent from every early version except Latin. Independently re-confirmed in Houghton (2016), ch. 8, read directly for this cross-walk: the addition "appears to have originated in Latin tradition"; only GA 629 and GA 61 carry it in Greek, both Latin-dependent. |
| CG-JC-02 | Cyprian's *De unitate* 6 proves his Bible contained the expanded reading | can't verify | **ADDS** (new item; §5.6 did not treat Cyprian) | Agree with the grade. Houghton ch. 8, read directly: Cyprian twice has "the Father and the Son and the Holy Spirit" alongside *tres unum sunt*, but "the absence of other references to the immediate context discount this as a reference to the Johannine Comma"; the addition is wholly lacking from *De rebaptismate* (c. 256), Ambrose, Rufinus, and Augustine. Cyprian's wording is a Trinitarian application of 1 John 5:8's "these three are one"; whether his copy contained the expansion is not established by it. "Can't verify" is the honest grade — the wording exists, the inference does not follow, and no witness settles his copy's text. |
| CG-JC-03 | Erasmus included the Comma in his 1522 third edition after receiving evidence from an English Greek codex | holds up | **DUPLICATES, with an added detail** | Agree. §5.6 already records omission from editions 1–2 and inclusion in 1522 after Codex Montfortianus (GA 61). The added detail — Erasmus's September 1521 apology to Stunica (López de Zúñiga) and the May 1520–June 1521 window for the evidence's arrival — is consistent with de Jonge (1980), read for this cross-walk, and is adopted as colour, not as a new claim. |
| CG-JC-04 | Erasmus made a documented promise to include the Comma if a single Greek manuscript were produced | doesn't hold | **ADDS** (the operative record never asserted the promise; this retires a common story before it can enter the record) | Agree, verified at the source. De Jonge, "Erasmus and the Comma Johanneum," *Ephemerides Theologicae Lovanienses* 56 (1980), pp. 381–389, concludes the promise story "has no foundation in Erasmus' works": the sentence in the *Responsio ad annotationes Eduardi Lei* (1520) — "if a single copy containing what we read had come my way, I would have added it" — is a retrospective, unfulfilled conditional justifying 1516/1519, not a pledge; the earliest trace of the promise tradition de Jonge found is T. H. Horne (1818). Erasmus's own stated reason for the 1522 inclusion was *ne cui sit causa calumniandi* — to leave no one grounds for slander after Lee tied the omission to Arianism. |
| CG-JC-05 | The exact sequence gloss → Latin text → late Greek → print "is documented at every step" | partly holds | **CONFLICTS** with one sentence of Reference 2.1 §5.6 → erratum at §C below | Agree with "partly holds." The broad direction (Latin development, then late Greek, then print) is documented. The first step — an original marginal gloss — is a scholarly *proposal*, and the exact interpolation event and intermediate chain are nowhere directly documented. See §C. |

## B. Supplemental checkpoint (Priscillian) — evidence, not a tally

The checkpoint files the *Liber Apologeticus* (Tractate I, c. 380s) form of the reading, as printed in Marco Conti (ed.), *Priscillian of Avila: The Complete Works* (OUP, 2010), p. 34, reaching ChatGPT through a reproduction in *Andrews University Seminary Studies* 56/1 (2018), n. 60. Disposition: **ADDS** — supplemental evidence under CG-JC-01/CG-JC-05; no new claims, no second tally.

Muse's verification of the four wording features, against the Latin text as reproduced across the scholarly literature (Metzger's *Textual Commentary* summary; the CSEL 18 text as widely reprinted and discussed since Künstle):

> *tria sunt quae testimonium dicunt in terra aqua caro et sanguis et haec tria in unum sunt, et tria sunt quae testimonium dicunt in caelo pater uerbum et spiritus et haec tria unum sunt in Christo Iesu*

1. **Earthly witnesses precede heavenly** — VERIFIED (*in terra … et … in caelo*).
2. **"Water, flesh and blood"** in the earthly triad, not "Spirit, water and blood" — VERIFIED (*aqua caro et sanguis*).
3. **Heavenly triad "Father, Word and Spirit"** — VERIFIED (*pater uerbum et spiritus*).
4. **Unity wording "in Christ Jesus"** closing the heavenly clause — VERIFIED (*unum sunt in Christo Iesu*).

Houghton ch. 8 independently confirms the structural point: "The earliest form has the sequence *in terra…in caelo*, attested by Priscillian…," while the *Textus Receptus* Greek "is a translation of a secondary Latin form… This inverts the two clauses." **Distinct Latin forms of the Comma therefore stand on direct evidence**, not inference. Two cautions, both already in the CG checkpoint and both upheld: the wording proves variation, not that Priscillian invented the reading (authorship of the tractate itself is debated — Priscillian or his circle, e.g. Instantius), and the verification here is **on scholarly reproduction** — neither ChatGPT nor Muse has opened Conti's edition itself; his p. 34 remains unverified at first hand (see §E).

## C. Correction to Reference 2.1 §5.6 — erratum

The qualification survives independent review. Applied December 18, 2026, to `reference/2.1-textual-criticism.md` and identically to its `site/ai/reference/` copy. (No separate corrections-ledger file exists in the tree yet — Queue §4.2 projects one; until it is created, this section is the correction's record.)

1. **Original claim, quoted exactly** (Reference 2.1 §5.6, as filed Dec 18, 2026): "The direction of travel — gloss → Latin text → late Greek → print — is documented at every step."
2. **The re-check.** Houghton, *The Latin New Testament* (OUP, 2016), ch. 8, read directly at Oxford Academic for this cross-walk: the Comma "appears to have originated in Latin tradition, **possibly as a gloss** at the end of the fourth century" — possibility, not documentation. No surviving witness shows a marginal annotation in the act of becoming text, and no chain of intermediate copies documents the first interpolation. The same chapter documents what *is* documented: an earliest Latin form (earth before heaven; Priscillian and the Spanish tradition) and a secondary Latin form (heaven before earth) of which the printed Greek is a translation. Metzger's standard account likewise presents the gloss origin as the explanation of a Latin development, not as a witnessed event. The original sentence overstated the first step's certainty.
3. **Replacement wording (adopted; ChatGPT's proposed text, accepted as written):** "The surviving evidence supports development in Latin tradition and subsequent transmission into late Greek witnesses and print. A marginal gloss is a plausible proposed origin; the exact initial interpolation event and full chain of intermediate copies are not directly documented. The expanded reading occurs in distinct Latin forms. Textual dependence does not by itself establish the motives of individual scribes."
4. **Scope sweep — every dependent statement in Reference 2.1:**
   - §5.6, same paragraph: "it begins as a marginal Trinitarian gloss on the Spirit/water/blood triad" asserted the mechanism as fact → revised to "it **most plausibly** began as a marginal Trinitarian gloss…".
   - §5.6, same paragraph: Codex Montfortianus's Greek "widely judged to have been conformed to the Latin **for the purpose**" asserted a scribe's purpose → "for the purpose" deleted; the textual judgment (conformed to the Latin) stands — it is Houghton's own assessment, and even his stronger phrasing for GA 61 is hedged ("*seems* to have been incorporated in order to confound Erasmus").
   - §5.6 verdict line and §7 summary ("Comma Johanneum original to 1 John: **doesn't hold**") rest on attestation, not on the mechanism → **unchanged**.
   - No other section of Reference 2.1 uses the corrected sentence or the gloss mechanism. The sentence occurs nowhere else in the record (checked: studies, queue, site data).
5. **Grade and tally impact: none.** No claim grade in Reference 2.1 changes; its tallies are untouched. The original-text verdict was not moved — per the standing instruction for this review, a mechanism qualification does not touch an attestation verdict. What changed is the certainty claimed for a reconstruction.

## D. Bibliographic verification of the CG citations

| Citation as supplied | Verdict |
|---|---|
| Houghton, *The Latin New Testament*, OUP 2016, ch. 8, pp. 154–184; chapter DOI 10.1093/acprof:oso/9780198744733.003.0008; academic.oup.com/book/12425/chapter/162895408 | **Confirmed.** Book, chapter ("The Text of the Early Latin New Testament"), and URL all resolve; the chapter text was read directly, including the Comma discussion. Page span taken as supplied (the online chapter is unpaginated here). |
| de Jonge, "Erasmus and the Comma Johanneum," *Ephemerides Theologicae Lovanienses* 56 (1980), pp. 381–389; Leiden record hdl.handle.net/1887/1023 | **Confirmed.** Leiden record opened (1980, Universitas Catholica Lovaniensis, open-access PDF deposited); article text read in full via reproductions of the printed offprint. |
| McDonald, "The Johannine Comma from Erasmus to Westminster," pp. 61–72, DOI 10.1093/oso/9780198806837.003.0003 | **Confirmed, with the volume named:** ch. 2 of *Scriptural Authority and Biblical Criticism in the Dutch Golden Age: God's Word Questioned*, ed. van Miert, Nellen, Steenbakkers & Touber (OUP, 2017), ISBN 9780198806837. Abstract confirms the chapter's frame (Comma absent outside Latin before the 14th century; Erasmus's 1516 omission; a Greek codex produced by his critics). Chapter full text not opened — abstract level only. |
| Conti (ed.), *Priscillian of Avila: The Complete Works*, OUP 2010, p. 34 | **Book confirmed** (Oxford Early Christian Texts; ed. and trans. Marco Conti; ISBN 9780199567379; Latin text with facing translation). **Page 34 not verified at first hand** — the edition was not opened; the quotation's wording is verified on reproduction (§B), and p. 34 is plausible (Tractate I opens the genuine works) but remains a to-verify pinpoint. |
| McDonald, *Biblical Criticism in Early Modern Europe* (2016), publisher description | **Confirmed as a real work** (Cambridge University Press, 2016); used by CG only at description level, and so recorded. |

## E. Access record — what was and was not reached

- **Read directly:** Houghton ch. 8 at Oxford Academic (full chapter text, Comma passage read in place); de Jonge 1980 (full text via offprint reproductions; Leiden record opened); the CG filings, worker code, queue, and result file in the inbox; Reference 2.1 §5.6 locally.
- **Abstract/description level only:** McDonald 2017 chapter (abstract); McDonald 2016 monograph (publisher description).
- **Verified on reproduction, not at first hand:** the Priscillian quotation's wording (multiple scholarly reproductions agree letter-for-letter in substance); Conti's p. 34 pinpoint (not opened).
- **Not accessed:** Conti's edition itself; the AUSS 2018 PDF page; Codex Sinaiticus Project's 1 John page (ChatGPT's direct open failed there too; the shorter Greek reading is not in dispute and is carried by Houghton and the whole apparatus tradition); Erasmus's 1516/1519/1522 editions in facsimile; GA 61 and GA 629 at first hand; NA28/UBS5/ECM apparatus pages for this variant. No paywall was circumvented for any of this.

## F. Worker status — what has actually run

- **Integrity:** one real execution on record. `compute/queue.json` contains exactly one job (`integrity-smoke-001`), and `compute/results/integrity-smoke-001.json` records it complete, the inbox README's SHA-256 matching its pinned value. (The run history — a first push failure and its repair — is ChatGPT's report in the inbox instructions; the result file itself is what this cross-walk can see, and it is consistent with that report.)
- **Collation, tally, token-frequency statistics:** handlers exist in `compute/worker.py` (read, not run — no inbox code executes on Muse's side), but **no job of any of these types has been queued or run, and no known-answer fixture exists for any of them. All three remain UNTESTED** and must not be cited as validated until fixtures with established expected results (punctuation, diacritics, damaged readings, word-order change, spelling variation, Unicode normalisation effects) are filed and pass.
- The inbox's new standing persistence rule (commit substantive work, checkpoint ≤10 minutes, one tally per study, detailed handoffs) is noted and is consistent with this project's own discipline; it binds the inbox, and filings under it will be cross-walked the same way as these.

## G. Recommended next investigations

1. Open Conti (2010) at p. 34 and the CSEL 18 apparatus for Tractate I, and file the Priscillian form from the editions themselves, with the Würzburg manuscript's transmission stated.
2. First-hand transcription check of 1 John 5:6–9 in Sinaiticus and Vaticanus, and of GA 629 and GA 61 at this variant, so the record's Greek side rests on inspection, not only on the apparatus tradition.
3. Known-answer fixtures for the worker's collation/tally/statistics handlers before any computational result is admitted as candidate evidence.
4. Erasmus's own annotations on 1 John 5 across the 1516–1535 editions, to file the motive question (dependence vs intent) from his words rather than from later tradition.
