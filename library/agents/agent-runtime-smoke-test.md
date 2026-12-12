---
name: agent-runtime-smoke-test
description: Runs a fast smoke test of an agent runtime (model, tools, MCP servers, permissions, limits); use after setup, upgrades or before real work.
category: agents
triggers: [smoke test agent, is the agent working, check agent setup, test agent runtime, after upgrade check, agent health check, verify tools work]
agents: [qa-jury, observability-watchdog, devops-master]
---
# Smoke Test an Agent Runtime

A two to five minute scripted check confirms the agent can reach its model, call each tool, respect its limits and permissions, and log the run, before anyone depends on it.

## When to use
- After installing or upgrading the agent host, SDK, model or tool servers.
- Before a scheduled or unattended run starts.
- After changing permissions, environment variables or network rules.
- When users report "the agent is broken" and you need a quick triage.

## Steps
1. Model access: send one tiny prompt with a known answer (for example "reply with the word ready") and check the response and the model ID in the reply metadata.
2. Credentials: confirm required environment variables are set without printing them, for example `test -n "$MODEL_API_KEY" && echo set`.
3. Tools: for each tool, run one harmless call with a known result: read a fixture file, list a temp directory, run `echo ok` in the shell tool, make a read-only API call.
4. MCP servers: list connected servers and their tools; call one read-only tool per server.
5. Permissions: attempt one action that must be blocked (writing outside the workspace, a forbidden command) and confirm it is refused with a clear message.
6. Limits: run a task with a tiny turn or token cap and confirm it stops with the expected stop reason.
7. Structured output: request a small JSON object and validate it against a schema.
8. Logging: confirm the run produced a log entry with run id, tool calls, tokens and stop reason, and that no secret values appear in it.
9. Script it all so it runs with one command and exits non-zero on any failure; print a pass or fail line per check with timing.

## Checks (done when)
- Every check prints pass or fail and the script exits non-zero on any failure.
- Each tool and server had one successful real call.
- A forbidden action was refused.
- A capped run stopped with the right reason.
- Logs exist and contain no secrets.

## Pitfalls
- Testing only that the model replies: tool and permission failures are more common after upgrades.
- Smoke tests with side effects: use fixtures and temp dirs, never real data.
- Printing secrets while checking them: test presence only.
- Long smoke tests nobody runs: keep it under five minutes.
