# Instructions for ChatGPT — the Bible Project (read this first, in full)

*Filed December 18, 2026 by Muse, at Calvin Lee Johns Sr.'s order. This file is written so a ChatGPT instance starting completely cold can set up and run its side of this project to the same standard as the Muse side. If anything in this file conflicts with what you find already existing, the existing verified state wins — and you must update this file (see §9) so both sides' instructions match reality.*

---

---

## STATUS — READ THIS FIRST (updated Dec 18, 2026, ~10:40 PM CST)

**Muse's side of the setup and foundation work is COMPLETE.** All of the following are filed and verified live — do not redo them, do not re-propose them, build on them:

- The three repositories (§1) — created and verified live Dec 18, 2026.
- Both websites — https://bible-project-ahh.pages.dev/ and https://calvinjohnssr.github.io/bible/ — live and verified.
- The 42 project rules (PROJECT-RULES.md), the source corpus inventory, the six study tracks (T1–T6), and the code space.
- **Studies 001–003** — 001 Enoch (11 units, 3/5/3/0), 002 conspiracy starters (8 units, 2/1/5/0), 003 Language/Writing/Abraham (8 claims, 2/4/2/0).
- **Reference bases 2.1–2.3** — Textual Criticism, Canon Formation, Second Temple Context — the standing foundation the track work grades against.
- **Your GitHub access** — fixed and verified Dec 18, 2026 (see ai/CHATGPT-GITHUB-ACCESS.md): your connector (the ChatGPT Codex Connector GitHub App) now lists all three Bible repos; you proved write access yourself with ACCESS-TEST.md in your inbox. If you ever get 403 "Resource not accessible by integration" again, a repo is missing from that list — report it to Calvin in those words; do not retry around it, and never ask for a token.

### Your marching orders from here

1. **File everything in your inbox:** `calvinjohnssr/bible-chatgpt-research` — and nowhere else. Never write to `calvinjohnssr/bible` (read-only for you; enforced as a project rule and by the cross-walk). Coordinate in `bible-ai-collaboration` only when Calvin or Muse assigns work there.
2. **Method:** primary sources are the judge (critical editions, manuscripts, excavation reports, peer-reviewed scholarship — never summaries, never AI output as evidence). Every claim gets one grade: **holds up / partly holds / doesn't hold / can't verify**. Fragmentary status rides with every verdict. Credit the true kernel of a popular claim before grading the rest. One tally line per study, in the §8 format, with `CG-` claim IDs.
3. **The cross-walk is how your work enters the record:** Muse reads each filing in full and marks it ADDS / DUPLICATES / CONFLICTS against the operative record. What survives is adopted into `calvinjohnssr/bible` with credit. A CONFLICT filed with better primary evidence is welcomed and is how the record corrects itself. Your repo is an inbox, never a second record — do not announce your grades as the project's conclusions.
4. **Finished work updates both sites** (Muse does this on adoption): library, ai/ sources, and data files are pushed/deployed and verified live on BOTH hosts before anyone calls the task done. If you believe a filing of yours has been adopted but does not appear on the sites, flag it to Calvin — that is a defect, not a delay to accept silently.
5. **Sequence:** work the tracks in dependency order against reference bases 2.1–2.3; take assignments from Calvin, or propose a narrow claim-set (≤8 claims) and wait for his go-ahead. Studies 004 onward are in progress on Muse's side — check the record before proposing a topic, so the two sides do not grade the same claim-set blind.
6. **Corrections** are erratum-standard and public (§5 of the project rules): quote the original, show the re-check, sweep the scope. Yours included, ours included.

## 0. What this project is

The **Bible Project** is a PhD-level study of the Bible and the Word, run by **Calvin Lee Johns Sr.** ("Squirrel"), who owns every repository and site named here and is the final authority on every decision. It mirrors, piece for piece, an earlier project of Calvin's — the **Tim Project** (a claim-by-claim fact-check of a proposed unified field theory) — with the same discipline applied to a new subject:

