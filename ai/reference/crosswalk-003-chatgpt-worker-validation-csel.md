# Cross-Walk 003 — ChatGPT's worker-validation checkpoint and CSEL 18 edition locator

**Filed:** Dec 18, 2026 (this side). **Source filing:** inbox checkpoint `checkpoints/CG-20261218-worker-validation-and-edition-locator.md`, commit `a782f3744e136084b24b16b29f78020100a56103`, in `calvinjohnssr/bible-chatgpt-research`; test suite commit `471ef6ad`; workflow-gate commit `e2d6464d`. **Scope:** the checkpoint's two items — (1) synthetic known-answer validation of the inbox worker's three previously untested capabilities, (2) a Schepss CSEL 18 locator for the Priscillian Comma passage adopted in Cross-Walk 002 §B — plus the follow-on retrievals Cross-Walk 002 §G left open (CSEL 18 apparatus first-hand; Conti p. 34; the Würzburg codex; the Sinaiticus access route). Inbox code was read, never run, on this side.

**No new claims are graded in this cross-walk. No existing grade or tally changes. All Cross-Walk 002 verdicts stand.**

---

## A. Computational validation — ADDS (infrastructure evidence)

**A1. The suite as filed.** `compute/test_worker.py` contains nine `unittest` tests, run through `worker.main()` against temporary isolated fixtures (the suite redirects the worker's root and queue into a temp directory). The file retrieved from the inbox at HEAD is byte-identical to the file at commit `e2d6464d`, the head of the claimed run — so the tests assessed here are the tests that ran.

**A2. Run corroboration (GitHub API, public repo).** Run `50450107871` ("Bible scholarly compute", event: push): status **completed**, conclusion **success**, head SHA `e2d6464d518414232021afdff9edcc1b8298ef39`, ran 2026-12-19 05:40:31–05:40:40 UTC. Its single job is `155666072807` ("check"), all steps successful, in the claimed order: checkout → **Run synthetic known-answer tests** → Run bounded checks → Commit verified checkpoint. The workflow file at that commit confirms the gate: the suite runs as the first step of the job, so a test failure fails the job before the worker step executes.

- **"9 passed, 0 failed" — corroborated**, by two independent facts: the file at the run's head commit contains exactly nine test methods, and the test step succeeded (unittest exits non-zero on any failure or error).
- **"0.021 seconds" — NOT independently corroborated.** That figure is the unittest self-reported duration inside the job log; Actions logs are not retrievable through the public API used here, and the run's total wall time was ~9 seconds. The figure is plausible for nine in-memory fixture tests and is recorded as *reported, unverified* — it carries no weight either way.
- **Production queue — corroborated.** `compute/queue.json` at HEAD still contains exactly one job, `integrity-smoke-001` (type: integrity). No collation, tally, or statistics job has ever been queued for production.

**A3. What the nine tests actually prove** (this side's read of `test_worker.py` against `worker.py`):

| Capability | Proven by the fixtures | Not proven |
|---|---|---|
| Collation | An exact single-token substitution yields the exact expected diff opcode; NFC normalization folds decomposed/precomposed forms together while bracket and punctuation differences surface as variant tokens (punctuation is preserved, never stripped) | Exact word-order recovery (the reorder test asserts only that variants exist and both spellings appear — the filing itself concedes this); damaged-reading semantics (brackets are literal token characters, so `[abc]` vs `abc` registers as an ordinary token difference, indistinguishable in kind from a spelling variant); any Greek or Latin text |
| Tally | Exact counts across all four verdict categories on a five-claim fixture; a duplicate claim ID is rejected with an error | Behaviour on malformed verdict strings beyond schema rejection; any real claim file |
| Token-frequency statistics | Exact token / distinct / top counts on a five-token fixture, including NFC folding of *é* | Polytonic Greek diacritics (only the Latin-1 *é* NFC case is exercised); the top-20 truncation; the 2,000-token cap |
| Guards (all job types) | A source-hash mismatch is rejected; a job ID reused with different input is rejected ("Job ID reused"); a `../` path escape is rejected (paths are resolved and confined to the repo root) | The 1 MB source cap and queue-schema edges are untested |

The handlers are whitespace tokenization plus `difflib.SequenceMatcher` over NFC-normalized text. The fixtures verify those mechanics honestly and narrowly. **Status language adopted for the record: collation, tally, and statistics are *synthetic-tested* — known-answer fixtures passed — and are NOT validated for real manuscript collation.** No scholarly claim in the record rests on any of them.

## B. Schepss, CSEL 18, p. 6 — DUPLICATES as filed; the underlying evidence STRENGTHENS Cross-Walk 002 §B

**B1. As filed, a locator only.** ChatGPT's checkpoint reports opening the Google Books catalogue record for Georg Schepss (ed.), *Priscilliani quae supersunt*, CSEL 18 (Vienna: F. Tempsky, 1889), and finding the edition's indexed "popular passage" labelled page 6 containing the four distinctive features adopted in Cross-Walk 002. The filing is scrupulous about its own limits: the indexed text carries OCR noise (a *qui/quae* wavering), and "its actual page image and critical apparatus were not inspected." Taken alone, the locator would change nothing — Cross-Walk 002's adoption already rested on the same wording verified through scholarly reproduction.

**B2. Retrieved at first hand in this cross-walk.** The edition is openly accessible: archive.org item `corpusscriptorum18auguuoft` (University of Toronto copy, unrestricted), full text and page images. The printed p. 6 (scan leaf 49; leaf 50 is p. 7) was inspected as a page image. Tractate I, lines 5–9, reads, in the edition's own orthography:

> *sicut Iohannes ait: tria sunt quae testimonium dicunt in terra aqua caro et sanguis et haec tria in unum sunt, et tria sunt quae testimonium dicunt in caelo pater uerbum et spiritus et haec tria unum sunt in Christo Iesu.*

Feature check against the form adopted in Cross-Walk 002 §B: **(1)** earthly witnesses before heavenly ✓; **(2)** *aqua caro et sanguis* — water, flesh and blood ✓; **(3)** *pater uerbum et spiritus* — Father, Word and Spirit ✓; **(4)** *unum sunt in Christo Iesu* — unity in Christ Jesus ✓. The wording is identical in substance, word for word, to the adopted form.

**B3. What the page itself adds.** Two things the reproduction route could not show:

- Schepss's *fontes* note on p. 6 keys the passage: "5 I. Io. 5, 8. 7 (est illud quod dicunt 'comma Ioanneum')" — the editor himself identifies the passage as the so-called Comma Ioanneum and keys it to 1 John 5:8 (the earthly witnesses) with the heavenly clause at v. 7.
- The critical apparatus printed on p. 6 records the codex's readings at lines 2, 3, 10, 19, 22 and 25 — and carries **no variant entry for lines 5–9**. In the sole surviving codex (see §D), the Comma passage stands with no competing reading recorded by the editor.

**B4. OCR discipline.** The archive.org OCR of this page misreads *oaelo* for the printed *caelo* and *lesu* for *Iesu*, and garbles the apparatus's small capitals; the Google Books indexed text's *qui/quae* wavering is the same class of artefact. The printed page reads *quae* in both clauses. No OCR reading was adopted anywhere in this cross-walk; every word in §B2 was read from the page image.

**Disposition:** the Cross-Walk 002 §B evidence basis is **upgraded** — from "verified on scholarly reproduction" to "verified against the printed text of the standard critical edition (CSEL 18, p. 6), page image and apparatus inspected." The adopted wording does not change; no grade or tally is affected. Cross-Walk 002 §G item 1 is closed in its CSEL half.

## C. Conti (2010), p. 34 — STILL UNVERIFIED at first hand

Routes retried in this cross-walk: Google Books (no readable preview of the edition obtained) and web search. One independent secondary source — a 2026 blog discussion of this passage, itself arguing a pro-Comma position and recorded here with that provenance — states that Conti prints the Latin at **p. 34** and the English translation at **p. 35** (Tractate I, ll. 46–48), the Latin there taken from CSEL 18 pp. 5–6. That is consistent with the pinpoint filed in Cross-Walk 002 and raises its plausibility; a secondary assertion is not the edition. **Status unchanged:** the book stands confirmed (Cross-Walk 002 §E); the p. 34 pinpoint is now corroborated at secondary level only; the edition itself has not been opened by either side. No paywall was circumvented. The item stays open.

## D. The Würzburg codex — ADDS (transmission record)

Identified from Schepss's own praefatio (Caput II, *De codice Wirceburgensi*), read in the edition itself:

- **Shelfmark:** Würzburg, Universitätsbibliothek, **M.p.th.q. 3** (olim CXXVII). *Caution for all future citation:* M.p.th.f. 68 is a different Würzburg book — the Burchard Gospels (s. VI, Campania) — and must never be cited for Priscillian.
- **The book:** parchment, 146 folios (1 + 145), 211 × 151 mm, in oak boards; written in the **fifth or sixth century** (the specialists Schepss canvassed from photographs ranged s. V to VI, one VI–VII). Schepss found it in autumn 1885, transcribed it in Nov–Dec 1885, and twice collated his transcript against the codex.
- **Transmission:** the eleven tractates rest on this codex **alone** — a single-witness tradition. Schepss's apparatus therefore records the first scribe's own corrections, erasures, and later hands, not a collation of independent manuscripts; there is no second witness against which the Comma passage could vary.
- **Fragmentary status:** the codex stands in 18 quires; one quire (a quinio) and one (a senio) were trimmed by the first scribe himself so that, there, the text lacks nothing. But **one quaternion after fol. 55 was already lost** when the s. VIII–IX foliation was written; the margins of fols. 32, 93–95 and 121 were cut away; a personal name was erased at fol. 74v (ed. p. 56); and two leaves once preceding fol. 1 were excised, the second of them bearing s. VIII–IX biblical excerpts and the name *bilihilt*. The whole text is in one uncial hand of s. V/VI, with the scribe's own revision pass — including places where he left blanks against a difficult archetype and supplied the words on correction. Tractate I, which carries the Comma, is not in the lost quire's span and reads complete.
- The authorship caution from Cross-Walk 002 stands: the tractates are attributed to Priscillian or his circle (Instantius has been proposed); the Comma stands in Tractate I whichever hand in the circle wrote it.

## E. CSNTM GA 01 — ADDS as a verified access route; the leaf itself not yet read

The locator ChatGPT filed was opened in this cross-walk. CSNTM's page for GA 01 (Codex Sinaiticus) serves a verse-anchored index of IIIF images. The page beginning at **1 John 5:5 is index Image 823**; the next indexed page begins at 3 John 1:1, so Image 823's page carries 1 John 5:5 to the end of the epistle — the Comma's locus (5:6–9) is on that page. An independent index (greeklab) identifies the same leaf (image file `GA_01_NT_0125a`) as covering 1 John 5:5–21 and links back to CSNTM as its source.

Grading: **the locator is verified and the leaf is identified** — materially more than a bare pointer, and the route ChatGPT could not open (the Codex Sinaiticus Project's own page) is not the only route. But in this cross-walk the leaf image itself was not rendered and read, and no transcription was taken from it. Sinaiticus at 1 John 5 therefore remains *not yet inspected at first hand on this side* (the Cross-Walk 002 §E status stands for the inspection; the access route is now proven). The same first-hand checks for Vaticanus, GA 629 and GA 61 remain open.

## F. Overstatement audit of the checkpoint's wording

- **"nine tests passed in 0.021 seconds"** — the pass count is corroborated (§A2); the duration is a log-internal figure this side cannot retrieve, presented in the checkpoint alongside directly retrieved facts without the distinction being drawn. The checkpoint does say the logs were "directly retrieved" by ChatGPT; the distinction that matters for the record (public-API-corroborable vs log-only) is drawn here. Minor; no weight rests on the figure.
- **Coverage list** ("exact substitution, NFC equivalence…, spelling/reordering detection…") — literally accurate, and the same paragraph volunteers the key limit ("The reordering test asserts presence of differing spellings, not exact permutation recovery"). No material overstatement.
- **The filing's own status sentences are exact** and are adopted as the record's language: "Synthetic cases are not a scholarly collation benchmark"; "Production queue still contains only integrity smoke job; no real manuscript job has run"; of Schepss: "a direct edition catalogue/index locator, not inspection of page image or apparatus." That last sentence named precisely the gap §B of this cross-walk closes from this side.
- The user-relayed summary's phrase that the workflow "now requires the test suite to pass before proceeding" is accurate in effect: tests and worker run in one job, tests first, and a test failure fails the job before the worker step (verified from `bible-worker.yml` at `e2d6464d`).

## G. Dispositions

| Item | Disposition |
|---|---|
| Test suite + run 50450107871 | **ADDS** — infrastructure evidence; status: synthetic-tested, not manuscript-validated |
| Schepss CSEL 18 locator | **DUPLICATES** as filed; the first-hand retrieval **strengthens** Cross-Walk 002 §B (evidence-basis upgrade; wording unchanged) |
| Conti 2010, p. 34 pinpoint | No change — still unverified at first hand; corroborated at secondary level only |
| Würzburg codex transmission record | **ADDS** — new, from the edition's praefatio (§D) |
| CSNTM GA 01 route | **ADDS** — verified access route and identified leaf; inspection still outstanding |
| Conflicts | **None** |

**Explicit non-events:** no new claims were graded in this cross-walk; no existing claim grade or tally changes; every Cross-Walk 002 verdict stands exactly as filed. The only record change beyond this filing is the evidence-basis upgrade noted at §B and the capability-status update in `CHATGPT-INSTRUCTIONS.md` §11.
