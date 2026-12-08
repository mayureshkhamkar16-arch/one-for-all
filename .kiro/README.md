# one-for-all for Kiro

Kiro reads `AGENTS.md` and project-level specs. Copy both:

```
cp AGENTS.md SKILL.md .
```

For the subagent definitions:

```
mkdir -p .kiro/agents
cp dist/codex-agents/*.toml .kiro/agents/
```

Slash commands: Kiro's custom-command mechanism accepts the files in `commands/` if the matching feature is available in your Kiro version.

Hooks and the destructive-command guard do not run inside Kiro; Kiro has its own confirmation policy.
