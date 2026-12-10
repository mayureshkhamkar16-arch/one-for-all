---
description: Make slow code fast and prove it still behaves the same - profile the real run, record the original, rewrite, gate on identical answers plus fresh inputs plus a measured speed-up.
---

Run the `speed-engineer` agent per reference 65 on `$ARGUMENTS` (a slow command, page, function or path; default: ask which command is slow).

1. `python3 scripts/speed.py profile -- <slow command>` to find the hot function (or `scan <src>` for slow patterns).
2. `python3 scripts/speed.py record <name> --fn <file>:<func> --inputs <cases.jsonl>` (or `--cmd "<command>"`).
3. Rewrite the unit: better structure or algorithm (reference 23), batching, caching.
4. `python3 scripts/speed.py gate <name>` until PASS, max 3 rewrites, else `restore <name>` and ask.
5. Report before and after milliseconds, the speedup and the cases matched.
