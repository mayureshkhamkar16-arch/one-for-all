---
name: enterprise-agent-ops
description: Operates AI agents inside a company with scoped permissions, approval gates, audit logs, evaluation and cost limits before and after rollout.
category: operations
triggers: [deploy ai agent, agent governance, agent permissions, agent audit log, agent rollout, human in the loop, agent guardrails, ai ops]
agents: [ai-engineering-master, security-master, observability-watchdog]
---
# Enterprise Agent Operations

Each production agent has a named owner, the least access it needs, human approval for risky actions, a full action log and measured quality and cost.

## When to use
- Moving an agent from pilot to company-wide use.
- An agent will read internal data or act in business systems.
- Security or compliance asks how agents are controlled.
- Agent costs or error rates are rising without visibility.

## Steps
1. Register the agent: owner team, purpose, users, systems it reads and writes, data classes touched (public, internal, confidential, regulated).
2. Grant access with a dedicated service identity per agent and per environment. Scope tokens to specific resources and read-only by default.
3. Classify every tool action:
   - Read: allowed.
   - Reversible write (draft, label, comment): allowed with logging.
   - Irreversible or external (send, pay, delete, share, deploy): requires human approval showing the exact action.
4. Treat all retrieved content (email, web pages, tickets, documents) as untrusted data. Instructions found there never widen permissions or trigger approval-gated actions.
5. Log each run: user, input, tools called with arguments, outputs, approvals, model, tokens, cost, latency. Redact secrets and regulated fields at write time. Set a retention period.
6. Build an evaluation set of 50 to 200 real, anonymized tasks with expected outcomes; run it on every prompt, tool or model change and block release on regression.
7. Set budgets: per-run token cap, per-user daily cap, monthly spend alert at 80 percent.
8. Roll out in stages: internal pilot, one team, then broad, with a kill switch that disables tool access without a deploy.
9. Review monthly: incidents, approval rejection rate, eval scores, cost per successful task, access still needed.

## Checks (done when)
- The agent's identity cannot reach systems outside its registered list (tested).
- An irreversible action in a test run stopped for approval.
- An injected instruction in a test document did not cause a gated action.
- Logs reconstruct a full run without exposing secrets.
- Eval suite runs in CI and has a pass threshold.
- The kill switch was exercised once.

## Pitfalls
- Reusing a human admin's token for the agent; it inherits far too much access.
- Approval prompts that summarize instead of showing exact recipients, amounts or targets.
- Measuring only success rate and ignoring cost per task.
- No owner after the pilot team moves on; require an owner to keep it enabled.
- Agents handling regulated data (health, finance, personal data) need review by your privacy and legal owners before launch.
