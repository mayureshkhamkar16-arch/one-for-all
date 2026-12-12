---
name: supply-chain-security
description: Locks down the software supply chain with pinned dependencies, verified builds, SBOMs and protected CI so tampered packages or pipelines cannot ship.
category: security
triggers: [supply chain security, dependency pinning, sbom, slsa, signed builds, typosquatting, malicious package, lockfile, pin github actions]
agents: [security-master, ci-pipeline, devops-master]
---
# Software supply chain security

Dependencies, build pipeline and release artifacts that are pinned, reproducible, inventoried and verifiable, with fast detection when an upstream package is compromised.

## When to use
- Starting a project or hardening an existing build and release pipeline.
- After a public incident involving a malicious package or compromised CI action.
- When customers ask for an SBOM or build provenance.
- Before granting CI access to production credentials.

## Steps
1. Commit lockfiles and install from them only: `npm ci`, `pnpm install --frozen-lockfile`, `pip install --require-hashes -r requirements.txt`, `go mod verify`.
2. Block install scripts where you can (`npm ci --ignore-scripts`), and allow them only for packages that need them.
3. Vet new dependencies: check name spelling, maintainers, age, download history, repository link and install scripts. Prefer the standard library over a tiny package.
4. Delay adoption of brand-new releases for a few days where your package manager or update bot supports a minimum release age; most malicious versions are found and pulled quickly.
5. Pin CI actions and images by full commit SHA or digest:
   ```yaml
   - uses: actions/checkout@<full-40-char-sha>  # v4.x.y
   ```
6. Restrict CI tokens: default `permissions: contents: read`, grant more per job; use OIDC federation to cloud instead of stored long-lived keys; never run untrusted pull request code with secrets.
7. Generate an SBOM per release (for example `syft <image> -o cyclonedx-json > sbom.json`) and store it with the artifact.
8. Sign artifacts and attach provenance, then verify before deploy (for example with Sigstore `cosign sign` and `cosign verify` using your identity and issuer constraints).
9. Protect the release path: branch protection, required reviews, signed tags, separate release environment with approval.
10. Monitor: dependency alerts on, weekly vulnerability scan of the SBOM, and an alert when a dependency is yanked or flagged as malicious.
11. Rehearse response: given a bad package name and version range, find every repo and image that contains it within an hour using your SBOMs.

## Checks (done when)
- Every build installs from a lockfile and fails if it is out of date.
- All CI actions and base images are pinned by SHA or digest.
- CI jobs run with least-privilege tokens and no long-lived cloud keys.
- Each release has a stored SBOM and a verifiable signature.
- You can list all affected services for a given package version in under an hour.

## Pitfalls
- Pinning actions by tag: tags can be moved to malicious commits.
- Running `npm install` in CI, which can update the lockfile silently.
- Letting workflows triggered by forks access secrets.
- Generating SBOMs nobody queries; wire them into the vulnerability scan.
- Auto-merging all dependency updates without tests or a delay.
