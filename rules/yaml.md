# Rules: YAML / config (CI, k8s, compose)

Load when the task touches YAML / config. Apply on top of the field skill, never instead of it.

- Treat YAML as code: lint it. Beware the Norway problem (`no`/`yes`/`on` -> bool); quote ambiguous scalars.
- No secrets in YAML; reference a secret store/env. Pin versions/digests (actions by SHA, images by digest).
- GitHub Actions: least-privilege `permissions:`, pin third-party actions by commit SHA, never run untrusted PR code with secrets.
- k8s: set resource requests/limits, liveness/readiness probes, `runAsNonRoot`, read-only root FS.
- Keep one source of truth; avoid copy-pasted anchors drifting. Validate against the schema in CI.
