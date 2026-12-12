# YAML: performance
Load with rules/yaml.md when the task touches performance.

## Do
- Cache dependencies in CI with `actions/setup-node` `cache: npm` (and the setup-python, setup-go equivalents) or `actions/cache` keyed on `hashFiles('**/package-lock.json')`.
- Cache Docker layers with `docker/build-push-action` `cache-from: type=gha` and `cache-to: type=gha,mode=max`.
- Skip unrelated runs with `paths:` and `paths-ignore:` filters.
- Run independent jobs in parallel and connect only real dependencies with `needs:`.
- Keep the default shallow checkout; set `fetch-depth: 0` only when history is needed.
- Cancel superseded runs with `concurrency` groups.
- Kubernetes: set requests from measured usage and memory limits; scale with a `HorizontalPodAutoscaler`.
- Add a cheap readiness probe and a separate liveness probe; add a `PodDisruptionBudget`.
- Spread replicas with `topologySpreadConstraints`.
- In Compose, add `healthcheck` and `depends_on: { db: { condition: service_healthy } }` instead of sleep loops.
- In Python, parse large YAML with `yaml.load(f, Loader=yaml.CSafeLoader)` when libyaml is available.

## Avoid
- Reinstalling dependencies in every job without a cache.
- Liveness probes that call the database. A slow dependency then restarts every pod.
- CPU limits set far below observed usage. Watch throttling metrics.
- One giant workflow that runs everything on every push.

## Check
- `gh run view <run-id> --json jobs` to compare job durations before and after.
- `kubectl top pods -n <ns>` against the requested resources.
- `docker compose config --quiet` then `docker compose up --wait` to confirm health checks pass.
