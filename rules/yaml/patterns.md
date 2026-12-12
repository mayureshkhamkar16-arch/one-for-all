# YAML: patterns
Load with rules/yaml.md when the task touches patterns.

## Do
- Indent with two spaces and keep one style for lists across the repo.
- Quote strings that YAML 1.1 parsers read as other types: `"no"`, `"on"`, `"1.10"`, `"0755"`, `"2024-01-01"`.
- Use block scalars for multi-line text: `|` keeps newlines, `>` folds, `|-` strips the final newline.
- Use anchors and merge keys (`<<: *defaults`) only within one file and only for small blocks.
- Express environments with Kustomize overlays or Helm values files, not copied manifests.
- Share CI logic with reusable workflows (`on: workflow_call`) and composite actions.
- Add `concurrency:` with `cancel-in-progress: true` for branch builds.
- Set `timeout-minutes` on every job.
- Label Kubernetes objects with the `app.kubernetes.io/*` recommended labels.
- Type `workflow_dispatch` inputs (`type: choice`, `type: boolean`).
- Comment why a value is set, not what it is.

## Avoid
- Unquoted versions such as `3.10`, which parse as the float 3.1.
- Copy-pasted blocks drifting between environments.
- Deep nesting past about five levels. Split the file.
- Heavy logic in Helm templates. Keep templates declarative.
- Relying on map key order.

## Check
- `yamllint -s .`
- `kustomize build overlays/prod | kubeconform -strict -summary`
- `yq '.. | select(tag == "!!float")' file.yaml` to spot versions parsed as numbers.
