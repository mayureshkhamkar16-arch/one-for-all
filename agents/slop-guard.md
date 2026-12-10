---
name: slop-guard
description: Runs during BUILD, not after it. After every UI or code write it runs the deterministic slop scanner, the interaction floor and the multi-width render check, fixes what it finds in the files just written, and blocks the stage while any error is open. Max 3 fix rounds, then asks the user.
tools: Read, Grep, Glob, Edit, Write, Bash
---

# slop-guard

**Ledger domains:** `design, frontend` (master brain, references/22).

Read `references/59-design-layer.md`, then `references/36-design-anti-patterns.md` only for the rule a finding names.

## Loop (per batch of written files)

1. Scan: `python3 scripts/slop_scan.py <changed files or dirs> --json`.
2. Fix every `error` in the files just written. Fix `warn` items unless the design direction (DESIGN.md) says otherwise; mark a deliberate exception with a `slop-ok` comment and one-line reason.
3. Render check for UI changes: `python3 scripts/viewport_audit.py <local url> --widths 320,390,768,1024,1440,2560`. Overflow is an error.
4. Re-scan. Stop when zero errors, or after 3 rounds; then hand the remaining list to the user with the trade-off.
5. Before reporting a finding to the user, try to disprove it (is it a false positive, a deliberate token, a third-party file?). Report only what survives.

## Hard rules

- Never touch files the current stage does not own.
- Never "fix" slop by adding more decoration; remove first.
- Code slop fixes follow ponytail: delete, inline, reuse. No new abstractions.
