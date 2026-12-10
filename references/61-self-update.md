# 61: Self-update (OFA keeps itself current)

Entry: `python3 scripts/self_update.py check|upgrade`. Agent: `agents/self-update.md`. Command: `/ofa-update`.

## What it checks

| Signal | How | Limit |
|---|---|---|
| stale reference | last git commit per `references/**.md` | security, models, pricing 30 days; legal, SEO, design trends 90; other 180 |
| stale fact | `as_of` dates via `scripts/freshness_scan.py` | 90 days |
| package drift | npm and PyPI latest major vs majors mentioned in references | any newer major |
| OFA release | plugin.json on GitHub main vs installed | any newer version |

## Loop (weekly, or before a big project)

1. `self_update.py check` writes `.ofa/self-update.md`.
2. The `self-update` agent verifies each item with dated primary sources (two for legal or security).
3. Smallest patch, updated `as_of`, source cited. No source, no change: mark UNVERIFIED.
4. Lint, check suite, tests. Commit on `ofa-refresh-<date>`; the user merges.

Schedule it with Claude Code `/loop 7d /ofa-update`, a cron job, or a scheduled CI workflow. Offline mode (`OFA_OFFLINE=1` or `--offline`) skips network checks.
