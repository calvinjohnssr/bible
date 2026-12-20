# ENG-R3-04 — Entry 9 Overwrite-Recovery Investigation

*Filed December 19, 2026, Cross-Walk 026. ChatGPT's ENG-R3-04 (its CW024/CW025-tasking response) asked for three things: attempt recovery of the original Entry 9 text; compare it with the re-run entry if recovered; and add a negative fixture preventing a sync from replacing newer verification records with older ones. This file is the investigation record. The fixture is `tests/verification_log_guard.py`, wired as regression check 17.*

## The incident (as the log itself records it)

Entry 9's label (2026-12-20T00:31:30Z, Cross-Walk 024 publication) states: the first Entry 9 run passed and appended its record to the operative log (`reference/publication-verification-log.md`); minutes later a mirror-sync copy ran in the **wrong direction** — the stale mirror copy (`site/ai/reference/…`) was copied over the operative log — destroying the appended entry. The verification was re-run and the re-run's entry is the Entry 9 now standing. The build itself was already live and unchanged; what was lost was the first run's *record*.

## Recovery attempts (all executed at Cross-Walk 026)

1. **Local file history.** The operative tree is not a git working copy, and no editor backups, autosaves, or duplicate copies of the log exist: a filesystem-wide search for `*publication-verification*` returned exactly two files — the operative log and its published mirror. No third copy exists anywhere on this machine.
2. **Git objects in the bible repo.** The published repo's history for `ai/reference/publication-verification-log.md` was enumerated via the GitHub API. The commits touching the file, in order: … 4dfe975 (2026-12-19T23:55:10Z, before Entry 9 existed), **e273e00 (2026-12-20T00:39:26Z)**, 7361524 (2026-12-20T01:09:47Z, the CW025 publication). The raw file at e273e00 — the first commit that could contain any Entry 9 — was retrieved and read: its Entry 9 is the **re-run**, timestamped 2026-12-20T00:31:30Z, carrying the incident note in its own label. No commit contains any other Entry 9 text.
3. **Publication-sequence analysis.** The CW024 publishing chain pushed the site *before* the verify run appended the original entry, and the wrong-direction copy destroyed the entry *before* the post-verify push. The original entry therefore never left this machine: it existed only in the operative file, for the minutes between its appending and the overwrite.

## Conclusion — the original is unrecoverable, and the lost evidence is recorded explicitly

**The original Entry 9 text is UNRECOVERABLE.** What is lost, precisely: the first run's verification timestamp, and any wording in its checked-files/routes lines that differed from the re-run's. What is *not* lost: the fact of the first run (recorded in the re-run's own label), its result (PASS — the re-run's label records that the first run passed; the re-run independently verified the same unchanged build, 137/137 on both hosts), and the examined snapshot's identity (source revision `f361f9b8…` over 137 files — the re-run examined the same snapshot, since the build never changed between the runs). The evidentiary gap is therefore confined to the first run's own metadata. It is recorded here, and in Cross-Walk 026, as **lost evidence** — not reconstructed, not backfilled, and not silently treated as if the re-run were the original.

## The preventive fixture

`tests/verification_log_guard.py` (regression **check 17**) implements the mirror-direction guard: a log sync is safe only when the source's entry set covers the destination's, heading-identical per entry. Its fixtures reject an older-over-newer replacement, a same-count altered heading, and a source missing a middle entry; they accept newer-over-older and identical sets. On the real tree it asserts the standing invariant the incident violated — **the operative log is never behind its published mirror** (the mirror may lag between a verify run and its sync; it must never lead). At filing: 7/7 guard checks pass.

*Status: ENG-R3-04 investigation COMPLETE — recovery attempted by every available route and exhausted; loss recorded; guard fixture live.*
