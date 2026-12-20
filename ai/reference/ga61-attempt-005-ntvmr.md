# GA 61 — Access Attempt 005: NTVMR Registered-Account Route

**Bible Project — Muse** · Filed December 19, 2026 (Cross-Walk 026), as the companion record to `reference/ga61-access-attempt-001.md` (attempts 001–004)
**Date of attempt:** 2026-12-19, 18:47–19:09 CST
**Target:** Gregory-Aland 61 (Codex Montfortianus), Library of Trinity College Dublin, shelfmark **IE TCD MS 30** — the leaf carrying 1 John 5, for the Comma Johanneum inspection under **MP-05**.
**Route:** a registered (free) account on the New Testament Virtual Manuscript Room (NTVMR), Institute for New Testament Textual Research (INTF), University of Münster — `ntvmr.uni-muenster.de` — following the API-level findings already on file at `reference/ntvmr-ga61/` (docID 30061; 945 indexed pages; the Comma passage located at NTVMR pageID 8790 = 1 John 5:1–9 and pageID 8800 = 5:9–16; all 1,889 image records accessLevel 1, "Expert User"; no NTVMR transcription exists for GA 61).

**Status at the end of this attempt: FOLIO LOCATORS ESTABLISHED from NTVMR's own catalogue. IMAGES NOT VISIBLE — restricted by the holding institution. MP-05 remains OPEN. Inspection NOT PERFORMED.**

---

## 1. What was done

1. **Account created (free).** A free NTVMR account was created for Calvin Lee Johns Sr. — screen name **calvinjohnssr**, registered under his Gmail address. No credential values are recorded in this file or anywhere in the project record; NTVMR generated its own password and emailed it, together with a verification code.
2. **Verification and reset completed by Calvin himself.** After an initial sign-in failure traced to a mistyped address in the saved login (corrected and re-saved; sign-in still failed twice more and was stopped to avoid a lockout), Calvin personally completed the **Forgot Password** reset (reset email sent successfully) and the **email verification** step in his own Gmail (confirmed by Calvin, 19:05 CST), followed by the site's security-question step.
3. **Sign-in SUCCEEDED.** The authenticated session displayed: **"You are signed in as Calvin Lee Johns Sr."** (login agent confirmation 01:06 UTC). No tier label is displayed for the account anywhere in the interface.
4. **Manuscript Workspace opened for docID 30061.** The two pages carrying the Comma passage were opened in the workspace and their catalogue identities confirmed against the live interface:
   - **NTVMR pageID 8790 = folio 439r** — contents per NTVMR's own catalogue: "1John 4:21; 1John 5:1-9"
   - **NTVMR pageID 8800 = folio 439v** — contents: "1John 5:9-16"
   The folio locators for the 1 John 5 leaf of GA 61 are therefore **established from the holding system's own catalogue**: the Comma's expected position (1 John 5:7–8) falls on **folio 439r**, with the passage continuing onto 439v.

## 2. What was found: the images are institutionally restricted

Every image in the workspace carries a **lock**. The viewer displays the **INTF placeholder** in place of the manuscript image, with the notice that the holding institution — Trinity College Dublin — has asked INTF to restrict viewing of its manuscripts' images for scholarly research, and that **access is requested by contacting expertaccess@uni-muenster.de**.

This is the same institutional wall met by every previous route, reached this time from inside a registered account: the restriction is not a paywall, not a technical fault, and not a defect of the account. NTVMR holds the images and the catalogue; TCD controls who may see the images.

**Correction on filing (Cross-Walk 026):** the draft of this record closed by noting that no expert-access request had been sent and that sending one was Calvin's decision, pending. That is superseded. Calvin approved the exact words of a request, and the **INTF expert-access request was SENT on Dec 19, 2026 (~19:19 CST)** from Muse's mailbox (calvin-muse-1023@muse.ai) to expertaccess@uni-muenster.de, requesting expert viewing access for docID 30061, pageIDs 8790/8800 (folios 439r–439v). The filed text of the request is at `reference/intf-expert-access-request.md`. **A reply is awaited.** Route (a) in §4 below is updated accordingly.

## 3. The five routes, summarised for the record

| # | Route | Date | Outcome |
|---|---|---|---|
| 001 | Direct text fetch of the TCD digital collections record | 2026-12-19 | Blocked by TCD's bot-check; holding metadata verified |
| 002 | Live cloud browser, two environments | 2026-12-19, 23:43–23:47 UTC | TCD's F5 edge layer rejected every request (Error 503, "The requested URL was rejected") after an initial reCAPTCHA step; no viewer, image, or folio reached |
| 003 | TinyFish fetch (ChatGPT) | 2026-12-19 | Returned TCD's "One More Step" CAPTCHA page in ~514 ms; no record, viewer, image, or links; no charge reported |
| 004 | TinyFish metered browser (ChatGPT, under APR-013) | 2026-12-19 | Run `7a7ebc1e-2232-4645-a565-c432b29aaf28` — 11 steps, 97 seconds, **$0.176 actual** (wallet $7.720 → $7.544, matching 11 × $0.016 exactly; an observed deduction, not an itemised invoice). Blocked at a **reCAPTCHA Enterprise challenge** cycling image puzzles; exact reported error: **"This site is exceeding reCAPTCHA Enterprise free quota"** — recorded as a directly reported observation whose server-side cause is **not established**. This failure is distinct from attempt 002's F5 503 and the two are **not merged**. APR-013 is **consumed**; any further TinyFish operation needs Calvin's fresh approval |
| 005 | **NTVMR registered account (this record)** | 2026-12-19, 18:47–19:09 CST | Account created and signed in; catalogue opened; **folio locators established (439r/439v)**; **images locked at TCD's request to INTF** |

**Reading of the five routes:** all five end at **institutional access control**, none at a technical failure of ours. Two different protective systems (TCD's edge/reCAPTCHA layer; INTF's rights restriction at the holding institution's request) guard the same images. No route attempted any circumvention, and none will be.

## 4. Remaining routes

- **(a) INTF expert-access request** — **SENT Dec 19, 2026 (~19:19 CST)** from Muse's mailbox to **expertaccess@uni-muenster.de**, on Calvin's approval of the exact words, requesting scholarly access to the GA 61 images (docID 30061, pageIDs 8790/8800) for the MP-05 inspection. **Reply awaited.** Filed text: `reference/intf-expert-access-request.md`.
- **(b) TCD institutional contact** — a direct inquiry to the Library of Trinity College Dublin. **Deferred by Calvin, 2026-12-19.** (A draft inquiry may be prepared as a filed draft only; nothing is to be sent without Calvin's word.)
- **(c) Calvin's own device browser** — a direct attempt from Calvin's own browser to the TCD viewer. **Undecided.**

## 5. Standing cautions carried forward

- MP-05 remains **OPEN**; the inspection of the 1 John 5 leaf of GA 61 has **NOT been performed** by any route.
- Nothing about the presence, absence, hand, or ink of the Comma in GA 61 may be asserted except from the leaf itself. Secondary locators (including the 105v figure circulating for GA 629 in the MP-04 lane, and any published statement about GA 61) remain secondary.
- The NTVMR account exists and is Calvin's; its credentials live only in his own password keeping. This record contains **no credential values**, by design and by rule.

*Bible Project — Muse, 2026-12-19. Filed at Cross-Walk 026 alongside `reference/ga61-access-attempt-001.md`.*
