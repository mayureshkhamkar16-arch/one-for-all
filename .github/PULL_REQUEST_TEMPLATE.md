## Summary

One paragraph. What changed, why now.

## Scope

- [ ] References (`references/`)
- [ ] Agents (`agents/`)
- [ ] Commands (`commands/`)
- [ ] Rules (`rules/`)
- [ ] Scripts (`scripts/`)
- [ ] Hooks (`hooks/`)
- [ ] Docs (README, INSTALL, SECURITY, CHANGELOG, CONTRIBUTING)

## Checklist

- [ ] `python3 -I scripts/lint_text.py .` passes (no em-dashes, no emojis).
- [ ] `python3 scripts/check_suite.py` passes.
- [ ] `python3 scripts/export_agents.py` run if `agents/` changed.
- [ ] CHANGELOG entry added under the matching version.
- [ ] No new pip dependency.
- [ ] No net-new network call at runtime.
- [ ] Stayed inside the existing stage model.

## Receipts

Paste the output of any new or changed script, so the reviewer sees what the diff does.
