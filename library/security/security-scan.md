---
name: security-scan
description: Runs automated SAST, secret, dependency, container and IaC scanners on a repository, then triages results into a fix list and CI gate.
category: security
triggers: [security scan, scan dependencies, scan for secrets, vulnerability scan, trivy, semgrep, audit packages, security testing, sast, dast, secret scanning, dependency scan, container scan, security ci, devsecops]
agents: [security-master, ci-pipeline, devops-master, red-team-self]
---
# Automated security scan of a repository

A triaged list of real scanner findings, a CI job that fails on new high-severity issues, and a baseline for accepted risks.

## When to use
- Setting up security checks on a new or inherited repository.
- Before a release or a customer security questionnaire.
- After adding many dependencies or a new Dockerfile or infrastructure code.
- When a vulnerability is announced and you need to know if you are affected.

## Steps
1. Secrets in the working tree and history (gitleaks):
   ```bash
   gitleaks git --redact --report-path gitleaks.json .
   ```
   Any hit is an incident first: revoke the credential, then clean up.
2. Static analysis (Semgrep community rules):
   ```bash
   semgrep scan --config auto --sarif --output semgrep.sarif
   ```
3. Dependencies, per ecosystem, using the lockfile:
   ```bash
   npm audit --audit-level=high
   pip-audit -r requirements.txt
   osv-scanner scan source -r .
   ```
4. Filesystem, container and IaC misconfiguration (Trivy):
   ```bash
   trivy fs --scanners vuln,secret,misconfig --severity HIGH,CRITICAL .
   trivy image --severity HIGH,CRITICAL --exit-code 1 <registry>/<image>:<tag>
   trivy config ./infra
   ```
5. CI workflow files: scan GitHub Actions for injection and over-broad tokens with a workflow linter such as zizmor (`zizmor .github/workflows`).
6. Triage each finding into one of: fix now, fix by date (ticket with owner), false positive (with reason), accepted risk (with approver and expiry). Check reachability: a vulnerable function never called is lower priority than one on a request path.
7. Fix in bulk where possible: upgrade the direct dependency that pulls the vulnerable transitive one, rebuild images from a patched base.
8. Add a CI job that runs the same commands on every pull request, uploads SARIF where supported, and fails only on new High or Critical findings so the gate stays green and trusted.
9. Schedule a weekly full scan on the default branch, since new CVEs appear for unchanged code.
10. Scope and permission: scan only code, images and environments you own or are authorized to test; run dynamic scans only against your own test or staging deployments.
11. DAST on staging: an OWASP ZAP baseline (passive) scan on each deploy to staging; full active scans on a schedule against a dedicated test environment, never production.
12. Keep pull-request scans fast (diff-aware or incremental where supported) and run the full set nightly. Pin CI actions and tool versions, give scan jobs least-privilege tokens, and never print secrets in logs.
13. Also enable the hosting platform's secret push protection where available.

## Checks (done when)
- Every scanner ran against the current default branch and its output is stored.
- No unrevoked secret remains; any found secret has a revocation record.
- Every High or Critical finding is fixed, ticketed with an owner, or documented as a false positive.
- CI fails a pull request that introduces a new High or Critical finding.
- A scheduled scan runs at least weekly.
- A dynamic baseline scan runs against staging on deploy.

## Pitfalls
- Failing CI on every existing finding on day one: the team disables the gate. Baseline first, then block new issues.
- Scanning `package.json` instead of the lockfile: results miss the versions actually installed.
- Treating "no findings" as secure: scanners miss logic bugs such as missing ownership checks.
- Deleting a leaked secret from code without revoking it; it stays valid in history and clones.
- Pinning scanner rule sets forever: update tools and rules regularly or new issue classes go undetected.
- Running active DAST against production or third-party systems without written authorization.
