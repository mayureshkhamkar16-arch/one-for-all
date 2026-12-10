---
description: 200-persona test swarm on your own app (functional, security, injection, load, perf, a11y, SEO, i18n, mobile, chaos), scored report, fix queue, auto-fix S1/S2 and re-run.
---

Run the `test-swarm` agent per reference 57 on `$ARGUMENTS` (default: start the local dev server and use its URL).

1. `python3 scripts/swarm.py plan --src .`
2. `python3 scripts/swarm.py run <url> --src . [--deep] [--rate-path <auth route>]`
3. Fix S1 then S2 from `.ofa/swarm/fix-queue.md`, re-run, max 3 loops.
4. Report score before and after plus `.ofa/swarm/report.md`.

Own app or authorized targets only.
