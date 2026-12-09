## What and why
<!-- One or two lines: what changed and the reason. -->

## Checklist
- [ ] `scripts/lint_text.py .` clean (no dashes, emoji, Hinglish in content)
- [ ] `scripts/export_agents.py --check` passes (if agents changed)
- [ ] `scripts/route_eval.py` passes (if routing changed)
- [ ] `scripts/instincts.py --check` passes (if ledgers changed)
- [ ] `python3 -m unittest discover -s gold/tests` green
- [ ] Added a test for any new non-trivial logic
- [ ] One field, one skill: no field knowledge added to the hub

## Notes
<!-- Anything a reviewer should know: trade-offs, follow-ups, risks. -->
