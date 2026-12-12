---
name: safety-guard-destructive-actions
description: Puts guardrails around destructive commands and operations, with dry runs, backups, confirmations and protections, for humans and AI agents alike.
category: security
triggers: [destructive command, prevent data loss, dry run, confirm before delete, rm -rf safety, drop table safety, force push safety, deletion protection, agent guardrails]
agents: [security-master, migration-safety, devops-master]
---
# Guardrails for destructive actions

Deletes, drops, force pushes, infrastructure destroys and bulk updates that always show their effect first, have a tested way back, and need explicit confirmation of the exact target.

## When to use
- Running or automating deletes, migrations, bulk updates, cleanup scripts or `terraform destroy`.
- Letting an AI agent run shell, database or cloud commands.
- Writing internal tools with delete or reset buttons.
- After a near miss or an incident caused by a wrong target.

## Steps
1. Classify actions as read, reversible write or irreversible. Irreversible includes `rm -rf`, `DROP`, `TRUNCATE`, `DELETE` without a tight `WHERE`, `git push --force`, `git reset --hard`, bucket or volume deletion, and `terraform destroy`.
2. Preview before acting:
   - Infrastructure: `terraform plan -out=tfplan`, review, then `terraform apply tfplan`.
   - Kubernetes: `kubectl diff -f manifest.yaml` or `kubectl apply --dry-run=server -f manifest.yaml`.
   - SQL: run the `SELECT COUNT(*)` with the same `WHERE` first; then run the change inside a transaction and check affected rows before `COMMIT`.
   - Files: list what a glob matches before deleting it.
3. Confirm the target explicitly: print environment, account, cluster and database, and require typing the resource name for irreversible actions in tools you build.
4. Have a way back before you start: a fresh backup or snapshot, verified restorable; soft delete with a retention window for user data; versioning on object storage.
5. Turn on platform protections: deletion protection on databases and load balancers, `prevent_destroy = true` in Terraform lifecycle blocks for stateful resources, protected branches, object lock where required.
6. Prefer safer variants: `git push --force-with-lease` over `--force`, moving files to a trash location over `rm`, batched deletes with limits over one huge statement.
7. For agents: block irreversible commands by default in the tool layer, require human approval showing the exact command and target, and run with credentials that cannot touch production unless the task requires it.
8. Log every destructive action with who, what, target, and preview output.

## Checks (done when)
- Every irreversible action in scripts and tools has a preview step and an explicit target confirmation.
- Stateful production resources have deletion protection or `prevent_destroy` enabled.
- A recent backup restore test succeeded for each critical data store.
- Agents cannot run irreversible commands without logged human approval.
- Destructive actions are logged with target and actor.

## Pitfalls
- Assuming the current context is staging; check `kubectl config current-context` and the cloud account every time.
- Unset variables expanding to empty paths (`rm -rf "$DIR/"*`); use `set -u` and check variables are non-empty.
- Backups that were never restored, discovered broken during the incident.
- Confirmation prompts people click through by habit; make them name the target.
- `DELETE` statements in autocommit mode with no transaction to roll back.
