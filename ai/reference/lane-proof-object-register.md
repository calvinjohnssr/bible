# Bible Project Execution Lane — Proof-Object Register

*Pre-registered known-answer anchors for the lane's commissioning tests (T1/T2 proof
legs and acceptance battery A–J; design record `reference/lane-design-bible-l1-l3.md`
§5; approvals BIBLE-L1/L2/L3, Calvin, Dec 21, 2026). Values in this register are
fixed BEFORE the lane runs. A battery result is PASS only against these values.*

## Battery E — known-answer text control (REGISTERED)

- Control file: `reference/lane-proof/control-text-e.txt` — John 1:1 in polytonic
  Greek (public-domain text tradition), UTF-8, LF line endings, one final newline.
- Original bytes: **136 bytes**.
- SHA-256 of original bytes:
  `bf2b9fd3b29a81069db1052428ecc2b7631b5816a26090a57a67253ece47e224`
- Pre-registered counts, computed over the ORIGINAL bytes (Dec 21, 2026):
  - Characters (Unicode code points, excluding the final LF): **70**
  - Tokens (whitespace-split): **17**
- Control properties: the text as committed is NFC-stable (NFC normalization is the
  identity on these bytes under Unicode data version 15.0.0). The byte pipeline is
  therefore proven by exact reproduction of the byte length, the SHA-256, and both
  counts — any decode/normalize step that altered the bytes would change at least
  one registered value.
- PASS: the job reproduces byte length, SHA-256, and both counts exactly.

## Battery C — raw binary retrieval object (SPECIFIED; pin pending the L1 build)

- Object: the battery-E control file above, byte-for-byte, hosted in the lane folder
  of `calvinjohnssr/bible-chatgpt-research` when the lane is built.
- Expected SHA-256 (the registered value the retrieval must match):
  `bf2b9fd3b29a81069db1052428ecc2b7631b5816a26090a57a67253ece47e224`
- Pinned raw URL: **to be registered here when the lane folder exists** — the URL is
  recorded in this register, with the commit it was pinned at, before battery C is
  run. Until that line is filled in, battery C is not executable and must not be
  reported as passed or failed.
- PASS: SHA-256 of the retrieved bytes equals the registered value.

## T1 / T2 proof legs

- **T1 (first proof leg):** a minimal bundle through the built lane that runs
  battery A (ChatGPT-initiated shell) and battery E against the values above.
- **T2 (second proof leg):** the checkpoint chain — battery F: a two-stage chain in
  which stage 2 reconstructs stage 1's checkpoint exactly and resumes to a final
  result identical to the single-run control.
- The remaining battery items (B, C, D, G, H, I) run as the commissioning battery
  under BIBLE-L3 once the lane folder exists; J is NOT SUPPORTED (platform fact).
- Dispositions are filed under this project's comms protocol as the legs and battery
  items execute.
