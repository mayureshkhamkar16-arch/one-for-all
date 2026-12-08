---
name: database
description: "Industry-standard database design reference - SQL vs NoSQL decisions, normalization, primary key strategy, indexing, migrations, multi-tenancy, and audit/soft-delete patterns. Postgres-first with current (2026) engineering guidance. Use when designing any database schema, writing migrations, choosing indexes, or making data-modeling decisions."
---

Database Design Master - Schema, Indexing & Migration Reference

Companion to `backend-architecture.md` (the service layer above this) and
`security.md` (query safety, least-privilege DB accounts, backups). This
file covers the data layer itself: what to model, how to key it, how to
index it, and how to change it safely over time.

**Why schema decisions deserve deliberate upfront thought:** the cost of
getting schema wrong is asymmetric - application code is cheap to refactor,
but a primary-key choice or a denormalized table baked into millions of
rows is not. The decisions in this file (primary keys, normalization level,
indexing, migration tooling) are specifically the ones that are expensive to
reverse once real data accumulates against them.

---

## PART 1: SQL vs NoSQL

### 1.1: Default to SQL (PostgreSQL) unless a specific reason says otherwise

- **Strong consistency and ACID transactions** are unmatched for anything
  involving money, inventory, or any data where "this update either fully
  happened or fully didn't" matters - every serious fintech, payments, and
  health-tech system runs a relational core specifically for this reason.
  This directly applies to order/payment/inventory data in an e-commerce
  context (see `ecommerce.md`).
- Mature query optimizers (window functions, CTEs, recursive queries)
  handle analytical/reporting workloads that NoSQL engines can only
  approximate through separate pipelines
- **If unsure, start with SQL** - migrating from a well-normalized SQL
  schema to NoSQL later (denormalizing into documents) is a well-understood,
  identical-pattern migration; going the other direction is harder

### 1.2: When NoSQL genuinely fits better

- Genuinely schema-less/highly variable data shape across records
- Extreme horizontal write scale where relational consistency isn't the
  priority
- **Redis specifically remains the default cache/session layer in
  essentially every modern stack regardless of the primary database choice**
 - this isn't a SQL-vs-NoSQL question, Redis sits alongside whichever
  primary database is chosen (see `backend-architecture.md` Part 3)

### 1.3: If choosing NoSQL, model differently - don't just port the SQL schema

NoSQL data modeling follows a **query-driven design** approach, not the
traditional entity-relationship model - design the schema around how data
will actually be *read*, embedding related data into single documents to
avoid the joins that don't exist in the same form in NoSQL. Denormalization
here is the deliberate strategy (unlike SQL, where denormalization is the
exception - see Part 3), because duplicating data across documents is what
enables the fast, join-free reads NoSQL is chosen for in the first place.

---

## PART 2: PRIMARY KEY STRATEGY

**The decision boundary is one question: do IDs need to be unique across
multiple databases without a central coordinator?**

| If NO (single-cluster deployment - covers most SaaS/web products) | If YES (sharded systems, offline-first client-generated IDs) |
|---|---|
| **BIGSERIAL / identity column** (default) | **UUID v7** (timestamp-ordered) |
| 8-byte sequential integer | 16 bytes - double the on-disk width |
| Appends to the right edge of the B-tree on insert - fast | Timestamp-ordered means it also appends to the end rather than scattering page splits (unlike random UUID v4) |
| Benchmarks roughly 20-40x faster on reads than UUID (directional - varies with index size/cache/concurrency) | Justified specifically when global uniqueness without coordination is a real requirement |

**Never use UUID v4 (random) as a primary key** if a UUID is genuinely
needed - random UUIDs cause page splits scattered across the B-tree, which
is where UUIDs' historical performance-problem reputation comes from.
**Prefer UUID v7 over v4** whenever a UUID is the right call at all - 
PostgreSQL 18+ ships a native `uuidv7()` function, so the database generates
ordered UUIDs directly without needing application-code or extension
support.

**Default to BIGSERIAL** for the single-Postgres-cluster deployment most
projects (including small to mid-scale systems) actually run on.

---

## PART 3: NORMALIZATION

### 3.1: Target Third Normal Form (3NF); denormalize only on evidence

"Normalize first, denormalize later" is correct advice but needs a concrete
trigger, not a vibe. The actual breakpoint:

1. Run `EXPLAIN ANALYZE` on the slow query
2. If a sequential scan or a specific join dominates the query cost,
   measure the **read-to-write ratio** on the columns you'd denormalize
3. If reads outnumber writes by roughly **10:1 or more**, denormalization
   (or a materialized view) pays off - you amortize the duplication-
   maintenance cost across many reads per write
4. If writes are frequent, **leave it normalized** - keeping duplicated
   copies consistent will cost more than the read savings
5. **Consider a Redis caching layer (`backend-architecture.md` Part 3)
   before denormalizing the table** - caching often solves "this read is
   slow" without permanently complicating the schema the way a
   denormalization does

