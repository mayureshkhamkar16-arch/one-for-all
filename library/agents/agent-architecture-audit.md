---
name: agent-architecture-audit
description: Audits an existing agent system for tool sprawl, unclear control flow, weak limits and missing observability; use before scaling or shipping an agent.
category: agents
triggers: [agent audit, review agent design, agent architecture, agent review, audit my agent, multi-agent design review]
agents: [ai-engineering-master, plan-critic, red-team-self]
---
# Audit an Agent Architecture

A written findings list, ranked by risk, that says where the agent can loop, leak, overspend or act without permission, and what to change first.

## When to use
- Before moving an agent from prototype to real users or production data.
- When cost, latency or failure rate rose and nobody knows why.
- After many tools or sub-agents were added and behaviour became hard to predict.
- Before a security or compliance review of an AI feature.

## Steps
1. Draw the control flow: entry point, model calls, tool calls, sub-agent spawns, human approval points, and exits. One box per component, arrows for data. If you cannot draw it, that is finding number one.
2. Inventory tools in a table: name, side effects (read, write, external, money), auth scope, timeout, output cap, and who can call it. Flag any write or external tool without an approval gate or allowlist.
3. Check limits: max turns, max tokens per run, max spend per run and per day, per-tool timeouts, max sub-agent depth and fan-out. Missing limits are high-risk findings.
4. Check context handling: what goes into the prompt each turn, how large it gets at the 95th percentile, whether untrusted content (web pages, emails, files) is separated from instructions.
5. Check prompt-injection exposure: can text from a tool result cause a write, a send, or a payment? Trace each path from untrusted input to side effect.
6. Check state and recovery: what happens on crash mid-run, whether actions are idempotent, whether a resume repeats a side effect.
7. Check observability: per-run trace with tool calls, token counts, stop reason, and cost. Sample 10 recent failed runs and see if the logs explain each one.
8. Check evaluation: is there a fixed task set with pass criteria that runs on every prompt or model change?
9. Write findings as: risk (high, medium, low), evidence, impact, fix, effort. Order by risk then effort.

## Checks (done when)
- A control-flow diagram exists and matches the code.
- Every tool has documented side effects, scope and limits.
- Every path from untrusted input to a side effect is listed with its guard or marked unguarded.
- At least 10 real failed runs were traced and their causes recorded.
- Findings are ranked and each has a concrete fix and owner.

## Pitfalls
- Auditing prompts only: most failures come from tools, limits and state, not wording.
- Trusting the design doc: read the code and the logs, they often disagree.
- Treating sub-agents as free: each spawn multiplies cost and failure surface; count them.
- Ignoring the unhappy path: test what happens on tool timeout, empty result and rate-limit errors.
- Producing a long list with no order: rank so the team fixes the dangerous items first.
