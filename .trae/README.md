# one-for-all for Trae

Trae reads `AGENTS.md`. Copy it:

```
cp AGENTS.md .
```

And point Trae at the `agents/` folder for the specialists (`.trae/agents/`):

```
mkdir -p .trae/agents
cp dist/codex-agents/*.toml .trae/agents/
```

Slash commands: see Trae's own docs for custom commands; copy files from `commands/` if supported.

Hooks and the destructive-command guard do not apply; Trae has its own tool policy.
