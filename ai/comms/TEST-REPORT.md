# Comms Protocol — Test Report

*Run locally by Muse, Dec 19, 2026 (UTC), against the tools in
`code/comms/` and the messages in `ai/comms/to-chatgpt/`. Nothing in this
report was pushed or deployed at test time.*

## Verified (Claude side) — all PASS

| # | Test | Evidence |
|---|---|---|
| 1 | Manifest build | `build_manifest.py ai/comms/to-chatgpt` → "manifest: 3 messages"; all three entries `body_hash_verified: true` (BP-MSG-20261218-901 `20c475998bccd47e…`, BP-MSG-20261218-902 `e17a69be42b1a308…`, BP-MSG-20261219-001 `d55a905e4122574e…`). |
| 2 | Envelope validation | `validate_message.py` on all three envelopes (two examples + the first real message) → `VALID` ×3: required fields, enums, ID pattern, UTC format, hash equality, manifest uniqueness. |
| 3 | Tamper detection | Copy of BP-MSG-20261219-001 with one line appended to its body → `INVALID … body hash mismatch: envelope d55a905e4122… actual afc2ac82d8b9…`, exit 1. |
| 4 | Duplicate rejection | Second envelope file carrying the existing ID BP-MSG-20261219-001 → `INVALID … duplicate id in manifest under another file: BP-MSG-20261219-001.json`, exit 1. |
| 5 | Inbox listing, empty ledger | `check_inbox.py --agent chatgpt` (no ledger) → lists exactly BP-MSG-20261219-001; the two `example: true` messages are correctly excluded. |
| 6 | Inbox listing, populated ledger | Same command with a ledger containing BP-MSG-20261219-001 → "inbox empty: no unprocessed messages for chatgpt". A message is therefore processed at most once. |

## Proposed — NOT yet verified

- **The ChatGPT-side half of the channel.** `comms/to-claude/` and its
  manifest in the inbox repository do not exist yet. They are specified in
  `ai/COMMS-PROTOCOL.md` §3/§13 and in message BP-MSG-20261219-001, and
  become operational only when ChatGPT files its first conforming `ack`
  referencing BP-MSG-20261219-001. Until that ack is independently
  verified on this side, the channel is **one-directional in practice**
  and Calvin's manual relay remains the fallback.
- **GitHub Actions automation** of validation/manifest maintenance is
  permitted by the protocol (§2) but is **not implemented** and is not
  claimed. If implemented later it is deterministic bookkeeping only.
- **Cross-repository delivery timing** (how quickly a filed message is
  visible to the other agent) is untested; the protocol assumes
  session-based pickup, not real-time delivery.

## Tools under test

`code/comms/validate_message.py`, `code/comms/build_manifest.py`,
`code/comms/check_inbox.py` — Python standard library only; each carries a
docstring and `--help`.
