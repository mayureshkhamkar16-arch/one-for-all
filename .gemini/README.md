# one-for-all for Gemini CLI

Point Gemini at `SKILL.md` and the reference it needs for the task.

```
gemini -p "$(cat SKILL.md) $(cat references/23-dsa.md) <your task>"
```

For session-level memory, place `AGENTS.md` in the project root; Gemini CLI reads it on start.

For the `/ofa-*` commands, export the folder to a local `.gemini/commands/` registry (per-project Gemini configuration):

```
cp commands/*.md .gemini/commands/
```

Hooks and the destructive-command guard do not apply here; Gemini CLI has its own tool-use policy.
