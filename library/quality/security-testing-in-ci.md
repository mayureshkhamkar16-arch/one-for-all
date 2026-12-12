---
name: security-testing-in-ci
description: Adds layered security checks to CI, covering secret scanning, SAST, dependency and container scans and DAST, with severity gates and triage.
category: quality
triggers: [security testing, sast, dast, secret scanning, dependency scan, container scan, security ci, vulnerability scan, devsecops]
agents: [security-master, ci-pipeline, red-team-self]
---
# Security testing in CI

Every pull request is checked for leaked secrets, insecure code patterns and vulnerable dependencies, images are scanned before deploy, and a running build gets a baseline dynamic scan, with clear rules for what blocks merge.

## When to use
- Setting up or hardening a CI pipeline for an application that handles user data or money.
- After a leaked key, vulnerable dependency or injection bug reached production.
- A customer, auditor or security questionnaire asks how code is tested for security.
- Adding containers or infrastructure as code to a project.

## Steps
1. Scope and permission: scan only code, images and environments you own or are authorized to test. Run dynamic scans against your own test or staging deployments.
2. Secret scanning on every push and PR, plus a one-time full history scan, using a tool such as gitleaks or trufflehog. Also enable the hosting platform's push protection if available. Any confirmed leaked secret must be rotated, not just deleted from the code.
3. Static analysis (SAST): Semgrep (`semgrep scan --config auto` to start, then a curated rule set), CodeQL, or language linters with security rules (Bandit for Python, gosec for Go, eslint security plugins).
4. Dependency scanning (SCA): `npm audit --audit-level=high`, `pip-audit`, `govulncheck ./...`, `cargo audit`, or OSV-Scanner across lockfiles. Prefer tools that report whether the vulnerable function is reachable.
5. Container and IaC scanning: `trivy image <image>` and `trivy fs .` for OS packages, misconfigurations and secrets in images; Checkov or similar for Terraform and Kubernetes manifests.
6. DAST on a deployed test environment: OWASP ZAP baseline scan (passive) on each deploy to staging; full active scans on a schedule against a dedicated environment.
7. Set gates by severity: block merge on confirmed secrets and on high or critical findings with a fix available; report medium and low without blocking.
8. Triage process: each finding is fixed, marked false positive with reason, or accepted with an owner and expiry date in a tracked baseline file. Review the baseline monthly.
9. Keep scans fast on PRs (diff-aware or incremental where supported) and run full scans nightly.
10. Pin CI actions and tool versions, give CI jobs least-privilege tokens, and never print secrets in logs. Read credentials from the CI secret store as `<API_KEY>` style placeholders in config.

## Checks (done when)
- Secret, SAST and dependency scans run on every PR and block on agreed severities.
- Images are scanned before they are pushed or deployed.
- A dynamic baseline scan runs against staging on deploy.
- Every open finding is fixed, justified as false positive, or accepted with owner and expiry.
- Any leaked secret found was rotated and the rotation recorded.

## Pitfalls
- Turning on every rule and blocking on everything. Teams learn to ignore or bypass the gate. Start strict on high severity only.
- Removing a committed secret from the latest commit and assuming it is safe. It remains in history and forks; rotate it.
- Running active DAST against production or third-party systems without authorization.
- Suppressing findings without a reason or expiry, so the baseline only grows.
- Treating scanners as a full security review. They miss business logic and authorization flaws; pair with threat modeling and review.
