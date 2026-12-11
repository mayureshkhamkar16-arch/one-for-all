---
description: Scan the AI setup itself as an attack surface - CLAUDE.md, AGENTS.md, skills, agents, hooks, MCP servers, permissions and plain-text secrets across Claude Code, Codex, Gemini CLI, Cursor and Copilot.
---

Scan the agent setup named in `$ARGUMENTS` (a folder; default: the home setup plus the current folder).

1. `python3 scripts/agent_scan.py` (or `--path <folder>` for one repository, `--json` for CI).
2. For each S1 and S2 finding, show the file, the line and the fix. Never print a secret; the scanner already cuts them.
3. Offer the exact fix per finding (pin the MCP package version, replace an open `Bash(*)` allow with exact commands, move a literal token to an env var and rotate it, delete the injected line). Apply a fix only on a yes, after a backup.
4. Rerun the scan and report the totals before and after.
