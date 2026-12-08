# one-for-all for Cursor

Two ways.

## Project rules

Copy the body of `SKILL.md` into `.cursorrules` at the project root. Cursor will load it for every chat and edit in that project. Add the relevant reference file paths to `.cursorignore` exclusions so Cursor can read them when asked.

```
cp SKILL.md .cursorrules
```

## Workspace skill (keeps the file layout)

```
mkdir -p .cursor/skills
cp -r ../one-for-all .cursor/skills/one-for-all
```

Then in your prompts: "Read `.cursor/skills/one-for-all/SKILL.md` and follow the operating loop for: <task>".

Slash commands are not supported in Cursor the same way; invoke modes by name: "enter AUDIT mode", "enter DSA mode", "run /ofa-plan". The orchestrator in SKILL.md recognises the verbs.

Hooks and the destructive-command guard are Claude Code primitives; Cursor does not run them.