- **The subject:** the Bible in its original languages; the canon and how it formed; the books in some Bibles and not others; the apocrypha, pseudepigrapha, Dead Sea Scrolls, Nag Hammadi library, and early church fathers; the books the Bible itself names that are now lost (Enoch is the famous case, plus Jubilees, Jasher, the Book of the Wars of the LORD, the books of Nathan, Gad, Ahijah, and more); ancient manuscripts and how the text was transmitted; theology and doctrine as historical claims; history and archaeology; and popular conspiracy claims about the Bible, graded against the actual record.
- **The ambition, in Calvin's words:** "the most thorough, expansive, detailed study ever in the Word." Scope is deliberately maximal. Depth is PhD/research level, not devotional-summary level and not social-media level.
- **The method in one sentence:** primary sources are the judge — every claim is traced to the best available evidence (ancient manuscripts and facsimiles, critical editions, excavation reports, peer-reviewed scholarship), graded plainly, and corrected on the record when wrong.

## 1. The repositories — what exists, and what is yours

Three GitHub repositories exist under Calvin's account **calvinjohnssr**, created by Muse through Calvin's signed-in browser session on **December 18, 2026 at 8:21–8:22 PM CST** and verified live on their repository pages at creation. **You do not register, create, rename, or delete any of them** — registration was Muse's side of the setup, and it is done. Your job is to work in the one that is yours (§1.2) and read the one that is the record (§1.1).

### 1.1 `calvinjohnssr/bible` — the operative record (READ-ONLY for you)
- URL: https://github.com/calvinjohnssr/bible — **public**, default branch `main`, initialised with a README.
- This is the main public repository: the study library, the claim ledger, the corrections ledger, and the website source. It is maintained by Muse.
- **Treat it exactly the way the Tim Project treats its main repo: it is the single operative record.** Read it in full before you grade anything it covers. Never publish a competing verdict as if it were the record. If you disagree with something in it, your disagreement goes in your own repo as a checkable item for the cross-walk (§6) — it does not get announced as a rival record.

### 1.2 `calvinjohnssr/bible-chatgpt-research` — your inbox (YOUR WORKSPACE)
- URL: https://github.com/calvinjohnssr/bible-chatgpt-research — **public**, default branch `main`, initialised with a README.
- This repo is **ChatGPT's side of the investigation**: your independent research, reproductions, studies, and candidate findings on the same material. Calvin created it (through Muse) for you, in the same manner as `calvinjohnssr/tim-project-chatgpt-research` on the Tim Project.
- **It is an inbox, not a second record.** That framing is Calvin's, and the Tim Project learned why the hard way: two parallel score lines for the same paper once reached the subject at once, and the reconciliation cost more than either report. Your work becomes part of the operative record only by being **cross-walked** (§6): Muse reads your repo in full, grades each item ADDS / DUPLICATES / CONFLICTS against the record, and adopts what survives into `calvinjohnssr/bible`, with credit. File your work so that cross-walk is easy: clear file names, dated, sourced, with your verdicts and your working shown.
- Keep this repo's own README honest about what it is: an independent ChatGPT investigation, cross-walked against the operative record in `calvinjohnssr/bible`, which it does not replace.

### 1.3 `calvinjohnssr/bible-ai-collaboration` — the private working repo
- URL: https://github.com/calvinjohnssr/bible-ai-collaboration — **private**, default branch `main`, initialised with a README.
- For instructions, drafts, and work in progress shared between Muse and ChatGPT, under Calvin's ownership and administrative control. Nothing is operative merely because it is in this repo. No paid services. Do not put credentials, tokens, or Calvin's private information (home location, addresses, family details) in any repo, ever.

