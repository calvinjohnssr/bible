# CG-GR-03-F1 — Verification Dossier, SECOND ATTEMPT: Ofer's 481-Leaf Reconstruction (Textus 26, p. 192, Table 3)

*Prep-lane dossier, drafted December 21, 2026 (CST). Drafts only — nothing in this file amends the filed record. This is the second attempt on CG-GR-03-F1. The first lane's dossier (`drafts/cg-gr-03-f1-ofer-481-verification.md`) could not reach the article through any open route and left F1 unconfirmed. ChatGPT then supplied a new source: the complete article PDF hosted on the Hebrew University Bible Project site, reporting its own inspection of printed pp. 191–192. This lane independently retrieved and inspected the article from that source.*

## Verdict of this dossier

**CONFIRMED first-hand (at text level — see the retrieval caveat in §1).** Ofer's *Textus* 26 article, printed p. 192, Table 3 and the sentence following it, gives a reconstruction of the Aleppo Codex's original extent of **481 leaves**, with the components and arithmetic exactly as CG-GR-03-F1 reported. Every claim itemised in §3 below was read on the page and checked. An additive draft presenting 481 as the third attributed original-extent estimate in Study 014 accompanies this dossier (`drafts/study014-ofer481-additive-draft.md`). No T-10 verdict or tally change is proposed, and no surviving-leaf count is inferred from Ofer's figure.

## 1. Retrieval record

- **Source:** Yosef Ofer, "A Fragment of the Aleppo Codex (Exodus 8) that Reached Israel," *Textus* 26 (2016), pp. 173–198, DOI 10.1163/2589255X-02601009.
- **URL supplied:** https://bibleproject.huji.ac.il/sites/default/files/he_bible_project/files/a_fragment_of_the_aleppo_codex_exodus_8.pdf
- **Attempts (2026-12-22, 02:50–02:54 UTC):** direct byte download was attempted repeatedly and **failed on every client** — curl (plain; browser user-agent; forced HTTP/1.1 with verbose trace; cookie+referer session), wget, and Python urllib all received the same result: the server completes the TLS handshake and then closes the connection with no response (curl error 52, "Empty reply from server"). The site's homepage failed identically, and the Wayback Machine snapshot of the same file (capture 20240511121805) could not be downloaded either, by https or http. A control download from an unrelated host (w3.org, a 13,264-byte PDF) succeeded in the same window, so the failure is specific to how these hosts treat this client, not a general network fault.
- **Consequence, stated plainly:** the PDF's **byte length and SHA-256 could not be established in this session, and none is asserted.** Any hash printed here would be invented, so none is.
- **Inspection route actually used:** the complete text of the same URL, retrieved through the browser reading tool (its crawl of the URL is dated 2026-12-15 08:34 UTC). The file is the publisher's PDF: every page carries the stamp "Downloaded from Brill.com 09/07/2021 via Hebrew University of Jerusalem and Tel Aviv University."
- **Completeness check:** the first page is the article's title page (printed p. 173: title, author, dedication, and the bracketed citation "[Textus 26 (2016), 173-198]"); the final page is printed p. 198, ending with the article's Abbreviations list. All printed pages 173–198 are present in sequence — **26 printed pages**, the article complete.
- **Pagination offset:** printed p. 173 is PDF page 1, so **PDF page = printed page − 172**. Printed p. 190 = PDF p. 18; printed p. 191 = PDF p. 19; printed p. 192 = PDF p. 20.
- **Sufficiency of text extraction:** Table 3 and all surrounding discussion extracted completely and legibly as text; no claim under verification depended on an image-only figure. The article's photographs (e.g. Photographs 9 and 10, the Wickes photograph) are images, and no claim checked here required reading them. This inspection is therefore a **complete-text inspection, not a rendered-page-image inspection**; that limit is recorded, not smoothed over.

## 2. What the page says (printed p. 192)

Immediately after Table 3, Ofer writes (verbatim):

> "If we add this datum to what is known about the other parts of the Aleppo Codex, the result is that there were 481 leaves in total: 7 leaves of Masora, a page with the dedicatory inscription, 113 leaves of the Torah, 211 of Prophets, 129.5 leaves of the Writings and an additional 20 leaves of the Masora and the end of the manuscript."²⁸

Footnote 28 reads: "See Ofer, 'Cassuto,' 282" — i.e., the non-Torah components are carried from Ofer's earlier Cassuto study; the new datum this article contributes is the Torah's 113 leaves.

## 3. Per-claim verdicts

### (1) The six-component reconstruction — CONFIRMED

Components as printed: preliminary Masora **7** leaves; the dedicatory inscription **one page**; Torah **113** leaves; Prophets **211**; Writings **129.5**; additional Masora and end of manuscript **20**. One precision the dossier records rather than silently adopting: the article words the second component as "a page," not "0.5 leaves." A page is one side of a leaf, and the half-leaf value is what the stated total requires; with it, the sum — recomputed by this lane — is 7 + 0.5 + 113 + 211 + 129.5 + 20 = **481**, exactly Ofer's stated total. ✓

### (2) Table 3's Torah allocations — CONFIRMED, entry by entry

Table 3 (printed p. 192) is headed "Estimated pages in the codex | Actual pages of the codex (numbered from the beginning of the Torah)". The rows as printed:

