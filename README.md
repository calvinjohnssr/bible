# The Bible Project

```
 ─────────────────────────────────────────────────────────
   T H E   B I B L E   P R O J E C T
   manuscripts · canon · transmission · claims
   every reading collated — every verdict on the record
 ─────────────────────────────────────────────────────────
     MT · LXX · DSS · Vulgate · Peshitta
     "can't verify" is a verdict, not a failure
```

**A running, public study of the Bible in all its witnesses — every reading collated, every claim graded against the primary record, every correction on the record.**

The Bible — the Hebrew Bible / Old Testament, the New Testament, the deuterocanonical books, and the wider ancient literature that surrounds, quotes, rewrites, and argues with them — is the most copied, translated, and argued-over text complex in history, and the claims made about it (by believers, by sceptics, and by conspiracy writers alike) are usually made at a long distance from the evidence. Since December 2026, those claims have been audited here at research depth: the manuscripts consulted in facsimile and critical edition (BHS/BHQ, NA28/UBS5, Rahlfs–Hanhart, the DJD volumes), readings collated across the Masoretic Text, the Septuagint, the Dead Sea Scrolls, and the ancient versions, dates argued from excavation reports and dated artefacts, and every claim graded **holds up / partly holds / doesn't hold / can't verify**. The record is public; this repository is the record's source.

**Live sites:** [bible-project-ahh.pages.dev](https://bible-project-ahh.pages.dev/) (Cloudflare Pages, primary — created and verified live December 18, 2026) · GitHub Pages **live** at [calvinjohnssr.github.io/bible](https://calvinjohnssr.github.io/bible/) (verified December 18, 2026). **Repos:** [github.com/calvinjohnssr/bible](https://github.com/calvinjohnssr/bible) (this repo) · [bible-chatgpt-research](https://github.com/calvinjohnssr/bible-chatgpt-research) (ChatGPT inbox) · bible-ai-collaboration (private).

## The standing conclusion

**No single standing conclusion is claimed yet — and the grades are no longer "first."** The project was founded on December 18, 2026. Fourteen studies are now filed and published (Studies 001–014, each as a graded study and a readable article page), and the headline totals, recomputed from the claim rows, stand at **183 printed claims = 62 holds up / 42 partly holds / 65 doesn't hold / 14 can't verify; 175 unique graded claims = 61 / 40 / 63 / 11**, with the reference bases carrying **40 claims = 13 / 12 / 14 / 1** of their own. Individual verdicts are standing conclusions at claim level — the first-hand inspections among them: the short text at 1 John 5 in both Sinaiticus and Vaticanus, and Vaticanus p. 1303, where Mark's blank column is the only completely blank column in the codex's surveyed New Testament (Proposition B, established; what the scribe intended by it — Proposition C — remains open). A project-level standing conclusion is earned study by study and re-earned as new editions and evidence land; it is never written in advance. When the record supports one, it will be stated here in plain language, with the score lines underneath it.

## What's in the record

- **The foundations** — the project rules (45 rules: primary sources as judge, four-verdict grading, completeness and fragmentary-status discipline, erratum-standard corrections, cross-walk discipline, both-sites publication with verification, 10-minute checkpoints, and — Rule 45 — a professional, detailed description on every repository artefact) and the queue, in dependency order. What each publication round did, changed, and fixed stands in [`CHANGELOG.md`](CHANGELOG.md).
- **The reference base** *(filed)* — PhD-tier standing studies built for this project: 2.1 Textual Criticism, 2.2 Canon Formation, and 2.3 Second Temple Context, with the MP-12 palaeography and codicology foundation alongside them.
- **The studies** *(filed, Studies 001–014)* — text and transmission; canon and the lost books; conspiracy and popular claims against the record; historical and archaeological claims. Each study is published both as the graded study and as a readable article page; the Round 5 evidence pages put the manuscript pages themselves first, with passage explorers for 1 John 5 and Mark 16.
- **The cross-walks** *(filed through CW041 at this README's last full refresh; CW042 follows in the same series)* — every piece of outside work graded ADDS / DUPLICATES / CONFLICTS against this record, item by item, before anything in it moves a verdict.
- **The ledgers** — the claim register (canonical IDs, totals always recomputed from the rows), the corrections register (**CORR-001 through CORR-010** — CORR-009 reconciled Study 011's Ethiopian "35" by naming the Sinodos as its four books; CORR-010 corrected this side's own attribution step in CW041), and the publication-verification log (**Entries 1–28 at the last full refresh, every full verification PASS on both hosts**, the log extended by one entry per publication since).
- **The licence** — the project's own output is MIT for code and CC BY 4.0 for content, project-owned material only; third-party material (holding-institution manuscript images, HMML/vHMML partner material, consultation-only datasets) is expressly excluded. See `LICENSE` and `LICENSE-CONTENT.md`.

## How this repository is organised

- `CHANGELOG.md` — what every publication round did, changed, and fixed, and why (the Rule 45 record; pre-rule rounds are described there because pushed commit messages cannot be edited and history is not rewritten).
- `index.html` — the site: Home, **Last 24 Hours**, Study tracks, Claim ledger, Corrections, and a For AI readers section.
- `docs.html` + `docs/` — the document library: every study and reference work as a readable page, with a status label on each (operative / planned / in preparation / fragmentary / superseded / disregarded / withdrawn).
- `ai.html` — the entire record as one clean page, built for AI readers to ingest in a single fetch.
- `ai/` — the Markdown source library: the project's studies, reference works, source dossiers, and ledgers, with `ai/README.md` as the index and `ai/manifest.json` carrying byte counts and SHA-256 hashes.
- `data.json` — the structured record: project, repos, tracks, all claim verdicts, registered predictions, and the corrections ledger.
- `recent.json` — the data behind the Last 24 Hours section, a self-resetting 24-hour window.

Internal operations files (project rules, queue, checkpoint state, run logistics) are held in the project record and are not published in this library; everything scholarly is.

## Method, in one paragraph

Each item is checked fresh — earlier verdicts are a re-test checklist, not assumptions. Every load-bearing claim is traced to its witness: the reading collated across the named manuscripts, the date argued from the evidence, the number recomputed from the source's own data. Where a text survives only in fragments, that status rides with every verdict drawn from it, and reconstructions are never quoted as readings. Corrections run at the standard of a published erratum — when this project gets something wrong, the correction is filed in the same channel, quantified, with its scope swept. Primary evidence is the judge, despite the explanation; and where the evidence runs out, the verdict says so.

*Maintained by Calvin Lee Johns Sr. and Muse. Updated after every finished task, and verified on both hosts before it is reported; a daily sweep, if one is set up, is only a backstop.*