### 3.2: Over-normalization is a real failure mode too - not just under-normalization

There's a documented real-world case of a fintech startup that collapsed
under peak load after decomposing currency codes, transaction types, and
timestamp components into separate lookup tables - turning simple reads
into queries requiring 10+ joins. More tables is not automatically more
correct. Both directions (over- and under-normalized) are failure modes;
the discipline in 3.1 is what keeps the schema on the correct side.

### 3.3: Never store money as FLOAT

Use `DECIMAL`/`NUMERIC` for any monetary value - floating-point types
introduce rounding errors that are unacceptable for money, full stop. This
applies to every price, total, tax, and discount field in an e-commerce or
financial schema (see `ecommerce.md`).

---

## PART 4: VARIABLE / SEMI-STRUCTURED DATA (JSONB)

When a table needs some genuinely variable attributes (e.g. product
specifications that differ wildly by category), the escalation ladder is:

1. **Never use Entity-Attribute-Value (EAV)** - a tall `entity_id,
   attribute, value` table that forces a self-join per attribute. This is
   an anti-pattern to avoid entirely, not tune; it runs orders of magnitude
   slower than the JSONB alternative for the equivalent unindexed query.
2. **Collapse variable attributes into a single JSONB column** instead
3. **Add a GIN index** once you're actually querying into that JSONB
   column - this makes containment/key lookups fast, at the cost of slower
   writes (acceptable for columns queried far more often than updated)
4. **Extract frequently-queried fields into typed columns** as the table
   grows - bare/unindexed JSONB queries have been benchmarked at roughly
   160x slower than an equivalent typed-column query in one real test, and
   JSONB's storage overhead (repeating every key name on every row) runs
   roughly 6.5x a typed column's footprint at scale

**Practical row-count thresholds** (directional, verify against your own
data/query shapes, not a hard law): bare JSONB is fine under roughly
100,000 rows; extract hot fields to columns in the 100K-1M range; above a
million rows, reserve JSONB strictly for the genuinely non-core variable
tail of the data, not for anything queried/filtered/sorted on regularly.

---

## PART 5: INDEXING

### 5.1: Index types (Postgres - the default is almost always B-tree)

| Index type | Use case | Write cost | Read profile |
|---|---|---|---|
| **B-tree** (default) | Equality, ranges, `ORDER BY` - most scalar columns | Low | O(log n) |
| **Hash** | Equality only (`=`) on high-cardinality lookup keys | Low | Fast on `=` |
| **GIN** | Arrays, JSONB, full-text search | High | Fast on "contains" queries |
| **BRIN** | Large, physically-ordered tables (append-only logs, time-series) | Very low | Range queries only, and ONLY helps when values correlate with physical row order |
| **GiST / SP-GiST** | Geometric/spatial data, non-balanced structures | Medium | Medium |
| **Covering (`INCLUDE`)** | Index-only scans avoiding heap access on hot read paths | Medium | Index-only (fastest possible read) |

**Two operational details that matter more than the type choice itself:**

1. **BRIN only earns its tiny footprint when column values correlate with
   physical row insertion order** - append-only logs/time-series qualify;
   randomly-inserted data gets zero benefit from a BRIN index. Don't reach
   for BRIN reflexively just because it's cheap.
2. **On a live production table, always build with `CREATE INDEX
   CONCURRENTLY`** - avoids locking writes during index creation, at the
   cost of scanning the table twice instead of once. Forgetting
   `CONCURRENTLY` on a production table is one of the most common ways a
   routine "just add an index" change turns into an outage.

### 5.2: Composite index column order matters

When indexing multiple columns together, order matters - put the
column(s) most commonly used in equality filters first, range/sort columns
after. (PostgreSQL 18's B-tree "skip scan" softens the penalty for getting
this order slightly wrong by letting queries use a multi-column index even
without constraining the leading column - but this doesn't remove the value
of ordering composite indexes thoughtfully from the start.)

### 5.3: Over-indexing has a real cost

Every index speeds up reads but slows down writes (every `INSERT`/`UPDATE`
must maintain every index on the table) and adds storage. Index what your
actual query patterns need - don't add an index "just in case" without a
query that would use it.

---

## PART 6: AUDIT COLUMNS, SOFT DELETES, LIFECYCLE

### 6.1: Standard columns on essentially every table

```sql
created_at  TIMESTAMP NOT NULL DEFAULT now(),
updated_at  TIMESTAMP NOT NULL DEFAULT now(),  -- maintained by a trigger, not app code
deleted_at  TIMESTAMP NULL                      -- nullable, for soft delete
```

### 6.2: Soft delete + unique constraint trap (and the fix)

Soft-deleting (`deleted_at = now()` instead of removing the row) preserves
history and referential integrity - but naively adding a unique constraint
on, say, `email` breaks when a user soft-deletes their account and later
tries to re-register with the same email. **Fix: a partial unique index**:

