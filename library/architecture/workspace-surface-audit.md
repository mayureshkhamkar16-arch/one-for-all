---
name: workspace-surface-audit
description: Audits everything a repository or workspace exposes, including entry points, scripts, public exports, endpoints, ports and tooling; use before refactors or reviews.
category: architecture
triggers: [surface audit, entry points, public api surface, exposed endpoints, repo audit, scripts inventory, attack surface]
agents: [understand-anything, security-master, archify]
---
# Audit the workspace surface

A complete inventory of what the workspace exposes to users, other code and the network, so changes, deprecations and security reviews start from facts.

## When to use
- Before a large refactor, package split or deprecation.
- Before a security review or penetration test you are authorised to commission.
- When a monorepo has unclear public packages and many scripts.
- After acquiring or inheriting a codebase.

## Steps
1. Runtime entry points: list `main` files, server bootstraps, CLI commands, worker and cron definitions, serverless handlers. Search manifests (`package.json` `bin` and `scripts`, `pyproject.toml` `[project.scripts]`, Dockerfile `CMD` and `ENTRYPOINT`, Procfile, cron or scheduler configs).
2. Network surface: every HTTP route, gRPC service, WebSocket path, webhook receiver and admin page, with its auth requirement. Extract routes from the framework router or the OpenAPI spec; note any route without authentication.
3. Listening ports and exposed services from container and orchestration configs (`EXPOSE`, service and ingress definitions, load balancer rules).
4. Library surface: for each package, the public exports (`exports` field in `package.json`, `__all__`, public modules) and who imports them across the workspace.
5. Data surface: databases, buckets, queues and topics each component reads or writes, and which are shared between components.
6. Developer surface: scripts and make targets, git hooks, CI workflows and their triggers, required local tools and versions.
7. Third-party surface: external APIs called, outbound webhooks, SDKs, and credentials each needs (names only, never values).
8. Put the inventory in one table per category with columns: item, location, owner, consumers, auth or access, status (active, deprecated, unknown).
9. Flag findings: unauthenticated routes, unused exports, duplicated scripts, unknown owners, debug or admin endpoints reachable in production, CI workflows with broad permissions.
10. Turn findings into tickets ranked by risk, and store the inventory with the repo so it can be refreshed.

## Checks (done when)
- Every entry point, route, port, package export and scheduled job is listed with a location.
- Every network route shows its authentication requirement.
- Unknown-owner and unauthenticated items are flagged with a ticket.
- The inventory lists credentials by name and location only, with no values.
- A refresh method (script or checklist) is documented.

## Pitfalls
- Trusting docs instead of code and config: derive the list from source and manifests.
- Missing scheduled jobs and queue consumers, which have no URL: check scheduler and worker configs.
- Forgetting environment-specific routes enabled by flags: check flag and env conditions.
- Testing exposure against systems you are not authorised to probe: stay within your own environments and written scope.
- A one-off audit that goes stale: keep it in the repo and refresh it on major changes.
