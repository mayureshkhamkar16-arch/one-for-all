---
name: authorization-access-control
description: Designs and tests server-side authorization with deny-by-default, object ownership and tenant isolation to prevent IDOR and privilege escalation.
category: security
triggers: [authorization, access control, idor, rbac, abac, tenant isolation, permission check, privilege escalation, row level security]
agents: [security-master, backend-data-master, test-swarm]
---
# Authorization and access control

Every request checked on the server against who the caller is, what object they touch and which tenant it belongs to, with tests that prove users cannot cross those lines.

## When to use
- Adding roles, teams, sharing or multi-tenant features.
- Building any endpoint that takes an object id.
- After an IDOR or "saw another customer's data" report.
- Reviewing admin panels and internal tools.

## Steps
1. Write the policy as a table: roles or attributes down, actions across (read, create, update, delete, share, export), with conditions such as "owner only" or "same tenant". This is the spec tests will follow.
2. Deny by default: routes without an explicit policy return 403. Add a middleware or decorator that fails closed when no rule is attached.
3. Centralize checks in one policy module or engine, and call it from handlers with the real resource loaded:
   ```ts
   const doc = await repo.findById(id);
   if (!doc || !can(user, "update", doc)) return notFound();
   ```
4. Scope every query by tenant at the data layer: a repository that always adds `tenant_id = :currentTenant`, or database row-level security (for example PostgreSQL `CREATE POLICY ... USING (tenant_id = current_setting('app.tenant_id')::uuid)` with `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`).
5. Take identity and tenant from the verified session or token, never from request bodies, headers set by clients, or query parameters.
6. Block mass assignment: allowlist writable fields per role; never bind request bodies straight onto models with `role`, `ownerId` or `tenantId`.
7. Protect function-level routes: admin and internal endpoints check role server-side even when hidden in the UI.
8. Use unguessable ids (UUIDs) as defense in depth only; they do not replace checks.
9. Test the matrix: for each object route and method, call as owner, other user same tenant, user in another tenant, anonymous, and admin. Assert status and that no data changed.
10. Log denials with user, action and resource, and alert on bursts from one user.

## Checks (done when)
- A written policy table exists and matches the code.
- A route with no policy is rejected by default (tested).
- All data access for tenant-owned tables is scoped by tenant at the data layer.
- The cross-user and cross-tenant test matrix runs in CI and passes.
- Writable fields are allowlisted on every create and update endpoint.

## Pitfalls
- Checking permissions only in the frontend or API gateway.
- Checking that the user can access the parent, then loading a child by id without checking it belongs to that parent.
- Returning 403 for other tenants' objects, which confirms they exist; prefer 404.
- Caching responses without the user or tenant in the cache key.
- Background jobs and exports that bypass the policy module.
