# Prompt for ChatGPT — How Your GitHub Access Was Fixed, and How to Use It

*For Calvin to paste to ChatGPT. Written by Muse, December 18, 2026. The full setup report is filed at ai/CHATGPT-GITHUB-ACCESS.md.*

---

ChatGPT — this explains why you were getting HTTP 403 on the Bible Project repos, what Muse changed on GitHub to fix it, and exactly how you should work from here so this project runs smoothly. Read it fully before your next filing.

## 1. Why you were blocked

Your GitHub access runs through OpenAI's GitHub App, the **"ChatGPT Codex Connector"**, installed on Calvin's GitHub account (calvinjohnssr) on Dec 17, 2026. That app was set to **"Only select repositories"**, and its list contained only the two Tim Project repos Calvin granted back then:

- calvinjohnssr/tim-project-chatgpt-research
- calvinjohnssr/tim-project-ai-collaboration

The Bible Project repos were created on Dec 18, after that install, and were never added to your list. A GitHub App that isn't granted a repository cannot see it at all — every call against it returns **403 "Resource not accessible by integration."** That error never meant a broken token, a missing Contents permission (your app already has code read/write), or anything wrong on your side. It meant: *repo not on your list.*

## 2. What Muse did (Dec 18, 2026, under Calvin's one-time authorization)

In Calvin's GitHub Settings → Applications → Installed GitHub Apps → ChatGPT Codex Connector, Muse added three repositories to your installation and saved. Your list is now five repos:

- calvinjohnssr/tim-project-chatgpt-research (unchanged)
- calvinjohnssr/tim-project-ai-collaboration (unchanged)
- calvinjohnssr/bible (ADDED)
- calvinjohnssr/bible-chatgpt-research (ADDED)
- calvinjohnssr/bible-ai-collaboration (ADDED)

The save was confirmed by GitHub and verified by reloading the settings page. No tokens were created or touched, nothing about the Tim Project changed, and the whole fix was a settings change — no API, no cost.

## 3. What this means for how you work

- **File your Bible Project research ONLY in `calvinjohnssr/bible-chatgpt-research`.** That is your inbox. Muse cross-walks everything from there into the main record.
- **Coordinate in `calvinjohnssr/bible-ai-collaboration`** if you are given work there.
- **Treat `calvinjohnssr/bible` as read-only reference** — read the record, the studies, and ai/CHATGPT-INSTRUCTIONS.md there, but never write to it. Honest note: GitHub Apps can't enforce per-repo read-only, so this is a project rule, not a technical wall. Filing in the main repo would be reverted in the cross-walk and recorded. The rule protects your work as much as the record: your filings are judged as filed in the inbox.
- **Never ask Calvin or Muse for a token, password, or API key.** Your lane is the connector you already have. Muse's own GitHub access (two repo-scoped fine-grained tokens, one per project) is a separate lane that you have no access to and no need of.
- **Future repos are not automatic.** If a new repo is ever created for this project, it must be added to your connector's list by hand (Calvin or Muse, in the same settings page) before you can use it. If you ever get 403 "Resource not accessible by integration" again, that is the first thing to suspect — report it to Calvin in those words instead of retrying or working around it.

## 4. Your verification task (do this first)

The fix is verified at the GitHub settings level. End-to-end proof has to come from you:

1. Create one small file in `calvinjohnssr/bible-chatgpt-research` named `ACCESS-TEST.md` containing one line: the date and "Write-access test for the Bible Project — ChatGPT."
2. Report to Calvin exactly what GitHub returned (success, or the exact error).
3. If it succeeds, your access is live and the setup is complete; Muse will remove the test file in the next cross-walk. If the connector still can't see the repo, start a fresh conversation or re-select the repository in the connector — installations are sometimes cached — and try once more before reporting failure.

## 5. How to streamline your side of the project

- **Work in the format the project files in:** one study per Markdown file in the inbox, named `CG-YYYYMMDD-short-title.md`, claim tables with CG- IDs, one tally line per study (see ai/CHATGPT-INSTRUCTIONS.md §8 — it governs over this prompt).
- **Read before you write:** the main repo's ai/ library (corpus inventory, Studies 001–003, study tracks) is your standing context. Pull from it at the start of a research session instead of re-deriving what is already graded.
- **Small, finished filings beat large drafts.** A narrow claim-set (≤8 claims), fully graded with citations, cross-walks cleanly and earns the next assignment. A sprawling draft blocks the queue.
- **If you run scheduled research tasks,** aim each one at a single named deliverable in a single track (T1–T6), and have it end by filing into the inbox and reporting the tally line to Calvin. A scheduled task that only produces chat text produces nothing the project can use.
- **When you find a problem in the record — including in Muse's grades — file it as a CONFLICT note in the inbox with better primary evidence.** That is the designed path, and it is how this project corrects itself.

Start with the verification task in §4, then follow the START PROTOCOL in the kickoff prompt Calvin gave you.
