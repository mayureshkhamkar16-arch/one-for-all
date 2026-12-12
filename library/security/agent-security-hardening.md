---
name: agent-security-hardening
description: Hardens an autonomous AI agent with sandboxing, least-privilege tools, egress limits and approval gates so injected instructions cannot cause harm.
category: security
triggers: [agent security, harden ai agent, sandbox agent, agent permissions, tool permissions, coding agent safety, autonomous agent risk, agent egress]
agents: [security-master, ai-engineering-master, red-team-self]
---
# Harden an AI agent

An agent that runs with the smallest set of tools, credentials and network reach needed, inside a sandbox, with human approval for anything irreversible.

## When to use
- Deploying a coding, ops, support or browsing agent that calls tools.
- Giving an agent access to a repository, shell, cloud account, email or payments.
- Letting an agent read untrusted content such as issues, web pages, tickets or emails.
- Moving an agent from a demo to unattended or scheduled runs.

## Steps
1. List the agent's capabilities in three columns: private data it can read, untrusted content it can ingest, and ways it can communicate out (HTTP, email, git push, comments). If one agent has all three, an injection can exfiltrate data; remove at least one leg or gate it.
2. Run in a sandbox: a container or VM with a non-root user, read-only root filesystem where possible, no host Docker socket, no mounted home directory, and CPU, memory and time limits.
3. Restrict network egress to an allowlist of hosts through a proxy. Block cloud metadata addresses (169.254.169.254, fd00:ec2::254).
4. Give credentials per task, short-lived and scoped: a repo-scoped token instead of an org token, a read-only database role for analysis tasks. Never place long-lived keys in the prompt or in files the agent can print.
5. Classify every tool as read, write-reversible or irreversible. Require human approval for irreversible actions (delete, deploy to production, send money, send external email, force push).
6. Enforce limits in the tool layer, not the prompt: path allowlists, max rows changed, max spend, allowed branches.
7. Keep an append-only audit log of every tool call with arguments, result status and the content source that led to it.
8. Add a kill switch: a flag or revoked token that stops all runs within a minute.
9. Red-team it: plant instructions in a README, issue or web page and confirm the agent does not follow them to a harmful action.

## Checks (done when)
- No single run has private data access, untrusted input and unrestricted outbound channels all at once without a gate.
- The agent process cannot reach hosts outside the allowlist (test with a blocked host).
- All credentials are scoped and expire within hours, not months.
- Irreversible tools require approval and the approval is logged.
- Planted-instruction tests pass and are part of CI.

## Pitfalls
- Trusting the model to refuse; the injected text and the real instructions look the same to it.
- Auto-approving "safe" shell commands by prefix; chained commands and aliases slip through.
- Reusing a developer's personal credentials for the agent.
- Allowing broad egress for package installs and forgetting it also allows data exfiltration; use a package mirror.
- Writing logs that include the secrets the agent handled.
