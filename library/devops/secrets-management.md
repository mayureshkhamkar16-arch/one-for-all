---
name: secrets-management
description: Stores, injects, rotates and audits secrets with a central vault and short-lived credentials; use when handling API keys, passwords or certificates anywhere.
category: devops
triggers: [secrets, api keys, vault, secret rotation, leaked secret, env vars secrets, kms, sops, external secrets, oidc credentials]
agents: [security-master, devops-master]
---
# Secrets Management

Secrets live in one audited store, reach workloads at runtime with least privilege, rotate on a schedule and can be revoked fast after a leak.

## When to use
- A new service needs database passwords, API keys or signing keys.
- Secrets are in git, chat, CI logs or plain `.env` files on servers.
- A key has leaked and must be rotated.

## Steps
1. Choose a store: a cloud secret manager (AWS Secrets Manager or SSM Parameter Store, Google Secret Manager, Azure Key Vault) or HashiCorp Vault or OpenBao for multi-cloud or dynamic credentials.
2. Prefer no secret at all: workload identity (IAM roles for service accounts, GKE or Azure workload identity) and CI OIDC federation replace static cloud keys.
3. Use short-lived or dynamic credentials where supported (Vault database engine, cloud IAM database auth) with TTLs in minutes to hours.
4. Inject at runtime, never bake into images. On Kubernetes use External Secrets Operator or the Secrets Store CSI driver to sync from the store; enable encryption at rest for Kubernetes Secrets.
5. If secrets must live in git (GitOps), encrypt them with SOPS (age or cloud KMS keys) or Sealed Secrets; never commit plaintext.
6. Scope access per service and environment: one identity per workload, read-only to only its own paths. Separate prod and non-prod stores or accounts.
7. Read secrets in code from env or a mounted file, with placeholders in examples:
```bash
export PAYMENT_API_KEY="<PAYMENT_API_KEY>"   # set by the platform, not by hand
```
8. Rotate on a schedule (for example 90 days for static keys) and support two active versions during rotation so rollout has no downtime.
9. Block leaks: pre-commit scanning (gitleaks or similar), secret scanning with push protection on the git host, and log redaction for known secret fields.
10. Leak response: revoke or rotate the secret first, then check access logs for misuse, then remove it from history if needed, then write up the cause.
11. Audit: enable store access logs and alert on unusual reads or reads from unknown identities.

## Checks (done when)
- `gitleaks detect` (or equivalent) over full git history returns no live secrets.
- No container image layer or CI log contains a secret value.
- Each workload can read only its own secrets (verified by a denied read of another path).
- A rotation runbook exists and a rotation was performed without downtime.
- Store access logs are retained and alerting is on.

## Pitfalls
- Deleting a leaked secret from git without rotating it; attackers scrape public commits within minutes.
- Kubernetes Secrets are only base64 encoded; anyone with `get secrets` in the namespace can read them.
- Printing env vars in debug logs or error pages exposes every secret at once.
- Sharing one key across services prevents targeted revocation.
- Secrets passed as CLI arguments appear in process lists and shell history; use env or files.
