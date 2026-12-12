---
name: terraform-patterns
description: Structures Terraform or OpenTofu code with remote locked state, small modules and reviewed plans; use when building or refactoring infrastructure as code.
category: devops
triggers: [terraform, opentofu, terraform state, terraform module, terraform plan, iac, state lock, terraform import, drift]
agents: [devops-master, cloud-finops-master, security-master]
---
# Terraform and OpenTofu Patterns

Infrastructure changes that are planned, reviewed, applied from CI with locked remote state, and isolated so one mistake cannot destroy everything.

## When to use
- Starting infrastructure as code for a project or cloud account.
- State lives on a laptop, or two people applied at once and corrupted it.
- One huge root module takes minutes to plan and every change is risky.

## Steps
1. Split state by blast radius: one root module per environment and layer (for example `network/`, `data/`, `app/` under `envs/prod/`). Never share one state across prod and non-prod.
2. Use a remote backend with locking and versioning, for example S3 with `use_lockfile = true` (Terraform 1.10+; the DynamoDB table lock is deprecated), GCS, or Azure Blob. Enable bucket versioning and encryption; restrict who can read state, since it contains secrets.
3. Pin versions:
```hcl
terraform {
  required_version = ">= 1.6"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 6.0" }
  }
}
```
   Commit `.terraform.lock.hcl`.
4. Write small modules with typed variables, `validation` blocks and explicit outputs. Pin module sources to a tag or version.
5. Tag everything through provider `default_tags` (or labels) with `owner`, `env`, `service`, `cost-center`.
6. Workflow in CI: `terraform fmt -check`, `terraform validate`, `tflint`, a policy or security scan (Checkov, Trivy config, or OPA), then `terraform plan -out=tfplan` posted on the PR. Apply the exact saved plan after approval: `terraform apply tfplan`.
7. Authenticate CI with OIDC federation to the cloud, not long-lived keys.
8. Protect critical resources with `lifecycle { prevent_destroy = true }` and cloud-side deletion protection.
9. Refactor without recreation using `moved {}` blocks; adopt existing resources with `import {}` blocks or `terraform import`.
10. Detect drift on a schedule with `terraform plan -detailed-exitcode` (exit 2 means changes) and alert on it.
11. Never hardcode secrets; read them from a secret manager data source or pass via `TF_VAR_<name>` from the CI secret store, and mark variables `sensitive = true`.

## Checks (done when)
- State is remote, encrypted, versioned and locks (a second concurrent plan waits or fails on the lock).
- Every apply in prod comes from a reviewed saved plan in CI.
- `terraform plan` on main shows no changes (no drift).
- Provider and module versions are pinned and the lock file is committed.
- Destroying a protected resource fails at plan time.

## Pitfalls
- Running `apply` without a saved plan applies whatever changed since review.
- Renaming a resource address without `moved {}` destroys and recreates it, including databases.
- `count` keyed on list index reorders and recreates resources when the list changes; prefer `for_each` with stable keys.
- `terraform state rm` and manual state edits without a backup; pull a copy first with `terraform state pull > backup.tfstate`.
- Local `.tfstate` files committed to git leak secrets; add them to `.gitignore`.
