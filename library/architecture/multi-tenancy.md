---
name: multi-tenancy
description: Designs tenant isolation for SaaS data, compute and config, from shared tables with row security to dedicated stacks; use for multi-customer apps.
category: architecture
triggers: [multi tenancy, saas tenants, tenant isolation, row level security, tenant id, noisy neighbour, per tenant database]
agents: [archify, security-master, backend-data-master]
---
# Design multi-tenancy

Every request runs in exactly one tenant context, data cannot leak between tenants even when application code has a bug, and noisy tenants cannot starve others.

## When to use
- Building a SaaS product that serves many customer organisations.
- Adding enterprise customers who demand stronger isolation or data residency.
- A tenant data leak or near miss happened.
- One large tenant slows the system for everyone.

## Steps
1. Choose an isolation model per tier and write it in an ADR:
   - Pool: shared tables with a `tenant_id` column. Cheapest, needs strict enforcement.
   - Bridge: schema per tenant in a shared database. More isolation, harder migrations at scale.
   - Silo: database or full stack per tenant. Strongest isolation and residency, highest cost.
   Many products use pool by default and silo for top-tier or regulated customers.
2. Resolve the tenant once per request from a trusted source (the authenticated token's claim or a verified subdomain mapping), never from a request body field. Store it in request context.
3. Pool model: `tenant_id` on every tenant-owned table, part of every unique constraint and leading column of most indexes (`UNIQUE (tenant_id, email)`).
4. Enforce at the database with row-level security where supported. In PostgreSQL:
   ```sql
   ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
   CREATE POLICY tenant_isolation ON invoices
     USING (tenant_id = current_setting('app.tenant_id')::uuid);
   ```
   Set it per transaction with `SELECT set_config('app.tenant_id', $1, true)`, and connect as a role that does not own the tables and lacks `BYPASSRLS`.
5. Also scope in the data access layer (a repository that always adds the tenant filter), so isolation has two layers.
6. Scope everything else: cache keys, object storage prefixes, search indexes, queue messages, logs and metrics all carry the tenant id.
7. Noisy neighbours: per-tenant rate limits, job queue fairness (per-tenant concurrency caps), and query timeouts. Track usage per tenant.
8. Tenant lifecycle: provisioning, configuration, plan limits, export, and deletion with a verified purge across all stores and backups per your retention policy.
9. Migrations: in bridge or silo, run migrations through a tool that iterates tenants with progress tracking and can resume.
10. Test isolation explicitly: automated tests that authenticate as tenant A and try to read, update and list tenant B resources by id.

## Checks (done when)
- Tenant context comes only from authenticated identity, never client-supplied fields.
- Cross-tenant access tests fail with 404 for every resource type.
- Row-level security (or equivalent) blocks a query that forgets the tenant filter (tested).
- Cache keys, storage paths and search documents include tenant scope.
- Per-tenant rate limits and usage metrics exist.

## Pitfalls
- Trusting a `tenantId` in the request body or header from the client: derive it from the auth token.
- Background jobs and admin scripts that run without tenant context and bypass filters: set context explicitly or use a separate audited role.
- Connection pools that leak `set_config` values between requests: use transaction-local settings.
- Global unique constraints (email unique across all tenants) when tenants expect independence: scope constraints by tenant.
- Data residency promises without a silo option: decide placement rules before signing such contracts.
