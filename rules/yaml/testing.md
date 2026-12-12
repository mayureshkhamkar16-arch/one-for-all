# YAML: testing
Load with rules/yaml.md when the task touches testing.

## Do
- Lint every YAML file with `yamllint` in strict mode in CI and pre-commit.
- Validate workflows with `actionlint` and `check-jsonschema --builtin-schema vendor.github-workflows`.
- Validate Kubernetes manifests with `kubeconform -strict` against the target cluster version.
- Lint charts with `helm lint --strict` and validate rendered output from `helm template`.
- Render overlays with `kustomize build` and validate the result, not just the sources.
- Validate Compose files with `docker compose config --quiet`.
- Dry-run against the API server: `kubectl apply --dry-run=server -f manifests/`.
- Enforce policy with `conftest test` and Rego rules (no `latest` tags, limits required).
- Keep golden files of rendered output and diff them in CI.
- Assert specific values with `yq`, for example `yq '.spec.replicas' deploy.yaml`.
- Run workflows locally with `act` before pushing large changes.

## Avoid
- Validating only by deploying and watching it fail.
- Tabs for indentation. YAML forbids them.
- Duplicate keys; the last one silently wins. Enable yamllint `key-duplicates`.
- Untested templating logic in Helm.

## Check
- `yamllint -s .`
- `kubeconform -strict -summary manifests/`
- `actionlint && helm lint --strict charts/app`
