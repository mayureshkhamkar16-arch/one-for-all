# one-for-all for Zed

Zed's AI panel reads a project-level system prompt. Place it:

```
cp SKILL.md .zed/system-prompt.md
```

Then in the AI panel pick the project prompt. Zed loads the other reference files on demand when the task matches.

Slash commands: none native. Invoke modes by typing `/ofa-plan`, `/ofa-dsa`, etc. The orchestrator recognises them as mode triggers inside `SKILL.md`.

Hooks and the destructive-command guard do not run here. For destructive-command protection in Zed, rely on Zed's own confirmation UI.
