---
name: offline-mode
description: Switches OFA into air-gapped mode so no stage, no agent, and no script reaches the public network. Reads `OFA_OFFLINE=1`; every integration, research, radar, legal-alerts, streams, and visual-receipts-with-remote-url path refuses with a clear message. Useful for sensitive codebases, flights, demos, or CI pipelines without egress.
tools: Read, Grep, Glob, Bash
---

# offline-mode

Flips a single environment variable and every piece of OFA that would hit the public internet refuses until the flag is cleared.

## Toggle

- On: `export OFA_OFFLINE=1`
- Off: `unset OFA_OFFLINE`
- Per-session: prepend to the command: `OFA_OFFLINE=1 /ofa-build ...`

## What stays available

- Every stage that works on local files: plan, build, audit, harden on the current repo, verify, ship (minus external posts), dsa, ledger, map, memory, gan, council, redteam, unslop, brag, diagram, doc, migration, cost (local estimators), rollback, doctor, export.
- Juries that read local artifacts (design-jury, code-review-jury, migration-safety, security-jury, legal-jury) stay on.
- Visual receipts on a local file path or on `http://localhost` stay on.

## What refuses

- `research-streams`, `competitor-radar`, `legal-change-alerts` (fetch public URLs).
- `integrations` scripts (github.py, slack.py, linear.py, notion.py).
- `reverse-engineer` (fetches a public URL).
- `qa-jury` on an external URL; a local Playwright target is fine.
- `visual-receipts` with `--url` pointing at a non-local host.

Each refuses with a one-line message naming `OFA_OFFLINE` and the fix.

## Receipts

Every stage receipt stamps `offline: true` when the flag was set, so the audit trail stays honest.

## Hard rules

- Never silently skip a step. Always say "refused: OFA_OFFLINE" in the receipt and in the user-facing message.
- Never cache a previous external result and present it as fresh while offline.
- Never fall back to a bundled snapshot; a stale answer is worse than no answer in legal and security work.

## Ledger domains

Forgotten `unset` after offline work, scripts that bypass the proxy, a cached rule mistaken for current law.
