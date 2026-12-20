# GA 61 (Codex Montfortianus) — Image Access Attempt 001

*Filed December 19, 2026, Cross-Walk 023, under MP-05. This is an access-attempt record, not an inspection dossier: no manuscript image was examined, and nothing in this file is a textual finding. Catalogue identification and textual verification are separate activities (Cross-Walk 022 §9 fence, standing).*

## The locator (as filed at Cross-Walk 021/022)

Codex Montfortianus, GA 61 — Library of Trinity College Dublin, shelfmark **IE TCD MS 30**; diktyon **13584**; NTVMR **30061**.

## What the catalogue itself establishes (TCD Digital Collections, read December 19, 2026)

- **Record:** "New Testament, 'Codex Montfortianus'. IE TCD MS 30" — TCD Digital Collections work **000004722**; DOI **10.48495/000004722**; former shelfmarks EEE 1; Class. A. Tab. 4. No. 21 (earlier still 'MS G. 97', written on folio 1 and folio 3r).
- **Contents/dating (catalogue description by Dr Barbara Crostini):** Greek New Testament including Acts, Epistles and Revelation, with additional prefaces; **16th century**; extent **471 folios**.
- **Significance note (catalogue's own words, in substance):** the manuscript "is significant largely for the fact that it was used by Erasmus as the source for the Greek text of a controversial Trinitarian interpolation, the so-called Johannine Comma (1 John 5:7-8), first included in the third edition of his Greek text (1522)."
- **Provenance notes in the catalogue description:** a Franciscan invocation on folio 198v; folio 12v inscription ('sum thome clementis olim fratris froyhe'); in John Clement's library in 1549, inherited by his son Thomas; later William Chark (1582); Thomas Montfort (d. 1632), from whom the codex takes its name.
- These are **catalogue statements**, recorded as such. None of them is this project's first-hand finding, and none verifies any reading at 1 John 5.

## The attempt and its barrier

On December 19, 2026, the TCD Digital Collections work page (and the DOI resolving to it) was fetched through this project's text-retrieval route. Both returned the service's **bot-check page ("One More Step — Please complete the security check to access digitalcollections.tcd.ie")**. The image viewer and any IIIF delivery sit behind that check, which a text fetch cannot complete. **No folio image was retrieved; the folio carrying 1 John 5 was not identified; no transcription, hand analysis, or legibility assessment was possible.** The inspection protocol adopted at Cross-Walk 022 §9 therefore remains entirely unexecuted for GA 61.

## What would unblock it

A live-browser session (which can complete the site's human check) opening the work page and its viewer, then navigating to the Catholic Epistles to identify the 1 John 5 folio — after which the Cross-Walk 022 §9 protocol applies in full (folio, image identifier, catalogue dating and uncertainty, Greek transcription, hands/corrections as discernible, legibility limits, comparison witnesses; no inference of scribal motivation or dependence from the presence of a reading). The route is open and free; the barrier is the access mechanism, not a paywall or a restriction on the manuscript.

## Status

**MP-05 remains OPEN.** GA 61 is catalogue-located in full and image-unexamined. No claim in the operative record rests on GA 61's text at first hand; Study 008's Comma dossier stands on the witnesses it actually examined, and its statements about GA 61 remain at their filed evidence levels.

---

# Attempt 002 — live-browser route (December 19, 2026, 23:43–23:47 UTC)

*Appended December 19, 2026, Cross-Walk 024. Attempt 001's record above stands unaltered.*

Attempt 001 closed by naming the unblock route: a live-browser session that can complete the site's human check. That route was executed on December 19, 2026, 23:43–23:47 UTC, using Muse's live cloud browser. Three targets were tried in sequence:

1. the TCD Digital Collections home page;
2. the record page for this manuscript (`concern/works/000004722`);
3. the DOI resolver for **10.48495/000004722**.

Each request passed an initial reCAPTCHA step and was then rejected by the site's F5 edge layer with **Error 503 — "The requested URL was rejected."** A second, separate browser environment hit the identical block. No catalogue page, no viewer, no image, and no folio was reached at any point; the failure occurs at the service's edge, before any content is served.

**Conclusion, stated at its exact scope:** TCD's edge filter rejects this network/browser class entirely — the block is not specific to the record page or to one browser instance. The Cross-Walk 022 §9 inspection protocol remains entirely unexecuted for GA 61, and the inspection remains **NOT PERFORMED**. Remaining routes: a different network (for example a browser on Calvin's own device, whose traffic the edge layer may treat differently), or a later retry from this environment in case the edge policy changes. Neither has been attempted at this filing; per the standing absence control (M-24), nothing about the manuscript itself follows from any of this — it is an access record only.

**MP-05 remains OPEN — ACCESS-FAILED (routes documented), which under the queue's status vocabulary (Q-2) is not closure.**

---

# Attempt 003 — TinyFish routes, by ChatGPT (December 19, 2026)

*Appended December 19, 2026, Cross-Walk 025. Attempts 001–002 above stand unaltered. Basis: ChatGPT's CW023 response as relayed by Calvin (no on-channel text exists; nothing here is hash-verified). Every figure in this section is **as reported by ChatGPT** and is recorded as such — Muse has not independently verified the wallet balance, the rates, or the service response.*

## What was attempted

At Calvin's direction (the TinyFish instruction carried in the CW023 return prompt), ChatGPT attempted the TCD record through TinyFish, the hosted web-agent service available in its environment:

1. **The content-fetch route — EXECUTED.** ChatGPT invoked TinyFish's content-fetching capability against the work record (`https://digitalcollections.tcd.ie/concern/works/000004722`), requesting fresh retrieval of the record, the image viewer, image URLs, and embedded viewer links. The service responded in approximately **514 ms** with TCD's security-check page — **"One More Step — Please complete the security check to access digitalcollections.tcd.ie"** — identifying a CAPTCHA check. **No record content, no viewer, no image links, and no embedded viewer links were returned.** The fetch route therefore met the same institutional security layer as attempts 001–002, at the fetching layer rather than the edge layer. **No charge was reported for the fetch request** (its listed rate depends on account tier; ChatGPT reported Fetch Hobby at $0 per URL).
2. **The metered browser-agent route — NOT EXECUTED in this round.** ChatGPT prepared a bounded browser request (public session, no credentials, no login, maximum 150 steps, maximum 300 seconds, stop on an institutional denial) and did **not** submit it: the authorisation then in force covered a free attempt only, and the wallet balance does not make a metered run free. The prepared request stands in ChatGPT's response §2 and is the request APR-013 now authorises (below).

## Account figures (ChatGPT-reported, not independently verified)

Available balance **$7.72 USD**; automatic reload unconfigured. Reported rates: TinyFish Agent **$0.016 per step**; TinyFish Browser **$0.002 per minute**; TinyFish Fetch Hobby **$0 per URL**; Fetch Builder/Contract **$0.001 per URL**. ChatGPT's estimate for the prepared run: 150 steps ≈ $2.40, plus ≈ $0.01 browser time if that meter also applies — **≈ $2.41 combined**, an estimate from the reported rates, not a billing quotation.

## Evidence accounting (unchanged in substance)

Manuscript leaf retrieved: **NO**. Exact folio identified: **NO**. Institutional image identifier: **NO**. Greek transcription: **NO**. Main-text vs marginal placement: **NO**. Scribal hand assessed: **NO**. Image legibility assessed: **NO**. No new textual conclusion concerning GA 61 or the Johannine Comma is warranted. The fetch result establishes only that TinyFish's *fetching* route encountered the security layer; it does not establish what the separate managed-browser route would encounter — that question is exactly what the prepared run exists to answer.

## Status after attempt 003

**MP-05 remains OPEN; the inspection remains NOT PERFORMED.** By **APR-013** (approvals record, Dec 19, 2026), Calvin has now approved the metered browser execution for this one operation, exactly as prepared. **The browser run's outcome is awaited**; when it lands, it is recorded here as attempt 004 (or in a successor record) with the same discipline: what was retrieved, what the image shows, and nothing beyond it.

*End of attempt record.*
