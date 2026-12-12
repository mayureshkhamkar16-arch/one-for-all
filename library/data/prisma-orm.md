---
name: prisma-orm
description: Builds and reviews Prisma ORM schemas, queries, migrations and transactions in TypeScript services while avoiding N+1 and connection issues.
category: data
triggers: [prisma, prisma schema, prisma migrate, orm, typescript database, n+1, prisma client, prisma transaction]
agents: [backend-data-master, migration-safety]
---
# Prisma ORM done right

A Prisma setup with a reviewed schema, migrations committed to version control, efficient queries and one client per process.

## When to use
- Starting a TypeScript or Node service with Prisma.
- Reviewing Prisma queries that are slow or run many round trips.
- Setting up migration flow across dev, CI and production.
- Hitting connection limits on serverless or edge runtimes.

## Steps
1. Model in `schema.prisma` with explicit constraints: `@id`, `@unique`, `@@unique([a, b])`, `@@index([tenantId, createdAt])`, and `onDelete` on relations. Map to snake_case tables with `@@map` and `@map` if the database convention requires it.
2. Money as `Decimal` or integer minor units, never `Float`. Timestamps `DateTime` with `@default(now())` and `@updatedAt`.
3. Migrations:
   - Dev: `npx prisma migrate dev --name add_orders` creates SQL in `prisma/migrations/`. Read and commit the SQL.
   - CI and production: `npx prisma migrate deploy` only. Never run `migrate dev` or `db push` against production.
   - Check drift in CI with `npx prisma migrate diff` against the migrations folder.
4. One `PrismaClient` per process. In dev with hot reload, store it on `globalThis` so reloads do not open new pools.
5. Avoid N+1: fetch relations with `include` or `select` in one call, or batch with `findMany({ where: { id: { in: ids } } })`. Select only needed fields with `select`.
6. Transactions: `prisma.$transaction([a, b])` for independent writes; interactive `prisma.$transaction(async (tx) => { ... })` for read-then-write logic, kept short, with `timeout` set. Use atomic updates (`{ increment: 1 }`) instead of read-modify-write.
7. Pagination: cursor based (`cursor`, `take`, `skip: 1`) for large lists, not `skip` with large offsets.
8. Raw SQL only through tagged templates (``prisma.$queryRaw`select ... where id = ${id}` ``) which parameterize values; never `$queryRawUnsafe` with user input.
9. Serverless: put a pooler in front of the database (PgBouncer, your platform pooler or Prisma's own accelerate service) and keep the pool small per instance (in Prisma 7 set `max` on the driver adapter's pool; `connection_limit` in the URL only applied to the legacy engine).
10. Log slow queries in staging with `new PrismaClient({ log: ['query', 'warn', 'error'] })` and inspect the SQL Prisma generates.

## Checks (done when)
- `prisma/migrations` is committed and `migrate deploy` runs in the release pipeline.
- No `Float` used for money; unique and index directives exist for every lookup path.
- A list endpoint issues a fixed number of queries regardless of row count (verified by query log).
- No `$queryRawUnsafe` or `$executeRawUnsafe` with interpolated input (grep).
- Only one client instance is created per process.

## Pitfalls
- Editing an already applied migration file breaks checksums for every environment; add a new migration instead.
- `db push` in a shared environment drops data without a migration record.
- Interactive transactions that call external APIs hold connections and locks; do network calls outside.
- Deeply nested `include` can generate very large queries; split or `select` narrowly.
- Default enum or column renames in Prisma become drop and create; hand-edit the SQL to `rename` and review.
