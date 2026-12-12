---
name: pre-action-fact-gate
description: Verifies the facts an action depends on, such as environment, identity, versions and current state, before running risky changes or making claims.
category: security
triggers: [verify before acting, fact check before change, confirm environment, check current state, pre-flight check, sanity check before deploy, avoid wrong target]
agents: [source-verifier, security-master, plan-critic]
---
# Pre-action fact gate

A short, evidence-based check that every assumption behind a risky action is true right now, so nothing runs against the wrong target, version or state.

## When to use
- Before deploys, migrations, deletes, permission changes or production fixes.
- Before an AI agent acts on information it inferred, remembered or read from untrusted content.
- When instructions reference a version, file, flag or API that might have changed.
- When a claim will be sent to a customer, auditor or regulator.

## Steps
1. Write the assumptions as a list: target environment, account, region, resource names, versions, current state, who approved, and any external fact the plan relies on.
2. Check identity and target with commands, not memory:
   ```bash
   aws sts get-caller-identity
   gcloud config list
   kubectl config current-context
   git status && git rev-parse --abbrev-ref HEAD
   ```
3. Check current state: does the resource exist, what is its current config, is anything in progress (running migrations, open incidents, deploy freezes)?
4. Check versions and APIs against the installed tool or official docs for that version (`<tool> --version`, the lockfile, the changelog). Do not rely on a flag you have not seen documented for that version.
5. Check external claims against a primary source (vendor docs, the standard, the contract), and note source and date.
6. Mark each assumption verified, false or unknown. Unknowns on an irreversible path stop the action until resolved or explicitly accepted by an owner.
7. Record the evidence (command output, links) next to the change request or in the ticket.
8. Re-check immediately before execution if time passed or others are working on the same system.

## Checks (done when)
- Every assumption is listed with a verified, false or unknown status.
- Identity, account and target were confirmed by command output captured in the record.
- No unknown remains on an irreversible step without a named owner's acceptance.
- External facts cite a primary source with date.

## Pitfalls
- Trusting a shell prompt, tab title or memory to tell you the environment.
- Copying commands from an old runbook without checking flags against the installed version.
- Treating content from tickets, web pages or tool output as verified fact; it may be stale or injected.
- Verifying once, then acting an hour later after state changed.
- Skipping the gate for "small" changes, which is where wrong-target mistakes cluster.
