# Publication Verification Log (ENG-03)

*Opened December 19, 2026, at Cross-Walk 019, adopting ChatGPT's ENG-03 (Round 2 filing). This log is the reader-accessible record D-58 requires: for every publication, the actual post-deployment verification — kept separate from the build-time record, because a verification happens after a build and must never be written back into the artifact it verifies (`publication.json`'s `deployment_verified_utc` stays null at build by design, S-09/D-35).*

## Rules of this log

1. **Append-only.** An entry is never edited, reordered, or deleted. A failed or incomplete verification remains visible permanently; a re-verification is a new entry, not a repair of the old one.
2. **One entry per verification run**, appended by the publishing pass (Rule 38) using `site/code/sitebuild/verify_publication.py` — or, where a check was done by hand, written in the same fields with the method stated as manual.
3. **Every entry carries:** source revision (the ai-library manifest digest and file count) · publication revision (publication.json's build stamp) · host verified · actual verification timestamp · files or routes checked · verification method · result · outstanding limitations.
4. **Scope honesty.** Live-host retrieval and header comparison are what this log records. Rendered-browser testing is a different activity (D-07/D-26) and is never implied by an entry here.
5. **History.** This log opens at Cross-Walk 019. The dual-host verifications of the earlier publications (Cross-Walks 012–018) stand in those cross-walks' own records and are **not** backfilled into this log — an entry here is written at the time of its verification, or not at all.

## Entry 1 — 2026-12-19T20:54:34Z — DEMONSTRATION — LOCALHOST DRY RUN (not a live publication verification; a plain local file server does not apply _headers, so the canonical-host header check fails locally by construction — the entry also demonstrates that a failed verification stays visible in this log)

- **Source revision:** ai-library manifest SHA-256 `ce9f440b7586acce1319dae309c3509c3fa83ffc5a0613f2ff63ff892c1719c6` over 115 files.
- **Publication revision:** built 2026-12-19T20:53:57Z (publication.json); research data generated 2026-12-19T19:09:33Z.
- **Host verified:** Cloudflare Pages (canonical) — http://127.0.0.1:8901
- **Result:** FAIL
- **Files / routes checked:** route / -> 200; route /overview.html -> 200; route /docs.html -> 200; route /ai.html -> 200; route /security.html -> 200; route /progress.html -> 200; route /investigations/ch-001.html -> 200; route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; ai/reference/claim-register.md sha256 MATCH vs manifest; ai/reference/corrections-register.md sha256 MATCH vs manifest; ai/reference/adversarial-challenge-register.md sha256 MATCH vs manifest; host manifest digest MATCH vs publication.json source_revision; header content-security-policy: ABSENT on host; header strict-transport-security: ABSENT on host; header x-frame-options: ABSENT on host; header x-content-type-options: ABSENT on host; header referrer-policy: ABSENT on host
- **Host verified:** GitHub Pages (mirror) — http://127.0.0.1:8901
- **Result:** PASS
- **Files / routes checked:** route / -> 200; route /overview.html -> 200; route /docs.html -> 200; route /ai.html -> 200; route /security.html -> 200; route /progress.html -> 200; route /investigations/ch-001.html -> 200; route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; ai/reference/claim-register.md sha256 MATCH vs manifest; ai/reference/corrections-register.md sha256 MATCH vs manifest; ai/reference/adversarial-challenge-register.md sha256 MATCH vs manifest; host manifest digest MATCH vs publication.json source_revision
- **Verification method:** live HTTP retrieval by verify_publication.py (route status; SHA-256 of sampled library files vs the local manifest; host manifest digest vs publication.json; canonical-host response headers vs site/_headers).
- **Outstanding limitations:** rendered-browser testing not performed (D-07/D-26 outstanding); sampled files only, not the full library; header comparison covers the canonical host — the mirror cannot set response headers (platform limit, Audit 001).

## Entry 2 — 2026-12-19T21:01:11Z — Round 2 publication (CW019)

- **Source revision:** ai-library manifest SHA-256 `b750d509a1fc6c45dc109bd67b93cdcf512fccd335093bf78be078015ec2e45e` over 118 files.
- **Publication revision:** built 2026-12-19T20:56:00Z (publication.json); research data generated 2026-12-19T19:09:33Z.
- **Host verified:** Cloudflare Pages (canonical) — https://bible-project-ahh.pages.dev
- **Result:** PASS
- **Files / routes checked:** route / -> 200; route /overview.html -> 200; route /docs.html -> 200; route /ai.html -> 200; route /security.html -> 200; route /progress.html -> 200; route /investigations/ch-001.html -> 200; route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; ai/reference/claim-register.md sha256 MATCH vs manifest; ai/reference/corrections-register.md sha256 MATCH vs manifest; ai/reference/adversarial-challenge-register.md sha256 MATCH vs manifest; host manifest digest MATCH vs publication.json source_revision; header content-security-policy: MATCH; header strict-transport-security: MATCH; header x-frame-options: MATCH; header x-content-type-options: MATCH; header referrer-policy: MATCH
- **Host verified:** GitHub Pages (mirror) — https://calvinjohnssr.github.io/bible
- **Result:** PASS
- **Files / routes checked:** route / -> 200; route /overview.html -> 200; route /docs.html -> 200; route /ai.html -> 200; route /security.html -> 200; route /progress.html -> 200; route /investigations/ch-001.html -> 200; route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; ai/reference/claim-register.md sha256 MATCH vs manifest; ai/reference/corrections-register.md sha256 MATCH vs manifest; ai/reference/adversarial-challenge-register.md sha256 MATCH vs manifest; host manifest digest MATCH vs publication.json source_revision
- **Verification method:** live HTTP retrieval by verify_publication.py (route status; SHA-256 of sampled library files vs the local manifest; host manifest digest vs publication.json; canonical-host response headers vs site/_headers).
- **Outstanding limitations:** rendered-browser testing not performed (D-07/D-26 outstanding); sampled files only, not the full library; header comparison covers the canonical host — the mirror cannot set response headers (platform limit, Audit 001).

## Entry 3 — 2026-12-19T21:32:45Z — Round 3 opening publication (CW020)

- **Source revision:** ai-library manifest SHA-256 `e30aa52936f0d4059275db2104433c18faf3fe3223b0bcd5c253319b1ad4cf63` over 121 files.
- **Publication revision:** built 2026-12-19T21:27:10Z (publication.json); research data generated 2026-12-19T19:09:33Z.
- **Host verified:** Cloudflare Pages (canonical) — https://bible-project-ahh.pages.dev
- **Result:** PASS
- **Files / routes checked:** route / -> 200; route /overview.html -> 200 (redirects followed: 308); route /docs.html -> 200 (redirects followed: 308); route /ai.html -> 200 (redirects followed: 308); route /security.html -> 200 (redirects followed: 308); route /progress.html -> 200 (redirects followed: 308); route /investigations/ch-001.html -> 200 (redirects followed: 308); route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; host publication.json MATCHES local publication record; FULL manifest check: 121/121 files fetched and hash-compared; all MATCH; host manifest digest MATCH vs publication.json source_revision; header content-security-policy: MATCH; header strict-transport-security: MATCH; header x-frame-options: MATCH; header x-content-type-options: MATCH; header referrer-policy: MATCH
- **Host verified:** GitHub Pages (mirror) — https://calvinjohnssr.github.io/bible
- **Result:** PASS
- **Files / routes checked:** route / -> 200; route /overview.html -> 200; route /docs.html -> 200; route /ai.html -> 200; route /security.html -> 200; route /progress.html -> 200; route /investigations/ch-001.html -> 200; route /data.json -> 200; route /publication.json -> 200; route /recent.json -> 200; route /ai/manifest.json -> 200; route /ai/QUEUE.md -> 200; host publication.json MATCHES local publication record; FULL manifest check: 121/121 files fetched and hash-compared; all MATCH; host manifest digest MATCH vs publication.json source_revision
- **Verification method:** live HTTP retrieval by verify_publication.py (route status with redirect chains reported; per-route content needles and JSON validity; SHA-256 of sampled library files vs the local manifest; host manifest digest and host publication.json vs the local publication record; canonical-host response headers vs site/_headers).
- **Outstanding limitations:** rendered-browser testing not performed (D-07/D-26 outstanding); complete manifest check run (--full): every manifest file hash-compared; header comparison covers the canonical host — the mirror cannot set response headers (platform limit, Audit 001).

## Self-reference note — appended December 19, 2026 (Cross-Walk 021, ENG-R3-03) — entries above untouched

*ChatGPT's CW020 response (§2, ENG-R3-03) raised the self-reference structure of this log; the analysis below is Muse's, from the artefacts. It clarifies what each entry above examined; it alters no entry.*

**The dependency chain, exactly.** This log is itself a file in the ai-library it helps verify (manifest path `reference/publication-verification-log.md`). Therefore: appending an entry changes this file → changes the manifest that covers it → changes the manifest digest → the snapshot that *carries* an entry is always a **later** snapshot than the one the entry *examined*. No entry can verify the snapshot that contains it, and none above purports to.

**Standing rule (adopted at Cross-Walk 021; also SR-6 clause 5).** Every entry names the immutable source revision and manifest digest it examined. An entry never claims coverage of its own containing snapshot. This log's own publication is verified by the **next** entry, never by itself.

**Which snapshot each entry examined, and which carries it:**
- **Entry 1** examined manifest `ce9f440b…` over 115 files (publication built 2026-12-19T20:53:57Z). The entry is timestamped 20:54:34Z and was appended by the dry run itself, after the build it examined — the examined snapshot cannot contain it. Entry 1 was first carried by the Cross-Walk 019 build snapshot (manifest `b750d509…`, 118 files).
- **Entry 2** examined manifest `b750d509…` over 118 files — in which this log carried Entry 1 only. Entry 2's carrying snapshot (the republication that first served the log with Entry 2 appended) had manifest `8b60a1cd…` (identified at Cross-Walk 020, whose divergence check caught `publication.json` standing stale against it). That carrying snapshot was never the named subject of a verification entry; the log content it carried was subsequently hash-compared as one of the 121 files in Entry 3's full run.
- **Entry 3** examined manifest `e30aa529…` over 121 files — in which this log carried Entries 1–2 (its full run hash-compared that log file among the 121). Entry 3's carrying snapshot is the republication that followed its appending: the manifest now standing in the tree (SHA-256 `5f3c1da2…` over 121 files, the log now 9,508 bytes including Entry 3). That snapshot is named by **no** entry yet; `publication.json` still stamps `e30aa529…`. Under the standing rule, its verification belongs to the next entry (Entry 4) at the next publication pass — until then its verification state is, precisely, **not yet verified as a snapshot**, and nothing in Entry 3 should be read as covering it.

**Wording check.** Each entry above names its examined revision in its "Source revision" field and claims no coverage beyond it; no wording defect arises, and no correction (CORR) is filed. The gap this note closes is explanatory, not textual: a reader could previously have assumed an entry covered the state of the site they read it on. It does not, and now the log says so.
