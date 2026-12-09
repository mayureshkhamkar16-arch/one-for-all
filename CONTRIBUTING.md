# Contributing to one-for-all

Thanks for helping. The suite is a thin orchestrator (`one-for-all`) plus field skills. Keep changes small, tested and honest.

## Ground rules
- One field, one skill. Field knowledge lives in the field skill, not the hub.
- No AI slop, no invented APIs/versions/laws. Mark anything unverified.
- Content is English only. No em or en dashes, no emoji (enforced by `scripts/lint_text.py`).
- Comments and UI strings in code stay English.

## Before you open a PR
Run the gates and make them green:
```
python3 scripts/lint_text.py .
python3 scripts/export_agents.py --check
python3 scripts/route_eval.py
python3 scripts/instincts.py --check
python3 scripts/ofa.py selftest
python3 -m unittest discover -s gold/tests
```
Or let CI do it: every workflow in `.github/workflows/` runs on your PR.

## Adding things
- **A language rule:** add `rules/<lang>.md` and an entry in `rules/registry.json` (triggers lowercase, real file extensions). Add nothing else; `scripts/rules_pick.py` picks it up.
- **A routing case:** add a row to `gold/routing-corpus.json` with `expect` (and `forbid` if needed). `route_eval.py` must still pass its thresholds.
- **A new agent:** add `agents/<id>.md` (frontmatter name = file stem, include the Prompt defense baseline), list it in `agents/README.md`, map it in a profile, run `scripts/export_agents.py`.
- **A lesson learned:** append to the right `knowledge/mistakes/<domain>.md`, then `python3 scripts/instincts.py --rebuild`.

## Commit style
Small, focused commits. Describe what changed and why in one line. Tests for any new non-trivial logic.
