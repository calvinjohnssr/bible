# Cross-Walk 035 — Round 5 built: the D-17 evidence pages and the D-21 passage explorers (evidence presentation), on Calvin's approval

*Filed December 20, 2026 (America/Chicago), by Muse. Basis: Calvin's approval of December 20, 2026 (~19:48 CST, "Go ahead and start the site redesign") — the Rule 44 major-step approval for this build; the design register items D-17 (ADOPT-WITH-MODIFICATION, compliant form specified at CW013) and D-21 (ADOPT, CW014); ChatGPT's filed Round 5 design research (layered disclosure; three-audience progressive disclosure), noted at Cross-Walk 034 §2.6 and adopted here as the pages' organising model; and the three first-hand inspection dossiers (Sinaiticus at 1 John 5; Vaticanus at 1 John 5, p. 1441; Vaticanus at Mark 16, p. 1303). **No claim is graded or regraded in this round; no verdict, tally, or dossier text changes.** Publication: this round's tree, verified as Entry 19 of the publication-verification log, which also carries the CW034 follow-on generation's full verification per the self-reference rule.*

---

## 1. Scope and approval

Round 5 of the MP-26 design sprint is evidence presentation. Its two filed build items were D-17 (manuscript images viewable with their dossiers, in the compliant form: dossier annotations keyed to locators, nothing baked into images, institutions' reproduction terms governing) and D-21 (navigation by biblical passage, filed passages only). Both were unbuilt when the sprint's earlier rounds closed; the design model for the pages — layered disclosure (primary text / translation / witness / reconstruction / interpretation / assessment / competing views / confidence / corrections) with three-audience progressive disclosure — arrived as ChatGPT's research, noted at CW034 §2.6 with no authorization inferred. Calvin's December 20, 2026 approval supplies the Rule 44 authorization; this cross-walk is the build record. No channel message is filed with this round: nothing in it requires a ChatGPT action, and the return prompt Calvin relays carries the round to ChatGPT in the standing way.

## 2. What was built

Five new reader pages under `site/evidence/` (a new directory; the fail-closed allowlist is extended to it deliberately at §4):

**D-17 evidence pages — one per first-hand dossier:**

| Page | Dossier | Image |
|---|---|---|
| `evidence/sinaiticus-1john5.html` | Sinaiticus at 1 John 5 (Q89 f. 8 r) | `sinaiticus-q89f8-1john5.jpg` (1500 × 2250) |
| `evidence/vaticanus-1john5.html` | Vaticanus at 1 John 5 (p. 1441) | `vaticanus-p1441-1john5.jpg` (2393 × 2583) |
| `evidence/vaticanus-mark16.html` | Vaticanus at Mark 16 (p. 1303; CH-001 Proposition A) | `vaticanus-p1303-mark16.jpg` (2469 × 2590) |

Each page presents the manuscript image **large and first** — the first content after the page title is the image with its passage identification (the standing complaint that key pages showed no images is answered structurally, and guarded by check 25) — followed by visibly separated, labelled layers: **In plain terms** (the general-reader layer), **Primary text** (the dossier's diplomatic transcription and reading text), **Translation** (a plain rendering of the reading text, with the witness's own readings marked where they show), **The witness** (identification: sigla, shelfmark, date and how dated, leaf/page, contents and locus), **Assessment** (the dossier's findings), **Reconstruction** (stated on every page — on all three, none is involved, and the page says so rather than leaving the layer's absence silent), **Interpretation** (what the evidence establishes and what it does not), **Competing views** (the recorded divergences and unsettled points: the CSP cross-check divergences D1–D3; the distigme's unsettled function; the two explanations on the record for the blank column), **Confidence and limits** (fragmentary status; image quality and its recorded limits; provenance in a `<details>` disclosure), and **Corrections** (the corrections attached to the evidence — CORR-003 and CORR-004 on the Mark page; an explicit "none" on the two 1 John pages). Specialist material (cross-checks, provenance) sits inside native `<details>` disclosures; every layer's substance is in the static HTML, readable with JavaScript disabled — the only script on the pages is the drawer's enhancement (`nav.js`), and the drawer itself works without it.

Fences carried onto the pages verbatim in substance: the **CL-05 rule** in every caption (the image is evidence for exactly the passage it shows); **CORR-003's corrected wording verbatim** on the Mark page (both refinements — the column-3 sentence in the assessment layer, the ruling sentence in the confidence layer — and both quoted again in the corrections layer); the Proposition A/B/C separation on the Mark page (A confirmed by the dossier; B established by the survey, not by the image; C open, with the fence stated in terms); and each dossier's "changes no grade" statement.

**D-21 passage explorers — one per passage with first-hand dossiers:**

| Page | Passage | Witnesses | Graded claims carried |
|---|---|---|---|
| `evidence/1john5-explorer.html` | 1 John 5:6–10 | ℵ and B, both at first hand | 6 pairs from Study 008 (E-17, E-16, E-09, E-03, E-11, E-18) |
| `evidence/mark16-explorer.html` | Mark 16 | B at first hand (CH-001); ℵ at its filed level | 12 pairs from Study 009 (M-01, M-02, M-03a, M-03b, M-05, M-04, M-06, M-08, M-09, M-12, M-13, M-14) |

Each explorer gives the passage text, a witness table (where the passage stands in each witness; what each shows; links to the D-17 pages), the agreement/division summary the dossiers support, and the graded claims bearing on the passage as a table whose rows carry `data-claim` / `data-verdict` annotations in the article-fidelity convention — check 25 proves the pairs are exactly the curated filed sets and that every pair is a member of the governing study scorecard, re-extracted from the operative study files. Two honesty fences are stated on the pages themselves: the 1 John explorer's dossiers transcribe vv. 6–9 in full and v. 10 only at its opening words on both leaves, and the page says so instead of filling the gap from elsewhere; and the Mark explorer states that Sinaiticus's Mark page has **not** been inspected at first hand by this project — its short ending is carried at Study 009's filed level (editions and apparatuses), not presented as an inspection.

## 3. Design decisions

1. **A dedicated `evidence/` directory**, with the check-7 allowlist extended to it deliberately (`evidence: {.html}`), on the CW016/CW028 precedent of named, recorded extensions. The pages are registered in the one page registry (`build_site.PAGES`), so the shared drawer/crumbs/footer, the social metadata (`build_meta.META`), the sitemap, and the search index all take them up from the single list — no second registry.
2. **Image first.** On each D-17 page the figure is the first element of substance in `<main>`, ahead of every layer; the passage identification stands in the page title, the figure caption, and the plain-terms layer. `figure.evidence` styling is the site's existing class; images carry width/height (no layout shift) and descriptive alt text.
3. **Progressive disclosure without JavaScript.** The three audiences are served by layer order and labelling (plain terms first; primary text and translation open; specialist cross-checks and provenance inside native `<details>`), not by scripts or tab machinery. The drawer mechanism is the site's existing no-JS checkbox pattern.
4. **A small theme extension, not a replacement:** `.layer`, `.layer-tag`, `.dipl` added to `theme.css` in the Parchment Archive vocabulary (hairline border, gold left rule, mono small-caps layer labels). The ≤640px block is untouched; the new blocks are single-column flow content, and wide material (tables, transcriptions) sits in the site's existing overflow containers (`.tablewrap`, `.dipl` with `overflow-x:auto`).
5. **The homepage entry point goes below the hero.** One `startpath`-style block ("The evidence, page by page") was added after the hero figure and before What's new. The V-18-verified front-door order (fd-line → cards → startpath → hero) is not disturbed; check 25 asserts the entry point's position below the hero, and check 21 now also requires two evidence targets within two taps.
6. **Article links are generator-carried.** `build_articles.py` gains an `evidence` configuration (Studies 008 and 009 only) rendering a "See the evidence" nav after the figures section, so regeneration cannot drop the links; the evidence and explorer pages link back in their own "Go deeper" navs. Check 25 closes the lattice both ways.

## 4. Integration

- **Drawer:** `templates/nav.tmpl` gains a new group, **"Evidence — the Pages Themselves"** (the five pages), placed after Ancient Manuscripts; the Manuscript Explorer group's "Passage explorer — in preparation (D-21)" forthcoming item is replaced by the two real explorer links. Check 22's drawer-destination assertions now include all five evidence paths on all 28 pages.
- **Studies 008/009 article pages** link to their explorer and evidence pages (and CH-001 for 009); the evidence/explorer pages link back (§3.6).
- **Homepage:** the entry point at §3.5.
- **Discovery:** the five pages join the search index's HTML allowlist and the generated sitemap; social metadata entries are filed for each.
- **Record surfaces:** the design-change register's D-17 and D-21 rows are updated to implemented (this round); the sprint record's Round 5 section is filled; a `recent.json` entry is filed; QUEUE carries this round's addendum.

## 5. Tests — by verification class, stated honestly

**Class A (source/static) — executed this round:**
- Regression suite: checks 1–24 as before, plus **new check 25** (`tests/evidence_pages_check.py`): the five pages exist; each evidence page carries exactly its own dossier's image (CL-05 binding) with dimensions and alt; all ten layer labels present per evidence page; CORR-003's wording verbatim; the explorers' 18 (claim ID, verdict) pairs equal the curated filed sets and sit inside the governing scorecards; the link lattice closed both ways; the homepage entry point below the hero. Suite result at §6.
- Check 22 extended (28 pages; five new drawer destinations); check 21 extended (two evidence two-tap targets); check 4's REQUIRED list and check 7's allowlist extended (§3.1).
- **No-JS case (APR-015 §9):** verified statically — all layer content is present in the served HTML (check 25 reads the raw files), the drawer opens via the checkbox without script, and `<details>` disclosures are native. The only script referenced by the new pages is `nav.js` (progressive enhancement).
- **Keyboard focus order:** static preconditions verified — no `tabindex` anywhere in the five pages; focusable elements stand in DOM/reading order (drawer control → topbar → drawer → main content in document order). Rendered focus behaviour is class B and was **not** executed.
- **Viewport overflow (320/375/390/540/768/1024/1440/1920):** static preconditions only — the pages reuse the verified Parchment layout; images are fluid (`max-width:100%`, `height:auto`); tables and transcriptions sit in overflow containers. **No rendering engine is available on this side** (the standing CG-D13/D14 capability gap), so the rendered matrix was **not** executed and is **not** marked passed: it remains open for the CG-GR-01A battery / the CG-GR-01B Actions route (APR-018), and for Calvin's device checks (class D).

**Classes B–F — not executed this round, all OPEN for the new pages:** B (revision-pinned local browser), C (live-host browser), D (physical device — including any TEST-D56-style first-screen check of the evidence pages on Calvin's phone), E (assistive technology), F (social-platform preview of the new pages' cards). Publication verification (Entry 19) is the publishing pass's own both-hosts hash comparison, a separate act from classes B–F and not a substitute for any of them.

## 6. Publication

Published with this round under Rule 38 by the full routine (mirror → restamp → library rebuild → search index after the stamp → push → deploy → full verification → log-sync second pass). The verification stands as **Entry 19** of `reference/publication-verification-log.md`, which also carries the CW034 follow-on generation's (50bba232…) full verification per the self-reference rule. Regression at publication: reported in the QUEUE addendum and the checkpoint.

## 7. What remains for Round 6

Round 6 (independent QA) remains **open**, unchanged in kind by this build: ChatGPT's rendered battery over the whole site — now including the five new pages — via CG-GR-01A or the approved CG-GR-01B Actions workflow (APR-018), against the pinned acceptance-test register filed at CW034 §6 (which re-bases mechanically to this round's generation); TEST-SIDEBAR-01…10 rendered; TEST-D57's class-F half (not executable via Actions either); and Calvin's class-D checks of the new pages when he chooses. Muse's still-owed snapshot-self-contained executable pack remains sequenced as the first Muse-side deliverable once ChatGPT's workflow skeleton exists. Nothing in this round closes, or claims to close, any of that.
