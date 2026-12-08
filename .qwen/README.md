# one-for-all for Qwen Code

Qwen Code reads `AGENTS.md` and `SKILL.md` style files.

```
cp AGENTS.md SKILL.md .
```

For the Qwen CLI, keep the skill folder anywhere and reference it in your prompt:

```
qwen "Read $(pwd)/SKILL.md and follow it for: <task>"
```

For smaller local Qwen variants (0.5B-7B), prefer LITE mode: only load `SKILL.md`, the reference the routing table points to, and the matching agent. Reference 25 names the fallback class.

Slash commands: see Qwen Code's docs; the `commands/` files are plain Markdown.

Hooks and the destructive-command guard do not apply.
