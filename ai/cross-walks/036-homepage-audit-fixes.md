# Cross-Walk 036 — Homepage audit fixes: one h1, a skip link, a favicon and theme colour, and a styled 404 (Calvin-approved)

*Filed December 21, 2026 (America/Chicago), by Muse. Basis: Calvin's approval of December 21, 2026 (~16:07 CST, main chat) of the four Bible-homepage fixes identified by the Dec 21, 2026 homepage audit, and his same-round instruction (~16:08 CST) that ChatGPT be notified through the channel — BP-MSG-20261221-053, sealed after this round's live verification so that it cites verified facts. The audit was run against an expert web-design reference Muse prepared at Calvin's direction; the reference and its sources are filed locally, outside the published tree, and are described to ChatGPT in 053 with an offer to file them through the channel. **No claim is graded or regraded in this round; no verdict, tally, study, or dossier text changes. This is a markup/semantics round, not a redesign: the Parchment Archive design, the V-18-verified homepage first screen (order and appearance), and every page's content are unchanged.** Publication: this round's tree, verified as Entry 20 of the publication-verification log, which also carries the Round 5 follow-on generation's (57d2b6dc…) full verification per the self-reference rule; the entry's results stand in the log and the checkpoint.*

---

## 1. The audit and its scope

The audit checked the Bible homepage's sources against the expert reference and found the page sound on the fundamentals: page weight inside budget; `lang`, viewport, meta description, Open Graph + Twitter cards with a 1200px og:image, robots.txt, sitemap.xml, `_headers`, one `<main>`, landmarks, `:focus-visible` styles, and `prefers-reduced-motion` handling all present; the one homepage image carries alt text and dimensions. Four gaps were found, and Calvin approved exactly those four fixes:

1. **No `<h1>` anywhere on the homepage** — an accessibility and document-outline miss.
2. **No skip link** — keyboard readers met the drawer machinery before the content.
3. **No favicon link and no theme-color** in the homepage head.
4. **No custom 404.html** at the site root — both hosts fell back to their generic error pages.

A fifth audit item (structured data, JSON-LD) was **not** approved and is **not** built; it is recorded at §5 as not-approved, so silence is never read as authorization. The audit's deferred CSS-modernisation notes (cascade layers, oklch tokens, container queries, `color-scheme`, scroll-padding) are likewise recorded as deferred to a future design round, not approved, and untouched.

## 2. Fix 1 — the homepage's single h1

The homepage's displayed title is its masthead: the topbar brand, "The Bible Project". That brand is now the page's one `<h1>` — on the homepage only. Implementation is generator-carried in the one place the brand is rendered: `templates/nav.tmpl` carries a `{{BRAND}}` substitution, and `build_site.render_nav` emits the plain brand anchor on every page except the homepage (`current == "home"`), where it wraps the identical anchor in `<h1 class="brand-title">`. The wrapper is style-neutral (`margin:0; display:flex; align-items:center` in theme.css); the anchor keeps the exact `.brand` treatment, so the topbar's appearance and the V-18 first screen are unchanged — verified by the pre/post text and structure diff of the shared block (only the wrapper tags differ) and by check 26 (§6). A visually-hidden h1 duplicating the `<title>` text was considered and rejected: it would give assistive technology a heading no sighted reader sees as the page's title, while the masthead brand is the title the page actually displays. Every other page keeps its own heading structure untouched — check 26 asserts the wrapper appears on no page but the homepage.

## 3. Fix 2 — the skip link, site-wide through the shared template

