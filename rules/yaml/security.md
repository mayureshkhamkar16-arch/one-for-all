# YAML: security
Load with rules/yaml.md when the task touches security.

## Do
- Keep secrets out of YAML; reference `${{ secrets.NAME }}` in Actions and external secret stores in Kubernetes.
- Set top-level `permissions: contents: read` in every workflow and widen per job only.
- Pin third-party actions to a full commit SHA with a version comment.
- Pass untrusted event fields through `env:` and quote them in shell; never inline `${{ github.event.issue.title }}` into `run:`.
- Use `actions/checkout` with `persist-credentials: false` unless the job pushes.
- Authenticate to clouds with OIDC (`permissions: id-token: write`) instead of long-lived keys.
- Kubernetes pods: `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities: { drop: ["ALL"] }`, `seccompProfile: { type: RuntimeDefault }`.
- Set `automountServiceAccountToken: false` unless the pod calls the API server.
- Add a default-deny `NetworkPolicy` per namespace and open only needed flows.
- Reference images by digest (`image: repo/app@sha256:...`).
- Load YAML in code with safe loaders (`yaml.safe_load`, SnakeYAML `SafeConstructor`).

## Avoid
- `pull_request_target` workflows that check out and run the PR head.
- `privileged: true` or mounting `/var/run/docker.sock` in Compose or pods.
- Self-hosted runners on public repositories.
- `latest` tags for images and actions.
- `set -x` in steps that touch secrets.

## Check
- `zizmor .github/workflows`
- `actionlint`
- `trivy config .` or `checkov -d .` for Kubernetes, Compose and IaC misconfigurations.
