---
name: hook-authoring
description: Writes agent lifecycle hooks that run scripts before or after tool calls to block risky actions, format code or log activity; use to enforce rules mechanically.
category: agents
triggers: [agent hooks, pre tool use hook, post tool use hook, block command, auto format after edit, hook script, enforce rule with hook]
agents: [ai-engineering-master, security-master, devops-master]
---
# Author Agent Lifecycle Hooks

Small, fast scripts that the agent host runs at fixed events, so rules like "format after edit" or "never run this command" are enforced by code rather than by prompt.

## When to use
- A rule keeps being broken despite being in the instructions.
- You want automatic formatting, linting or tests after file edits.
- Certain commands or paths must be blocked for agents.
- You need an audit log of tool calls or a notification when a run stops.

## Steps
1. Check which events your host supports. Common ones are before a tool runs, after a tool runs, when the user submits a prompt, at session start, and when the agent stops. Use the host's documented event names.
2. Pick the narrowest event and matcher. Example in a host that reads hooks from a settings file:
   ```json
   {
     "hooks": {
       "PostToolUse": [
         { "matcher": "Edit|Write",
           "hooks": [{ "type": "command", "command": "./scripts/hooks/format.sh" }] }
       ]
     }
   }
   ```
3. Read the event payload from stdin as JSON and act on fields such as the tool name and its input:
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   file=$(jq -r '.tool_input.file_path // empty')
   [ -n "$file" ] && [[ "$file" == *.ts ]] && npx prettier --write "$file" >/dev/null
   exit 0
   ```
4. Use exit codes the way your host defines them: success to continue, a documented blocking code (for example exit 2 in some hosts) with a reason on stderr to stop the action and tell the agent why.
5. Keep hooks fast (under about 1 to 2 seconds for per-edit hooks). Long work such as full test suites belongs on the stop event or in CI.
6. Make block messages actionable: "Blocked: writes to migrations/applied are forbidden; create a new migration instead."
7. Fail safe: decide per hook whether an internal error should block (security guards) or pass (formatters), and code it explicitly.
8. Test each hook by piping a sample payload: `echo '{"tool_input":{"file_path":"a.ts"}}' | ./scripts/hooks/format.sh; echo $?`.
9. Commit hooks and config to the repo, review them like code, and never embed secrets in hook scripts.

## Checks (done when)
- Each hook targets the narrowest event and matcher that covers the rule.
- Sample payload tests exist for allow and block cases.
- Per-edit hooks finish within the agreed time budget.
- Block messages tell the agent what to do instead.

## Pitfalls
- Hooks that run on every tool call with heavy commands: sessions crawl. Narrow the matcher.
- Silent failures from missing tools like `jq`: check dependencies at the top and report clearly.
- Trusting payload paths blindly: guard scripts must normalize paths before comparing.
- Relying on hooks alone for security: they guard the agent host, not the system; keep real permissions tight.