```sql
CREATE UNIQUE INDEX idx_users_email_active
  ON users (email)
  WHERE deleted_at IS NULL;
```
This applies the uniqueness constraint only to live (non-deleted) rows.

### 6.3: Never trust client-supplied audit data

`updated_by`, `created_by`, and similar fields must be derived server-side
from the authenticated session - never trust a client-submitted value for
"who did this." This is also a `security.md` concern (audit-trail
integrity), not just a data-modeling one.

---

## PART 7: MULTI-TENANCY (if the project ever serves multiple distinct customers/orgs on shared infrastructure)

Three patterns on a cost-vs-isolation spectrum:

| Pattern | Isolation | Cost | Notes |
|---|---|---|---|
| **Shared schema + `tenant_id` column** | Lowest - highest data-leak risk if misconfigured | Cheapest | Best default for most SaaS starting out. Every indexed column should lead with `tenant_id` (e.g. `INDEX (tenant_id, status)`) |
| **Schema-per-tenant** | Moderate | Migration complexity - every schema change now runs across N schemas | Middle ground |
| **Database-per-tenant** | Highest - strongest possible isolation | Roughly 3-5x more expensive to maintain | Reserve for tenants/regulations that genuinely require physical separation |

**If using the shared-schema model, PostgreSQL Row-Level Security (RLS) is
the mechanism that actually keeps tenants apart** - and it has a safety
property worth internalizing: an RLS policy that's too restrictive, or
simply forgotten, causes queries to **fail closed** (return nothing) rather
than leak data - a far safer failure mode than a hand-written `WHERE
tenant_id = ?` that a future developer forgets to add to some new query.

RLS-specific pitfalls: superusers always bypass RLS (deploy the
application's DB connection under an unprivileged role, never as
superuser); tenant context must be reset after every request in
connection-pooled environments; a policy that queries its own table can
recurse - resolve with a `SECURITY DEFINER` function if that comes up.

---

## PART 8: MIGRATIONS

### 8.1: Forward-only by default (this is a discipline, not a limitation to work around)

**Prefer forward-only migrations, gated by feature flags, over relying on
rollback.** Treat rollback as a last resort, not a routine operation. This
is intentional design, not a gap: make additive, reversible-by-construction
changes (add a new column rather than rename/remove one immediately; write
to both old and new structures during a transition period) and gate the
actual cutover behind a flag rather than depending on being able to cleanly
undo a schema change on a live production database with real data in it.

### 8.2: Tooling landscape

| Tool | Style | Rollback |
|---|---|---|
| **Drizzle Kit** | TypeScript-first, SQL stays visible | No built-in rollback by design |
| **Prisma Migrate** | Managed migration history, shadow-database workflow | No built-in rollback - forward-only with flags |
| **Atlas** | Declarative (Terraform-like) | Auto-calculates reverse migrations |
| **Flyway / Liquibase** | Versioned SQL files / JVM changelogs | Liquibase supports explicit paired rollback scripts |

Choose based on two questions: do you want SQL to stay visible (Drizzle,
Flyway) or abstracted (Prisma, Liquibase)? Do you need automated reverse
migrations as a hard requirement (Atlas, Liquibase), or is forward-only with
flags acceptable (the common, pragmatic answer for most teams)?

### 8.3: Migration safety checklist

- [ ] Test the migration against a copy of production-shaped data, not just
      an empty dev database
- [ ] Additive changes (new nullable column, new table) ship separately
      from destructive changes (dropping a column, renaming) - never combine
      both in one migration
- [ ] Any index creation on a live table uses `CREATE INDEX CONCURRENTLY`
      (Part 5.1)
- [ ] A destructive change (drop column/table) only happens after
      confirming, in production, that nothing still reads the
      old structure - not just checking the current codebase
- [ ] Migrations run automatically as part of the deployment pipeline
      (`devops-deployment.md`), not as a manual "don't forget to run this"
      step

---

## PART 9: CONNECTION TO THE OTHER SKILL FILES

- Query safety (parameterized queries, least-privilege DB accounts,
  preventing SQL injection) is defined in full in `security.md` Part 3 and
  Part 8 - this file assumes that discipline on every query against the
  schema designed here
- How the API layer queries this data is covered in `backend-architecture.md`
- E-commerce-specific schema patterns (inventory reservation to prevent
  overselling, order state machines, cart/checkout data model) are covered
  in `ecommerce.md`, building on the general principles here

---

## Verification discipline

Specific benchmark numbers in this file (20-40x for BIGSERIAL vs UUID,
~160x for bare JSONB, 3-5x for database-per-tenant cost) come from
individual published benchmarks with stated or unstated methodology - they
are directional signals for which default to pick, not guaranteed
figures for any specific workload. Measure against actual data and query
shapes before treating a specific number as load-bearing for a real
decision. PostgreSQL-version-specific features referenced here (native
`uuidv7()`, `WITHOUT OVERLAPS` temporal constraints, B-tree skip scan) are
current as of PostgreSQL 18 - verify the deployed Postgres version supports
a given feature before relying on it.