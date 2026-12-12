---
name: kubernetes-patterns
description: Writes production-ready Kubernetes workloads with probes, resources, disruption budgets and security context; use when deploying or reviewing manifests.
category: devops
triggers: [kubernetes, k8s deployment, readiness probe, liveness probe, resource limits, poddisruptionbudget, hpa, kubectl, crashloopbackoff]
agents: [devops-master, security-master, observability-watchdog]
---
# Kubernetes Workload Patterns

Workloads that roll out with zero downtime, survive node drains, scale on load and run with least privilege.

## When to use
- Writing Deployment, Service, HPA or PDB manifests for a new service.
- Pods restart in loops, get OOMKilled or drop requests during rollouts.
- A security or reliability review of an existing namespace.

## Steps
1. Run at least 2 replicas (3 for critical paths) and spread them: `topologySpreadConstraints` on `topology.kubernetes.io/zone` and `kubernetes.io/hostname`.
2. Set requests from observed p95 usage. Set a memory limit equal to or slightly above the request; leave CPU limits off or generous to avoid throttling, unless the cluster policy requires them.
3. Probes with distinct jobs:
```yaml
startupProbe:   { httpGet: { path: /healthz, port: 8080 }, failureThreshold: 30, periodSeconds: 2 }
readinessProbe: { httpGet: { path: /ready,   port: 8080 }, periodSeconds: 5 }
livenessProbe:  { httpGet: { path: /healthz, port: 8080 }, periodSeconds: 10, failureThreshold: 3 }
```
   Readiness checks dependencies the pod needs to serve; liveness checks only that the process is not wedged.
4. Graceful shutdown: handle SIGTERM, keep `terminationGracePeriodSeconds` longer than the longest request, and add a `preStop` sleep of a few seconds so endpoints are removed before the app stops accepting.
5. Rolling update: `maxUnavailable: 0`, `maxSurge: 1` (or 25%) for user-facing services.
6. Add a `PodDisruptionBudget` with `maxUnavailable: 1` so node drains never take out all replicas.
7. Security context on every pod: `runAsNonRoot: true`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `capabilities: { drop: [ALL] }`, `seccompProfile: { type: RuntimeDefault }`. Enforce with Pod Security Admission label `pod-security.kubernetes.io/enforce: restricted`.
8. Config in ConfigMaps, secrets from an external store (see secrets-management); set `automountServiceAccountToken: false` unless the pod calls the API.
9. Autoscale with `HorizontalPodAutoscaler` (`autoscaling/v2`) on CPU or a custom metric; HPA needs CPU requests set.
10. Default-deny `NetworkPolicy` per namespace, then allow needed flows.
11. Debug: `kubectl describe pod`, `kubectl logs --previous`, `kubectl get events --sort-by=.lastTimestamp`, `kubectl debug -it <pod> --image=busybox --target=<container>`.

## Checks (done when)
- `kubectl rollout status deploy/<name>` completes while a load test shows zero 5xx.
- `kubectl drain <node> --ignore-daemonsets` never leaves the service with zero ready pods.
- `kubectl auth can-i --list --as=system:serviceaccount:<ns>:<sa>` shows only needed verbs.
- Namespace enforces the `restricted` Pod Security level without violations.
- No pod restarts from OOMKilled over a week at normal load.

## Pitfalls
- Liveness probes that call the database restart every pod during a database blip; keep dependencies out of liveness.
- Missing startup probe makes slow-booting apps fail liveness and loop forever.
- Using `latest` tags makes rollbacks and audits impossible; deploy immutable tags or digests.
- Memory limit far below real use causes silent OOMKills; check `kubectl describe` for `Last State: OOMKilled`.
- HPA and a fixed `replicas:` field both managed by GitOps fight each other; drop `replicas` from the manifest when HPA owns it.
