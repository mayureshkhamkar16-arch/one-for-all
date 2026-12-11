# Self-hosted and local models

OFA is plain files plus stdlib Python scripts, so it does not care which model runs it. The skill, commands, agents, hooks, scanner, lessons and team channel work offline. Only steps that research the live web need a network.

## Claude Code through your own gateway

Claude Code reads `ANTHROPIC_BASE_URL` (and `ANTHROPIC_AUTH_TOKEN` for the gateway's key), so it can talk to an LLM gateway such as LiteLLM that routes to a self-hosted or other provider model:

```bash
export ANTHROPIC_BASE_URL=http://localhost:4000      # your gateway
export ANTHROPIC_AUTH_TOKEN=<gateway key from your secret store>
claude
```

Keep the key in your shell profile or secret manager, never in a repository. Check your gateway's docs for the model names it exposes.

## Codex CLI with a local model

Codex CLI has an open-source model mode (`codex --oss`) that runs against a local model server such as Ollama. OFA installs for Codex as usual (`~/.agents/skills` and `~/.codex/agents`).

## Other tools

OpenCode, Cline, Continue and similar tools accept local or self-hosted providers in their own settings. Install OFA with the one-line installer; the skill folder is the same everywhere.

## Quality on smaller models

- Smaller models follow long instructions less reliably. Keep `SKILL.md` as the entry and let `scripts/route.py` pick the 2 to 6 files a task needs; never load all references.
- Run stages one after another in one session when the tool has no subagents; the reports and gates are identical.
- The gates do not trust the model: tests, `check_suite.py`, the scanner and `merge_reports.py` decide pass or fail, so a weaker model fails loudly instead of shipping quietly.
