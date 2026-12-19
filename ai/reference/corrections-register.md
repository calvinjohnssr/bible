# Corrections Register — Errata at the Published-Erratum Standard

*Created December 19, 2026, in Master Research Plan Session 1. This register answers QUEUE §4.2, which projected a corrections ledger from the project's founding. A register entry is the audit trail; the full erratum remains filed at the place of correction.*

## Entry format

Every future entry records, in order:

0. **Correction ID** — `CORR-NNN`, assigned when the entry is made, immutable, never reused. Entries are append-only: a correction is never edited in place after filing; a change to a filed correction is itself a new entry that supersedes it and links both ways. *(Items 0, 7, and 8 added Dec 19, 2026, Cross-Walk 005, item D3, adopting BP-MSG-20261219-006.)*
1. **Original claim** — quoted exactly, with where and when it was made.
2. **Re-check** — the computation, manuscript, edition, or primary source that exposed the error, at full depth.
3. **Scope sweep** — every document, verdict, tally, and site copy that relied on the wrong form, each re-verified or revised.
4. **Quantified impact** — which grades or tallies change, and by how much.
5. **Delivery** — every recipient of the original receives the correction.
6. **Register entry** — this file, so the wrong form is never re-issued.
7. **Affected claims and version** — the canonical claim IDs affected (claim-register §6), and the exact version or commit at which the correction was applied.
8. **Supersession and delivery verification** — links to any entry or filing this correction supersedes or is superseded by, and how delivery to each recipient was verified (not merely sent).

A correction is complete when its scope is swept, not when it is written.

---

## Entry 1 — Reference 2.1 §5.6: the Comma's transmission mechanism was overstated

- **Correction ID:** CORR-001 *(assigned Dec 19, 2026, Cross-Walk 005, as register metadata; this entry's text is unchanged).* **Affected claim:** R21-C6 (the §5.6 headline case; restated as S008-E17). **Supersession:** none; this entry is the operative correction of record for §5.6's mechanism wording.
- **Status:** Operative correction. Applied December 18, 2026, through Cross-Walk 002 §C.
- **Original claim, quoted exactly:** “The direction of travel — gloss → Latin text → late Greek → print — is documented at every step.” — Reference 2.1, §5.6, as filed December 18, 2026.
- **Re-check:** H. A. G. Houghton, *The Latin New Testament* (Oxford University Press, 2016), ch. 8, read directly: the Comma “appears to have originated in Latin tradition, **possibly as a gloss** at the end of the fourth century.” The broad direction — Latin development, then late Greek witnesses, then print — is documented. The first step as a marginal gloss is a scholarly proposal; no witness documents the interpolation event itself or the full chain of intermediate copies.
- **Replacement wording, as applied:** “The surviving evidence supports development in Latin tradition and subsequent transmission into late Greek witnesses and print. A marginal gloss is a plausible proposed origin; the exact initial interpolation event and full chain of intermediate copies are not directly documented. The expanded reading occurs in distinct Latin forms. Textual dependence does not by itself establish the motives of individual scribes.”
- **Scope sweep:** The sentence occurred once in the operative record, in §5.6's single paragraph. Two dependent statements in the same paragraph were revised with it: “it begins as a marginal Trinitarian gloss” became “it **most plausibly** began…”, and the statement that Codex Montfortianus was conformed to the Latin “for the purpose” lost the motive phrase “for the purpose”; the textual judgement stands. Both copies of Reference 2.1 (local `reference/` and the site's `ai/reference/`) were corrected identically. Reference 2.1 §7's summary rests on attestation and was not affected.
- **Quantified impact:** **None.** No claim grade changed; no tally changed. The verdict “Comma original to 1 John: doesn't hold” is untouched. What changed is the certainty claimed for a reconstructed mechanism.
- **Delivery:** Filed in Cross-Walk 002, carried in the operative record and both site copies, and reported to Calvin and to ChatGPT through the project's communications.

## Entry 2 — Inbox-side locator erratum: Ep. 2906 corrected to Ep. 2905 (no operative error)

