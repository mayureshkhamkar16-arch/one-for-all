---
name: helm-charts
description: Authors, lints and releases Helm charts with safe defaults, schema-validated values and atomic upgrades; use when packaging apps for Kubernetes.
category: devops
triggers: [helm, helm chart, values.yaml, helm upgrade, helm template, chart versioning, values schema, helm rollback]
agents: [devops-master, ci-pipeline]
---
# Helm Charts That Upgrade Safely

A chart with documented, validated values that renders deterministically, passes lint in CI and upgrades or rolls back atomically.

## When to use
- Packaging a service for several environments or clusters.
- Values sprawl has made upgrades risky or unreadable.
- Releases fail half-applied and need manual cleanup.

## Steps
1. Scaffold with `helm create <chart>` and delete templates you do not need. Keep `Chart.yaml` `version` (chart) separate from `appVersion` (image).
2. Put every tunable in `values.yaml` with a comment and safe defaults (resources, probes, securityContext, replicaCount >= 2).
3. Add `values.schema.json` (JSON Schema) so `helm install`, `upgrade`, `lint` and `template` reject typos and wrong types.
4. Use helpers in `_helpers.tpl` for names and labels; apply standard labels `app.kubernetes.io/name`, `instance`, `version`, `managed-by`.
5. Mark required inputs: `{{ required "image.tag is required" .Values.image.tag }}`.
6. Roll pods when config changes with a checksum annotation:
```yaml
annotations:
  checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
```
7. Render and validate in CI:
```bash
helm lint ./chart --strict
helm template rel ./chart -f values-prod.yaml | kubeconform -strict -summary
```
8. Add `helm-unittest` tests or snapshot rendered output for critical templates.
9. Deploy with `helm upgrade --install <rel> ./chart -n <ns> --create-namespace -f values-<env>.yaml --atomic --timeout 10m`. `--atomic` (Helm 3) rolls back on failure and implies waiting; Helm 4 renames it `--rollback-on-failure` (`--atomic` still works but is deprecated).
10. Preview changes before applying with the `helm-diff` plugin: `helm diff upgrade <rel> ./chart -f values-<env>.yaml`.
11. Publish charts to an OCI registry: `helm package ./chart` then `helm push <chart>-<ver>.tgz oci://<registry>/charts`.
12. Roll back with `helm history <rel>` and `helm rollback <rel> <revision>`.

## Checks (done when)
- `helm lint --strict` and kubeconform pass for every environment values file.
- A wrong-typed value (string for `replicaCount`) fails schema validation.
- A deliberately broken upgrade auto-rolls back and `helm status` shows `deployed` on the previous revision.
- Changing a ConfigMap value restarts the pods via the checksum annotation.
- Chart version bumps on every chart change (enforced in CI).

## Pitfalls
- Secrets in `values.yaml` end up in git and in the release Secret; reference an external secret store instead.
- Changing immutable fields (Deployment selector labels) makes upgrades fail; never change `selector` after the first release.
- Deep `if` nesting in templates becomes unreadable; prefer sensible defaults over flags for every field.
- `helm upgrade` without `--atomic` (`--rollback-on-failure` in Helm 4) or `--wait` reports success before pods are ready.
- CRDs in `crds/` are installed once and never upgraded by Helm; manage CRD upgrades separately.
