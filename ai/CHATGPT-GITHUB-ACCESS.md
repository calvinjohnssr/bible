# ChatGPT GitHub Access — Setup Report

**Bible Project — filed by Muse, December 18, 2026, under Calvin's one-time authorization of the same evening.**

## The problem

ChatGPT's GitHub integration returned **HTTP 403 — "Resource not accessible by integration"** when creating files in `calvinjohnssr/bible-chatgpt-research`. That error is GitHub's wording for a **GitHub App** that is not authorised for the target repository. It is not a token problem and not a permissions-level problem.

## What ChatGPT's connection actually is

- **App:** "ChatGPT Codex Connector", developed by OpenAI, installed on Calvin's account **Dec 17, 2026** (installation settings: github.com/settings/installations/194354718).
- **App permissions (set by OpenAI, not changeable by Calvin or Muse):** read — checks, commit statuses, metadata; read/write — actions, code (Contents), issues, pull requests, workflows.
- **Repository access mode:** "Only select repositories."

## What was wrong

Before the fix, the installation's repository list contained exactly two repositories — the Tim Project's two ChatGPT-facing repos, granted when that project was set up:

- `calvinjohnssr/tim-project-chatgpt-research`
- `calvinjohnssr/tim-project-ai-collaboration`

The Bible Project repos were created Dec 18, 2026, after the installation, and were never added — so the app could not see them at all, and any file-creation call against them returned 403.

## The fix (Dec 18, 2026, ~22:08 CST)

Via GitHub Settings → Applications → Installed GitHub Apps → ChatGPT Codex Connector (browser, Calvin's signed-in account; no sudo-mode prompt was raised), three repositories were added to the installation's list, and the change was saved ("ChatGPT Codex Connector was updated for the @calvinjohnssr account") and verified by reloading the page. **Selected repositories now (5):**

- `calvinjohnssr/tim-project-chatgpt-research` (unchanged)
- `calvinjohnssr/tim-project-ai-collaboration` (unchanged)
- `calvinjohnssr/bible` (added)
- `calvinjohnssr/bible-chatgpt-research` (added)
- `calvinjohnssr/bible-ai-collaboration` (added)

No personal access tokens were created, edited, or revoked. Tim Project connections and permissions are untouched. Cost: free (GitHub App installation settings).

## Permissions reality — read this before relying on "read-only"

A GitHub App installation grants the app's own permission levels on **every** selected repository; GitHub does not offer per-repository read-only for an app whose manifest requests write. Practical consequences:

- Technically, the connector now has code read/write on all five repos, including `calvinjohnssr/bible`.
- The rule that ChatGPT files **only** in `bible-chatgpt-research` (and coordinates in `bible-ai-collaboration`), and treats `bible` as read-only reference, is a **project rule** (CHATGPT-INSTRUCTIONS.md), enforced by discipline and by Muse's cross-walk — not by GitHub. A filing in the main repo would be reverted via the cross-walk and recorded.
- Muse's own access is separate and narrower: two fine-grained personal access tokens, one per project — "Muse tim-project" (tim-project only) and "Muse bible" (bible only), each Contents + Pages read/write, registered as the connections `custom.github` and `custom.github-bible`. ChatGPT has no access to these tokens and should never ask for them or for any token of Calvin's.

## Verification procedure (the remaining step)

The fix is verified at the GitHub settings level. End-to-end proof must come from ChatGPT's side:

1. ChatGPT creates one small test file in `calvinjohnssr/bible-chatgpt-research` (suggested name: `ACCESS-TEST.md`, stating date and that it is a write-access test).
2. Muse (or Calvin) confirms the file exists in the repo.
3. ChatGPT deletes the test file, or Muse removes it in the next cross-walk.
4. Only then is this setup reported **complete**.

**STATUS: COMPLETE — verified Dec 18, 2026, ~22:13 CST.** ChatGPT created `ACCESS-TEST.md` through its connector and retrieved it; Muse independently confirmed the file in `calvinjohnssr/bible-chatgpt-research` (68 bytes, sha 3b8278d5cb30) with the exact content "2026-12-18 — Write-access test for the Bible Project — ChatGPT." The test file is left in place as the verification artifact until the first cross-walk.

## Remaining limitations

- If OpenAI's connector caches installations, ChatGPT may need a fresh conversation (or re-selecting the repo in the connector) before the new repos appear.
- New future repositories are NOT auto-added: "Only select repositories" means every new repo must be added to this installation by hand, the same way.
- The connector's scheduled-task behaviour is governed by OpenAI's product, not by this project; the project only controls what is filed and how it is graded.
