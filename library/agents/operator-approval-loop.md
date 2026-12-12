---
name: operator-approval-loop
description: Adds human approval gates for risky agent actions with clear previews, timeouts and audit logs; use when agents can deploy, delete, send or spend.
category: agents
triggers: [human in the loop, approval gate, require approval, confirm before action, agent permissions, operator approval, review before execute]
agents: [orchestrator, security-master]
---
# Gate Risky Agent Actions With Approval

The agent proposes risky actions with a precise preview, a human approves or rejects each, nothing runs without a recorded decision, and routine safe actions flow without friction.

## When to use
- Agents can modify production data, deploy, send messages, or spend money.
- Regulations or policy require a named person to authorize certain actions.
- You are expanding an agent's permissions and want a safe ramp.
- Past incidents involved an agent acting on a misunderstanding.

## Steps
1. Classify actions into tiers:
   - Auto: read-only, local, reversible (read files, run tests).
   - Approve: external or hard to reverse (deploy, delete, send email, payment, permission change).
   - Forbidden: never allowed for agents (production secrets, disabling audit).
2. Enforce tiers in the harness or host permission config, not in the prompt. The approve tier pauses the run and creates a request.
3. Make the request self-explanatory: action, target, exact parameters or diff, why the agent wants it, expected effect, how to undo, and blast radius (for example "affects 1,204 rows").
4. Offer approve, reject with reason, or edit parameters. A rejection reason goes back to the agent as input.
5. Approve exact actions, not intentions: the approved parameters are bound to the execution; any change requires a new approval.
6. Set timeouts: an unanswered request expires (for example after 4 hours) and the action does not run.
7. Log every request and decision: who, when, what, result. Keep logs immutable and reviewable.
8. Batch similar low-risk approvals where safe (for example 20 label changes in one list) to avoid approval fatigue.
9. Review monthly: approval rate, time to decision, and rejected actions. Move consistently approved, low-risk actions to auto with care, and keep rejected patterns in approve.

## Checks (done when)
- Every tool is assigned a tier in config.
- Approve-tier actions cannot execute without a recorded decision, verified by a test.
- Requests show exact parameters and undo steps.
- Expired requests do not execute.
- An audit log covers all requests and decisions.

## Pitfalls
- Approval of vague summaries: the human approves something other than what runs. Show exact parameters.
- Too many prompts: people approve without reading. Keep the approve tier small and batch safe items.
- Approval enforced only by prompt: a confused or injected model skips it. Enforce in code.
- No undo plan: approval is not safety if the action cannot be reversed.