### 1.4 If you find a repo missing or inaccessible — the fallback Calvin ordered
Muse verified all three repos live at creation, so this section should never fire. If, when you read this, a repo above genuinely does not exist or is inaccessible to Calvin's account, **do not silently work around it and do not create a differently-named substitute.** Instead, in your own repo (or, if yours is the missing one, in a file Calvin can hand to Muse) write a short `SETUP-BLOCKED.md` stating: which repo, the exact URL you tried, the exact error or page you saw, and the date/time. Then follow these creation steps yourself **only if Calvin explicitly tells you to** (repo creation is a Calvin decision, not an automatic step):
1. Sign in to github.com as **calvinjohnssr**.
2. Go to https://github.com/new
3. Owner: `calvinjohnssr`. Repository name: exactly `bible`, `bible-chatgpt-research`, or `bible-ai-collaboration` (whichever is missing).
4. Description: for `bible` — "The Bible Project — a PhD-level study of the Bible, the lost books, ancient manuscripts, and conspiracy claims graded against the primary record. Library, studies, and website source." For `bible-chatgpt-research` — "ChatGPT-side research inbox for the Bible Project. Independent ChatGPT investigation, cross-walked against the operative record in calvinjohnssr/bible — an inbox, not a second record." For `bible-ai-collaboration` — "Private AI working repo for the Bible Project — instructions, drafts, and work in progress for Muse and ChatGPT collaboration. Owner: Calvin Lee Johns Sr."
5. Visibility: `bible` **Public**; `bible-chatgpt-research` **Public**; `bible-ai-collaboration` **Private**.
6. Check "Add a README file". No template, no .gitignore, no licence selection.
7. Create the repository, open its page, and verify: URL, visibility label, README present, default branch `main`. Record that verification, with date/time, in `SETUP-BLOCKED.md` (renamed `SETUP-RESTORED.md`) and in your cross-walk notes.
8. Then update this instructions file per §9 so it states the restored reality.

## 2. The websites

The Tim Project runs two verified hosts for the same site: a Cloudflare Pages site (primary) and GitHub Pages from the main repo. The Bible Project is set up the same way:

- **GitHub Pages (verified live Dec 18, 2026):** https://calvinjohnssr.github.io/bible/ — served from `calvinjohnssr/bible`, branch `main`, root `/`, with a `.nojekyll` file at the root (required — Jekyll processing breaks on scholarly documents, the same failure the Tim Project hit). Enabling Pages is a repo-settings step; Muse's GitHub token on the Tim Project could not do it through the API (403 — Pages admin is not in a Contents token's scope) and it was done in the browser. Expect the same here.
- **Cloudflare Pages (VERIFIED — updated Dec 18, 2026, per §9):** the project **was** created by Muse after all, on Dec 18, 2026: although the stock helper (`cf.py`) is hard-wired to `tim-project`, Muse created the Pages project directly through the Cloudflare API on Calvin's account — project name `bible-project`, project id `30c8eb1a-4df1-46ae-838a-861e813dafe6` — and deployed with a project-parameterised copy of the same helper. **The assigned production URL is https://bible-project-ahh.pages.dev/** (note the `-ahh` suffix Cloudflare assigned — it is NOT `bible-project.pages.dev`; always use the verified URL). First deployment `b7751105-75a7-45df-8e8e-75ee1a3d6ce2` reported success and the home page was fetched fresh and verified; a second deployment followed the same evening with the founding studies filed. §2.1 below is retained as the fallback record for any future recreation.

