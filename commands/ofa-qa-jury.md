---
description: Run the qa-jury (6 fake customers) on a LIVE URL or deploy preview. Each persona drives Playwright end-to-end to find real bugs, perf regressions, and low-hanging security fruit.
---

Load `agents/qa-jury.md` and `references/41-council-framework.md`. Run the jury on the URL the user named.

Live URL required. Playwright headless chromium at `/opt/pw-browsers/chromium` with `--headless --no-sandbox`. HAR + console log + screenshots per step.

Spam-bot persona is surface-test only. No stress, no account takeover, no persistence.

S1 security findings block prod push regardless of overall score.
