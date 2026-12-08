# Contributing

Thanks for wanting to improve one-for-all. The bar is high because this is a skill many people run across many projects; a bug lands in a lot of sessions at once. Keep diffs minimal and the message tight.

## Before you open a pull request

1. Run the text linter. It fails on emojis, em dashes, en dashes, and a handful of other AI-slop markers.
   ```
   python3 -I scripts/lint_text.py .
   ```
2. Run the gold tests.
   ```
   python3 -m unittest discover -s gold/tests -p "test_*.py"
   ```
3. If you added or changed an agent file under `agents/`, regenerate `dist/` and commit the result.
   ```
   python3 scripts/export_agents.py
   python3 scripts/export_agents.py --check
   ```
4. Add or update a ledger entry under `knowledge/mistakes/<domain>.md` if your change fixes a class of mistake.

## Style rules (hard)

- No emojis in any committed file (code, markdown, JSON, YAML).
- No em dashes (U+2014) or en dashes (U+2013). Use a hyphen, a comma, a colon, parentheses, or a new sentence.
- Proper grammar. Avoid filler words. One sentence per idea.
- Comments explain why, not what. Keep them short.
- Code: the minimum that works. No dead code. No `TODO` stubs that will rot.
- Tests for new non-trivial logic: happy, empty, max-n triad per `references/23-dsa.md`.

## Adding a reference

Reference files live under `references/`. Number them so the routing table in `SKILL.md` stays stable. Add the routing row in `SKILL.md`.

## Adding an agent

1. Author in `agents/<name>.md` with YAML front matter (`name`, `description`, `tools`).
2. Regenerate `dist/` with `scripts/export_agents.py`.
3. Add a specialist row to `references/13-specialist-skills.md`.
4. Add the trigger to the routing table in `SKILL.md`.
5. Add a mistake-ledger file under `knowledge/mistakes/<name-or-domain>.md` if the agent's domain does not have one.

## Adding a slash command

1. Create `commands/ofa-<verb>.md` with YAML front matter and a short body.
2. Include a receipt-writing line in the command body.
3. Update the commands list in `README.md` and `SKILL.md`.
4. Keep the `/ofa-` prefix to avoid collisions.

## Adding a hook

1. Add the entry to `hooks/hooks.json` under the right event (`SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`, etc.).
2. Keep blocking hooks (`exit 2`) to things that are nearly always wrong. Everything else should warn, not block.
3. Add a row to the table in `hooks/README.md`.
4. Add an env toggle if the hook is ever annoying in practice.

## Reporting a bug

Open an issue with: what you ran, what you expected, what happened, versions (Claude Code, Python, OS), and the last five lines of the receipt if the stage wrote one.

## Security

Do not open a public issue for a security problem. Email the maintainer address in `package.json` or the repo profile, and include a proof of concept.