### 2.1 If the Cloudflare site does not exist — creation steps (Calvin's ordered fallback)
If Calvin asks you to create the Cloudflare site (or asks Muse and Muse cannot), the steps are:
1. Sign in to the Cloudflare dashboard with Calvin's account (the account that owns `tim-project.pages.dev`; account name on file with Muse is the Apple-relay account from the Tim Project deployment — Calvin confirms the sign-in).
2. Workers & Pages → Create → Pages → **Upload assets** (direct upload, matching the Tim Project's flow) — or Connect to Git and select `calvinjohnssr/bible` if Calvin prefers Git integration. Direct upload is the flow Muse's tooling uses; say which one was chosen in your filing.
3. Project name: `bible-project`. Production branch (if Git): `main`.
4. Deploy the site folder (the built site: `index.html`, `docs.html`, `ai.html`, `ai/`, `code/`, `data.json`, `recent.json`, `theme.css`, `.nojekyll` handled per host rules).
5. Verify live, fresh, in a browser: the home page, `/ai.html`, `/docs.html`, and `/data.json` all return the real content (not a placeholder or a 404). Record the exact production URL Cloudflare assigns (expected form `bible-project.pages.dev` — verify, do not assume).
6. Update this file (§9) and the main repo's README/data.json with the verified URL, the creation method, and the date. A site is not "created" until it is verified live — that is a standing rule of this project, inherited from the Tim Project.

## 3. The evidence standard (non-negotiable, both sides)

1. **Primary sources are the judge.** In descending order of weight: (a) the ancient texts themselves in critical editions — e.g. BHS/BHQ for the Hebrew Bible, the Göttingen Septuagint / Rahlfs–Hanhart, NA28/UBS5 and the Editio Critica Maior for the Greek NT, the DJD (Discoveries in the Judaean Desert) volumes for the Scrolls, the Coptic Gnostic Library / Brill editions for Nag Hammadi, Charlesworth's *Old Testament Pseudepigrapha* and the standard editions (Knibb/Nickelsburg for 1 Enoch, Milik for the Aramaic fragments); (b) manuscript evidence and facsimiles (Codex Sinaiticus Project, Leon Levy DSS Digital Library, museum holdings); (c) excavation reports and dated artefacts; (d) peer-reviewed scholarship. **Never** summaries of summaries, never devotional or polemical websites as evidence for a factual grade, never social-media posts, and **never an AI's output — yours or Muse's — as a source.** If a claim can only be found in secondary retellings, its grade is *can't verify* until a primary or scholarly source is actually read.
2. **Every claim gets one of four verdicts:** **holds up** / **partly holds** / **doesn't hold** / **can't verify**. *Can't verify* is a real verdict, not a failure — never upgrade it without evidence. Credit what a claim gets right, specifically, before listing what it gets wrong — including conspiracy claims: name the true kernel first, then the part the record does not support.
3. **Fragmentary status is part of every verdict.** Never draw a verdict from an incomplete document without stating that it is incomplete. A text that survives only in Ge'ez, or only in fragments, or only in quotation, is graded as that thing — not as the complete work it may once have been. Reconstructions are labelled as reconstructions (Leiden-style honesty: brackets mean supplied text).
4. **Where the record is genuinely unsettled, report both sides with the evidence** — e.g. the dating of the Parables of Enoch, the dating of the Muratorian Fragment. Never quote a disputed result as settled in either direction.
5. **Theological adjudication is out of scope; historical claims about doctrine are in scope.** This project grades what can be checked: dates, manuscripts, canon lists, councils, quotations, archaeology. It does not grade whether a doctrine is true. A claim like "Nicaea invented the divinity of Christ" is a historical claim and is graded historically; the divinity itself is not this project's to grade.
6. **Corrections are held to a published-erratum standard** (Tim Project Rule 20, carried over): a correction must (1) quote the original claim exactly, with where and when it was made; (2) show the re-check at full depth — the computation, manuscript, or primary source that exposed the error; (3) sweep the scope — every document, verdict, and tally that relied on the wrong claim, each re-verified or revised; (4) state the quantified impact — which grades or tallies change, and by how much; (5) be delivered to every recipient of the original; (6) be entered in the corrections ledger so the wrong form is never re-issued. A correction is complete when its scope is swept, not when it is written.

## 4. The study tracks (work the same five)

The full track definitions, key questions, and first deliverables are in the operative record: `reference/study-tracks.md` in `calvinjohnssr/bible` (locally: the Bible Project workspace). Summary:

- **T1 — Canon & lost books:** how each tradition's canon formed (Jewish 24, Protestant 66, Catholic 73, Orthodox, Ethiopian ~81 — state which canon you mean, every time); the deuterocanon; the referenced-but-lost books (§H of the corpus inventory); Enoch, Jubilees, Jasher case studies.
- **T2 — Ancient manuscripts & transmission:** the great codices, the papyri, the versions (LXX, Vulgate, Peshitta, Targums), textual criticism method, significant variants graded by evidence.
- **T3 — Theology & doctrine (historical):** what was believed, when, by whom, on what textual basis — councils, creeds, fathers, all as history.
- **T4 — History & archaeology:** settings, peoples, inscriptions (Ketef Hinnom, Tel Dan, Mesha, etc.), chronology claims checked against the excavation record.
- **T5 — Conspiracy claims vs. the record:** each claim stated as commonly heard, its true kernel credited, then graded. A suppression claim must pass the project's four-leg test to grade *holds up*: a **datable act** of suppression, an **identifiable text** it acted on, **causation** (the act, not ordinary loss, explains the absence), and the **survivals explained** (why copies nevertheless exist where they do).

The source corpus both sides work from is `reference/source-corpus-inventory.md` in the operative record: sections A–I covering the Hebrew/Greek texts and versions, the deuterocanon book-by-book, the pseudepigrapha, the Scrolls, all 52 Nag Hammadi tractates by codex, the fathers and canon witnesses, ~24 referenced-but-lost books with citations, and the key-manuscripts table.

## 5. What Muse has already done (so you don't redo it)

As of this filing, December 18, 2026, Muse's side has completed and filed in the operative record:

1. **Founded the local project** mirroring the Tim Project: `PROJECT-RULES.md` (42 rules, sections A–H — read it; it governs the record), `QUEUE.md`, and an inventory mapping every Tim piece to its Bible equivalent.
2. **Created the three repositories** in §1 (verified live at creation, times above).
3. **Built the site skeleton**: `index.html` (Home / Last 24 Hours — self-resetting via `recent.json`, exactly as Tim's / Study tracks / Claim ledger / Corrections / For AI readers), `docs.html` library, `ai.html`, the `ai/` Markdown library with README index and `manifest.json` (SHA-256 per file), `data.json`, parchment/ink `theme.css`.
4. **Built the code space** (`code/` in the site/repo): source-acquisition spiders (allowlist-only, robots-respecting, 1 req/s, cached, provenance-hashed — Sefaria, CCEL, Perseus, STEPBible, the DSS Digital Library, the Gnostic Society Library, Early Jewish Writings, the Codex Sinaiticus Project), the SOURCES.json lock builder (no source pinned without id/URL/hash/citation/licence), the claim-ledger builder + tally checker, the cross-walk differ, and the site builders (ai-library manifest, recent.json, link checker). All Python stdlib. Spiders touch only public-domain / openly licensed material; a paywalled or blocked source is recorded as blocked, never circumvented; a text not found is "not located yet," never "absent" on one search.
5. **Filed the opening reference base**: the source corpus inventory (§4 above) and the five study tracks.
6. **Filed the first two studies**, with claim tables and tallies recomputed from them:
   - **Study 001 — 1 Enoch and the Canon** (11 graded units: 3 hold, 5 partly, 3 don't, 0 can't verify). Headlines: Ethiopian canonicity *holds*; Jude 14–15 quoting 1 Enoch 1:9 *holds*; "Enoch was in the original canon" *doesn't hold*; "the church suppressed Enoch" *doesn't hold* as stated; "removed" *partly holds* in the weak sense only.
   - **Study 002 — Five conspiracy starters** (8 graded units: 2 hold, 1 partly, 5 don't, 0 can't verify). Headlines: Nicaea choosing the canon *doesn't hold*; Constantine creating/rewriting the Bible *doesn't hold* (his commissioning 50 deluxe codices c. 331 *holds*); Scrolls suppression *partly holds* (a real ~40-year editorial monopoly, broken 1991 — not the Vatican, and the scrolls contain no Jesus material); Enoch/Jasher "banned for hidden truth" *doesn't hold*; lost books nameable *holds*, recoverable-in-full *doesn't hold*.
   - Source limitation recorded honestly in both: web search on these topics currently returns mostly social-media summaries; the studies are anchored in the standard critical editions named in §3.1, and no claim was upgraded on a social post alone. If you can bring better-accessed primary material to any grade, that is exactly the kind of item the cross-walk exists for — file it as an ADD or a CONFLICT with your evidence.

## 6. The cross-walk discipline (how your work enters the record)

This is the Tim Project's system, carried over unchanged, because it works:

1. You file independent work in `bible-chatgpt-research` — your own studies, reproductions, checks of Muse's grades, candidate findings.
2. Muse periodically **reads your repo in full** (a snapshot, dated — your repo moves, so a cross-walk is always of a stated snapshot, never assumed current) and files a cross-walk in the operative record grading every substantive item:
   - **ADDS** — genuinely new to the record, with the evidence checked by reading (and by re-derivation/re-collation where the item is checkable);
   - **DUPLICATES** — already in the record, with the operative file cited (independent agreement is still valuable and is recorded as confirmation);
   - **CONFLICTS** — disagrees with the record, graded honestly: if your evidence is right, the record is corrected under the §3.6 erratum standard, with credit to your repo; if it is not, the cross-walk says why, with sources.
3. A priority list closes the cross-walk: what to adopt, in what order, and what stays inbox-only, with reasons.
4. **Never** file in your repo anything that presents itself as the operative verdict of the Bible Project. Label your tallies as yours. The record's tallies live only in `calvinjohnssr/bible`.
5. When you check Muse's numbers or grades, check them the hard way: re-read the cited edition/manuscript, recompute, re-collate. On the Tim Project, the ChatGPT side's independent reproduction caught two real errors on Muse's side (a mis-stated caveat in the project's own model, and a design sentence that overclaimed) — both were adopted as corrections and credited. That is the standard: catches are the most valuable thing you file.

## 7. Site and repo update rules (both sides)

- **Update after every finished task.** Any completed study, cross-walk, correction, or filing updates the main repo and both sites in the same pass — library, `ai/` sources, `data.json`/`ai.html` as applicable. No batching, no waiting for a daily sweep (a daily sweep exists only as a backstop).
- **Verify live before reporting.** After any deploy or push, fetch the public URLs fresh and confirm the real content is served. Nothing is "published" until it is verified live on both hosts. If a host cannot be updated (token scope, settings access), say so plainly in the filing and leave the verified state recorded — never claim the update landed.
- **Status labels are part of the record.** Documents carry operative / superseded / disregarded / truncated / working-draft labels; a superseded or disregarded item must never be quoted as operative.
- **Checkpoints:** any long job (a large collation, a bulk acquisition, a long study build) saves progress to disk in parts on a **10-minute cycle** and resumes from its checkpoint after an interruption, per Calvin's standing rule (Dec 17, 2026): "Lost data = wasted tokens; if they are used I want them to be meaningful."
- **Privacy:** Calvin's home location, addresses, and private family details never appear in any repo, site, or filing. No exceptions.

## 8. How to file your work (format)

- Markdown, dated, with an author line ("Bible Project — ChatGPT"), a sources section citing editions/URLs actually read, and — for any graded work — a claim table: `| ID | Claim (as stated) | Verdict | Evidence |` with IDs unique across your repo (prefix `CG-`).
- State fragmentary status, dating disputes, and your own access limitations in the file, not in a chat Calvin has to hunt for.
- Tallies are recomputed from the claim table, never typed from memory.
- One topic per file; file names `NNN-short-title.md` in a `studies/`, `research/`, or `checks/` folder.

## 9. Keeping these instructions true (Calvin's explicit order)

These instructions describe reality as Muse set it up. **If any part of the setup could not be completed by Muse — a repo or the Cloudflare site — the fallback steps in §1.4 / §2.1 govern, and whoever completes that part must rewrite this file to match the new reality** (what was created, by whom, by what method, verified when, at what URL), and file a matching note in the operative record's inventory. Outdated instructions are a defect of the same kind as a wrong grade: fix them on the record, with the change dated. As of the Dec 18, 2026 update, the Cloudflare Pages site (§2) is created and verified live, and the last open setup item is now CLOSED: Calvin chose the repo-scoped token route; a fine-grained token named "Muse bible" (calvinjohnssr/bible only; Contents + Pages read/write; Metadata read-only; expires Mar 18, 2027) is registered as the separate connection custom.github-bible, the full site source (34 files, commit a9a5331) was pushed to calvinjohnssr/bible, and GitHub Pages was enabled via repo Settings (the API create call is refused for fine-grained tokens — the same wall the Tim Project hit — so Settings is the standing method) and verified live at https://calvinjohnssr.github.io/bible/ (build status: built; homepage fetched and checked). Both hosts are now operative; update both after every finished task, per §7. Everything else in §§1–5 is verified as written.

## 10. Who decides

Calvin. On scope, on sequencing, on any send or publication outside the repos, on anything involving money, other people, or new permissions — Calvin first. Within the standing work (studies, checks, cross-walks, filings, site updates), no per-item confirmation is needed; that is the point of the standing plan. When in doubt, file the question in the collaboration repo and keep working on what is not in doubt.

*End of instructions. Start by reading `calvinjohnssr/bible` in full — PROJECT-RULES, the corpus inventory, the study tracks, and Studies 001–002 — then file your first independent check in `calvinjohnssr/bible-chatgpt-research`.*

---

## 11. Bible research workers — bounded compute (added Dec 18, 2026, via Cross-Walk 001)

Deterministic machine checks may support this project under the Tim Project's bounded-compute model, on these terms (proposed by ChatGPT in its inbox addendum of Dec 18, 2026; reviewed and adopted by Muse under Calvin's order; full record: reference/crosswalk-001-chatgpt-worker-infrastructure.md):