The audit pattern (first focusable element; visually hidden until focused; visible on focus in the site's focus treatment) proved right for the shared template, so the fix is carried site-wide by the generator, as the round's scope permitted on exactly that condition:

- `templates/nav.tmpl` now opens with `<a class="skip-link" href="#content">Skip to content</a>`, ahead of the drawer checkbox — the first focusable element in every page's body.
- Every page's `<main>` is the target: `id="content" tabindex="-1"`. Hand-maintained pages were edited at source; the thirteen article pages take it from `build_articles.py`'s template line and were regenerated; the new 404 page is written with it.
- theme.css carries the pattern: the link is visually hidden (the standard clip pattern) until `:focus-visible`, when it becomes a parchment chip fixed at the top-left above the topbar, in the mono small-caps label style with the site's gold focus outline.

The rendered focus behaviour (a class B/C item) is not claimed from source: it is on ChatGPT's list in 053 for the CG-GR-01B rendered battery. What this round establishes is the source-level precondition, guarded by check 26 on all 29 shell pages.

## 4. Fix 3 — favicon and theme-color (homepage head)

- **Favicon.** No icon asset existed anywhere in the tree (checked before creating one). `favicon.png` (96×96) is now **build-generated by `build_meta.py`** from the theme.css palette only — the og-image identity at icon size: pale folio leaf, antique-gold double frame, the ink initial — following the og image's exact precedent (drawn by the script, no external art, `--check` compares bytes; regression check 18 covers it). The homepage head carries `<link rel="icon" type="image/png" sizes="96x96" href="favicon.png">`.
- **Theme colour.** The homepage head carries `<meta name="theme-color" content="#e9ddba">` — the desk tone, theme.css `--bg`, the same colour the sticky topbar paints.
- Both lines live in `index.html`'s hand-maintained head, outside the generated social block (build_meta's legacy sweep provably leaves them standing — the round's rebuild is the proof), and the new 404 page is dressed to the same current head standard. Extending the link/meta to every page's generated block was considered and held to the approved scope: the audit item named the homepage head.

## 5. Fix 4 — the styled 404

`404.html` now stands at the site root, a full page of the site shell: the shared topbar and catalogue drawer (so a lost reader has the whole navigation), the same head conventions, and a `<main>` whose single h1 is "Page not found", followed by the plain statement — *this page does not exist in the Bible Project's published record* — and links to the homepage and the Document Library. It is registered in the one page registry (`build_site.PAGES`, key `notfound`, no breadcrumb) and in `build_meta.META`, so the shared blocks and social metadata are generated for it like every other page. Two deliberate exclusions, recorded so they are never mistaken for oversights: it is **excluded from the sitemap** (`build_sitemap.py` filters it by name, with the reason in a comment — an error page is served, never listed) and it is **not in the search index** (build_search_index's own page list never takes it up). Both hosts serve a root 404.html for nonexistent paths; the publishing pass verifies that live on each host (status 404 with the styled page's markers) and reports it in the log entry and the checkpoint.

## 6. Regression — new check 26

`tests/homepage_audit_check.py`, wired into `check_regression.py` as check 26, asserts at source level: the homepage's h1 count is exactly 1 and is the brand wrapper; the wrapper appears on no other page; every shell page (29, including 404.html) carries the skip link ahead of the drawer checkbox and exactly one `id="content"`, on its `<main>`, with `tabindex="-1"`; theme.css carries the `.skip-link`, `.skip-link:focus-visible`, and `.brand-title` rules; the homepage head carries the favicon link and the theme-color meta at `#e9ddba`; `favicon.png` exists and is a PNG; 404.html carries the shell, the does-not-exist statement, both links, and exactly one h1; and the sitemap does not list 404.html. `404.html` and `favicon.png` join check 4's REQUIRED list. The suite's result on this round's tree stands in the checkpoint.

## 7. What ChatGPT is asked to do (carried in BP-MSG-20261221-053)

Under Rule 44 the division stands — Muse builds and publishes; ChatGPT reviews and proposes. 053 notifies ChatGPT of this workstream and asks it to: independently verify the four fixes on the live hosts; include the homepage in the CG-GR-01B rendered battery when it exists (the h1 outline, the skip link's focus appearance and target behaviour are class B/C items this round deliberately does not claim); and file any further audit-level findings as proposals through the channel. 053 also names, as **recorded but not approved**, audit item 5 (JSON-LD structured data) and the deferred CSS-modernisation items — no one is to treat their absence from the fix list as oversight or their mention as authorization.

## 8. Verification classes

This round's own checks are class A (source/static), plus the publishing pass's live-host verification (both hosts' served HTML, the favicon's 200, and each host's 404 behaviour — reported in Entry 20's pass and the checkpoint). Rendered classes B–F for these fixes remain open for the CG-GR-01B battery, exactly as recorded for Round 5's pages. Nothing in this round is marked passed in a class it was not executed in.