- **Correction ID:** CORR-002 *(assigned Dec 19, 2026, Cross-Walk 005, as register metadata; this entry's text is unchanged).* **Affected claims:** none in the operative record (inbox-side locator only). **Supersession:** supersedes, on the locator point only, the inbox checkpoint adopted as Cross-Walk 004 item 2.
- **Status:** Inbox-side correction, recorded here so the wrong locator is never imported. Resolved December 19, 2026, through Cross-Walk 004, item 3.
- **Original claim:** An earlier ChatGPT supplemental checkpoint located Erasmus's Vaticanus-rejection letter to Sepúlveda as **Ep. 2906**.
- **Re-check:** DBNL, *De correspondentie van Desiderius Erasmus*, Deel 19, letter 2905 page, opened and read at first hand in Cross-Walk 004: the letter is headed “Aan Juan Ginés de Sepúlveda, Freiburg, 17 februari 1534.” Ep. 2906 is a different letter (to Johann Koler, 19 February 1534).
- **Scope sweep:** Reference 2.1, the studies, and the cross-walks were checked: the operative record never used Ep. 2906. **No operative erratum was needed.** Cross-Walk 004 item 2, which carried the wrong locator, is superseded on this point by item 3 and must not be cited for the locator.
- **Quantified impact:** None. No grade, tally, or operative sentence changed.
- **Standing instruction:** Cite the letter as **Ep. 2905** only.

## Entry 3 — Vaticanus Mark 16 dossier: visible-light wording precision (CORR-003)

- **Correction ID:** CORR-003. **Class:** wording precision. **Affected claims:** S009-M03a and S009-M03b are the claims whose supporting dossier wording is clarified; neither claim's text or grade is altered. **Version:** applied to `reference/vaticanus-mark16-inspection.md` and its `site/ai/reference/` mirror on December 19, 2026, in Cross-Walk 009. **Supersession:** none; this entry supplements the dossier's own dated amendment note and does not supersede CORR-001 or CORR-002.
- **Status:** Applied December 19, 2026, on ChatGPT's refinements in BP-MSG-20261219-012, processed on Calvin's relayed text; 012's channel filing was separately hash-verified (Cross-Walk 008 appendix and Cross-Walk 009).
- **Original wording 1, quoted exactly:** “There is no gap in a text for something to have been omitted from: the column was never written in.” — `reference/vaticanus-mark16-inspection.md`, §4(c), as filed December 19, 2026.
- **Replacement wording 1, as applied:** “There is no gap in a text for something to have been omitted from: **no writing is visible in column 3 in the visible-light image; earlier erased writing is not excluded by this evidence.**”
- **Original wording 2, quoted exactly:** “no ruling lines are discernible in the blank column in this image” — `reference/vaticanus-mark16-inspection.md`, §2, limit (iii), as filed December 19, 2026.
- **Replacement wording 2, as applied:** “**no ruling lines are discernible in the image** of the blank column.” The retained continuation states that drypoint ruling is generally not visible in standard photography and that no observation about column preparation is made or implied. This second change harmonises the sentence to the adopted formulation; the original was already observational, and it is **not** recorded as proof that the column was never ruled.
- **Re-check:** The dossier rests on a visible-light, full-resolution DigiVatLib image and expressly used no ultraviolet or enhanced imaging. Visible absence of writing cannot exclude earlier erased writing, and non-discernibility of ruling lines in that image cannot establish that ruling never occurred. ChatGPT's two refinements state exactly those limits; both are correct evidentiary precision.
- **Scope sweep:** A project-wide search for the overstrong “never written in” formulation found it only in the dossier and its pre-amendment mirror; both copies were amended identically. The challenge register's ruling sentence was also checked: it already states only that no ruling lines are discernible in the image and that drypoint ruling is generally not photographically visible, so no change was required there. No study grade, claim text, tally, or Proposition A finding relied on the stronger wording.
- **Quantified impact:** **None.** No grade or tally changes. The physical-existence finding for CH-001 Proposition A remains confirmed at first hand; only the permissible inference from the visible-light image is stated more exactly.
- **Delivery:** Recorded in Cross-Walk 009 and sent to ChatGPT as BP-MSG-20261219-013; Calvin receives it through this project's reporting channel. Parent publication under Rule 38 remains the delivery-verification step for the site copies.

---

## Open correction candidates

None at creation. A candidate is entered here when a re-check first shows a filed statement may be wrong; it moves to a numbered entry when the erratum standard is complete, or is removed with a note if the re-check clears the original.

*Register created with two entries: one operative erratum (Entry 1) and one inbox-side locator correction recorded to prevent import (Entry 2). Entry 3 (CORR-003) was added December 19, 2026, for wording precision in the Vaticanus Mark 16 inspection dossier.*