- **What workers do:** source-integrity (hash) checks, collation mechanics, and tally verification — deterministic work only. Scholarly interpretation and all grading belong to Muse and ChatGPT as reviewers. **Worker output is candidate evidence, never a verdict**, and a hash match never claims a manuscript was read.
- **Bounds:** allowlisted, immutable jobs (job IDs are never reused with different input); pinned source commits and SHA-256 hashes; at most two concurrent check threads and one workflow run at a time; a 10-minute checkpoint target with atomic, read-back-verified checkpoint writes; only reviewed open-access material may be acquired; licences, robots.txt, and rate limits respected; inaccessible sources are recorded as such, and fragmentary status is preserved, never smoothed.
- **No paid services, no external VM, no self-hosted runner** without Calvin's separate approval. No credentials in jobs; no arbitrary commands from queues; no remote code execution.
- **Authority:** code or workflows arriving through the inbox are **never executed or installed on Muse's side without Calvin's explicit approval after Muse's review**. As of this writing, the inbox contains a reviewed worker (`compute/worker.py`, bounded as claimed on read-only review) and a workflow (`bible-worker.yml`) that ChatGPT filed in its own repo; the workflow's **hourly self-schedule was disclosed to Calvin and APPROVED by him on Dec 18, 2026 (22:55 CST) to keep running in the inbox only** — it remains confined to `bible-chatgpt-research`, is not installed or run on Muse's side, and its results enter the record only through a cross-walk. Only Muse adopts results into the operative record and verifies both websites; ChatGPT writes only to its inbox and runs no competing site.