| § | Text span | Estimated pages | Actual pages | Folios |
|---|---|---|---|---|
| 1 | Gen 1:1–11:9 | 9.6 | **10** | 1v–6r |
| 2 | Gen 11:10–26:34 | 16.58 | **17** | 6v–14v |
| 3 | Gen 26:34–27:30 (Wickes) | 1.03 | **1** | 15r |
| 4 | Gen 27:30–Exod 8:14 | 36.76 | **36** | 15v–33r |
| 5 | Exod 8:14–Deut 4:38 | 123.86 | **126** | 33v–96r |
| 6 | Deut 4:38–6:3 (Segall) | 1.95 | **2** | 96v–97r |
| 7 | Deut 6:3–28:17 | 22.62 | **23** | 97v–108v |
| 8a | Deut 28:17–end of Pentateuch: pages in special format (Haʾazinu and last page) | — | **4** | 109r–114r (with 8b) |
| 8b | Deut 28:17–end of Pentateuch (rest of the text) | 6.71 | **7** | (with 8a) |

The table's printed total is **226**. This lane's own sum of the actual-pages column: 10 + 17 + 1 + 36 + 126 + 2 + 23 + 4 + 7 = **226 pages = 113 leaves**. ✓ Matches CG-GR-03-F1's reported entries exactly, in order and value.

### (3) How the allocations were chosen (printed pp. 187–191) — CONFIRMED

The integer "actual pages" are not bare roundings of the character estimates; they are chosen under codicological constraints, set out as numbered considerations on pp. 187–189 and applied on pp. 190–191: the codex was written in quires of ten leaves (five bifolia); leaves alternate hair/flesh under Gregory's Law, odd-numbered leaves hair/flesh; the Wickes photograph is a recto and sits at 5r of its quire (Glatzer's 6r placement is rejected on p. 190 because it implies 29 pages where the character calculation gives 26.22 — a 9.59% deviation); the Segall photograph shows 6v and 7r of a quire (central-quire marker); the Exodus fragment's recto is the hair side, hence an odd-numbered leaf. On printed p. 191 specifically: the estimate 36.76 ± 0.05 pages is taken as **36** (fols. 15v–33r) *because* the fragment belongs to an odd-numbered page; the estimate 123.86 is taken as **126** (fols. 33v–96r) so the section ends where the Segall photograph's quire position requires. Each adopted allocation is then validated against the statistical norm (fn 26: 1,811 characters/page, deviation 0.51, against 0.80 on Glatzer's placement; fn 27: 1,743 characters/page, deviation 0.43). ✓

### (4) The character-density basis (printed p. 190) — CONFIRMED

Printed p. 190, footnote 24 (verbatim): "The average for a page of the codex is based on 1774 characters, and the statistical deviation is 72.7 characters." The derivation appears earlier in the article: "The results I found were: 1,774 characters per page (i.e., 591 characters per column, 21.1 characters per line). These three numbers include one space after every word. The average space for a closed passage was equivalent to 7 characters, and the average space for an open passage equivalent to 19 characters." ✓ Both figures as claimed.

### (5) Character of the 481 figure — CONFIRMED

The 481 is a **reconstruction of original extent**, not a physical census: the Torah component is calculated from textual length (character counts at the 1,774/page norm) anchored to surviving material (the Exodus fragment's identified position) and to the pre-1947 Wickes and Segall photographs, under the quire constraints; the remaining components are added from "what is known about the other parts" (fn 28, to Ofer's "Cassuto" study). Most of the leaves counted do not survive and cannot be counted physically. **Ofer states no surviving-leaf count in this article, and none derived from the 481**: the figures 294, 487 and 491 were searched for in the full text and occur nowhere in it. ✓

## 4. The three estimates side by side (not averaged, not harmonised)

| Source | Original extent | Surviving |
|---|---|---|
| Ben-Zvi Institute (as filed in Study 014) | 487 | 294 |
| Cassuto's 1943 description, via Ofer (as filed in Study 014) | 491 | 295 |
| Ofer, *Textus* 26 (2016), p. 192 + Table 3 (this dossier) | **481** | — (none stated) |

Differences in original extent: 487 − 481 = **6**; 491 − 481 = **10**; 491 − 487 = **4**. The three are printed side by side as their sources give them. No average is taken, and no surviving count is inferred from the 481.

## 5. What was NOT verified

- **The PDF's byte length and SHA-256** — not established; direct download from the supplying host (and from the Wayback mirror) is blocked to this lane's clients (§1). The identity of the inspected text as the article rests on the complete, internally consistent full text under the article's own title page and pagination, not on a file hash.
- **Rendered page images** — inspection was of the article's complete extracted text; Table 3 is a text table and read unambiguously, but the page images themselves were not rendered in this session.
- **Ofer's underlying character inventory** — the biblical-text character counts feeding Table 2/Table 3 were not independently re-derived from a pointed text; the per-section counts were checked for internal consistency with the printed averages and deviations, not recomputed from scratch.
- **The non-Torah components** (Prophets 211; Writings 129.5; the Masora leaves) — carried by Ofer from his earlier "Cassuto" study (p. 192, fn 28); that study was not re-opened by this lane. What is confirmed is that Ofer prints them as components of the 481 in this article.
- **Ofer's statistical methodology in full** — the deviation measure is reported as he states it (consulting Koppel, Pollak and Merzbach, per fn 24); the method was not independently audited.

## 6. Disposition

- The additive draft at `drafts/study014-ofer481-additive-draft.md` presents the 481 as the **third attributed original-extent estimate** in Study 014 §4.2 and §9, un-averaged, with no surviving-leaf inference and no change to claim T-10's grade or any tally.
- The first lane's nonconfirmation (December 21, 2026) stands as **accurate at its original evidence state**: its routes genuinely did not reach the article — Brill 403, closed access at OpenAlex, no author-posted copy found. The HUJI Bible Project copy of the publisher's PDF is the route that resolved F1. The additive draft carries a dated note preserving exactly that.
- **CG-GR-03-F1 is now confirmed on this side**, at the evidence level stated in §1 and §5.
