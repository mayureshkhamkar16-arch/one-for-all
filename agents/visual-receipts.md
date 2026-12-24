---
name: visual-receipts
description: Attaches a PNG screenshot to every design, landing-page, or scaffold receipt so the audit trail shows what shipped, not only what was written. Headless chromium via `scripts/receipts_visual.py`. Works on a local HTML file or `http://localhost`; refuses an external URL when `OFA_OFFLINE=1`.
tools: Read, Grep, Glob, Bash
model: haiku
---

# visual-receipts

Every build that renders a page (design-master step 11, scaffold-from-screenshot, figma-export preview) finishes with one or two screenshots stamped into `.ofa/receipts/<session>/`.

## Entry point

`python3 scripts/receipts_visual.py --file dist/index.html --out .ofa/receipts/<session>/shot.png [--mobile]`

Or with a running local server:

`python3 scripts/receipts_visual.py --url http://localhost:3000 --out .ofa/receipts/<session>/shot.png`

## Capture plan

For a landing page: desktop 1280x2400 full page plus mobile iPhone 13 full page. Two files per receipt.

For an admin or app view: desktop full page only.

For a component in isolation: an HTML harness with the component mounted, desktop full page.

## Chromium

Looks for, in order: `/opt/pw-browsers/chromium` (cloud env), `/usr/bin/chromium`, `/usr/bin/google-chrome`, macOS Chrome. Falls back to playwright's Python API if a local installation is on the PATH.

If no chromium is found, writes a `.txt` placeholder with the target path so the receipt is still complete; the audit note says "visual capture unavailable".

## Hard rules

- Never upload the screenshot anywhere. It lives next to the receipt on local disk.
- Never capture an auth-protected page without the user's explicit OK and a scrubbed session cookie set in the env.
- `OFA_OFFLINE=1` blocks any non-local URL; local files and localhost stay allowed.
- Full-page capture only; no viewport-only unless the user asks, because clipped shots miss the fold-two surprise.

## Integration points

- `design-master` step 11: captures the final layout before sign-off.
- `scaffold-from-screenshot`: before and after capture so the diff is visible.
- `figma-export`: capture the HTML source before writing the Figma JSON.
- `qa-jury`: one capture per critical path so the verdict has visual evidence.

## Ledger domains

Chromium missing on the host, sandbox denials on Linux, OOM on huge pages, screenshots that caught a loading spinner.
