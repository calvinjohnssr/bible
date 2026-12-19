# Code space — the Bible Project's own code

Every script that produced, fetched, checked, or built a number or a document in this project's record, in source form. This mirrors the Tim Project's `code/` space (Dec 18, 2026 pattern): organised by the job that owns it, one index, source only. Downloaded texts, corpora, virtual environments, and caches are **not** here — every entry names the document its output lives in.

**How to run things, honestly.** Everything here is Python 3 standard library only, unless a file header says otherwise. The spiders are polite by design: they identify themselves, honour robots.txt, rate-limit to at most 1 request/second per host by default, cache everything they fetch (a second run fetches nothing new), and only pull from the allowlisted public sources in `sources/allowlist.json` — public-domain / openly licensed texts and open-access scholarship. They do not bypass paywalls, logins, or bot walls; a blocked source is recorded as blocked, never circumvented.

The `.devcontainer` at the repository root opens a basic Python 3.11 Codespace for reading and running these tools.

## spiders/ — source-acquisition spiders

| File | What it does | Status |
|---|---|---|
| `spiders/fetch_texts.py` | Allowlist-driven fetcher: pulls a named public-domain text (e.g. a Sefaria / CCEL / Perseus / STEPBible / Open Greek & Latin source), stores it under the local corpus cache (outside this repo), writes a provenance record (URL, fetch date, licence, SHA-256, byte count) in the SOURCES.json lock-file format adopted from the ChatGPT cross-walk discipline | Working skeleton, tested on dry-run; live sources added per study |
| `spiders/discover.py` | Discovery spider: given a study's source list, checks which allowlisted hosts actually hold the text, records edition/version found, and flags anything only available paywalled or in print — never asserts an absence from one search (Project Rules) | Working skeleton |
| `spiders/monitor.py` | Change monitor: re-checks pinned source URLs on a schedule, diffs hashes against SOURCES.json, and files a change note when an edition, translation, or museum/university page changes under a claim that cites it | Written; scheduled only when Calvin asks |

## sources/ — the source registry

| File | What it is | Status |
|---|---|---|
| `sources/allowlist.json` | The hosts/texts the spiders may touch, each with licence basis (public domain, CC-BY, CC-BY-SA, open access) and the corpus items it serves | v1 filed with the corpus inventory |
| `sources/build_sources_lock.py` | Builds/validates `SOURCES.json`: every acquired text pinned with id, URL, SHA-256, byte count, citation, licence, release/edition — refuses any entry missing a field | Working; lock file grows per study |

## ledger/ — claim-ledger machinery

| File | What it does | Status |
|---|---|---|
| `ledger/build_ledger.py` | Builds the claim ledger (and the site's `data.json` claims section) from the per-study claim tables: each claim carries its verdict (holds / partly / doesn't / can't verify), primary-source citations, and the study it lives in. Refuses duplicate claim IDs — the v21.3 two-score-lines lesson from the Tim Project | Working skeleton |
| `ledger/tally.py` | Recomputes every study's verdict tally from its claim table and checks it against the tally printed in the study — a mismatch fails the build | Working skeleton |

## crosswalk/ — ChatGPT-repo cross-walk tools

| File | What it does | Status |
|---|---|---|
| `crosswalk/diff_inbox.py` | Snapshots `calvinjohnssr/bible-chatgpt-research`, diffs it against the last snapshot, and lists new/changed files for the next cross-walk — the inbox is read-only from our side; nothing is executed from it | Working skeleton; first run after ChatGPT files its first work |

## sitebuild/ — site machinery

| File | What it does | Status |
|---|---|---|
| `sitebuild/build_ai_library.py` | Builds `ai/manifest.json` (byte counts + SHA-256 for every ai/ file) and regenerates the ai/ README index table from file headers, so the library index can never drift from the files | Working skeleton |
| `sitebuild/build_recent.py` | Builds `recent.json` for the self-resetting Last 24 Hours section from dated filing entries | Working skeleton |
| `sitebuild/check_links.py` | Checks every internal link in the built site resolves to a real file before a deploy is reported live | Working skeleton |

*Maintained by Calvin Lee Johns Sr. and Muse. New code is filed here when the study that owns it is filed — same rule as the Tim Project: update both sites after every finished task, verified live on both hosts.*
