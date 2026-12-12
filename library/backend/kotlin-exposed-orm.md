---
name: kotlin-exposed-orm
description: Use JetBrains Exposed for Kotlin SQL access with typed tables, transactions, migrations and safe queries; use when a Kotlin service persists data with Exposed.
category: backend
triggers: [exposed, kotlin orm, exposed dsl, kotlin sql, exposed dao, kotlin database]
agents: [backend-data-master, migration-safety]
---
# Kotlin persistence with Exposed

Typed, injection-safe SQL in Kotlin using the Exposed DSL, with explicit transactions, pooled connections and schema owned by migrations.

## When to use
- A Kotlin backend (Ktor or Spring) needs relational persistence without JPA.
- Writing typed queries that stay close to SQL.
- Reviewing Exposed code for transaction and N+1 problems.

## Steps
1. Add `exposed-core`, `exposed-jdbc` (and `exposed-java-time` or `exposed-kotlin-datetime`) plus the JDBC driver. Pin all Exposed modules to the same version and read the changelog on upgrades, since the API changed across 0.x and 1.0.
2. Connect through HikariCP: `Database.connect(HikariDataSource(config))`, pool size matched to the DB, credentials from env.
3. Define tables as objects:
```kotlin
object Orders : LongIdTable("orders") {
    val customerId = long("customer_id").index()
    val totalMinor = long("total_minor")
    val status = varchar("status", 20)
}
```
4. Own the schema with Flyway or Liquibase. Use `SchemaUtils.create` only in tests or prototypes; never rely on it to alter production tables.
5. Wrap every DB access in `transaction { }`; in coroutine code use `suspendTransaction` (1.0+; `newSuspendedTransaction` on 0.x) with `Dispatchers.IO` so JDBC does not block event loop threads.
6. Prefer the DSL for queries: `Orders.selectAll().where { Orders.status eq "PAID" }.limit(50)`. Exposed binds values as parameters; avoid `exec` with string concatenation of user input.
7. Avoid N+1: join with `Orders innerJoin Customers` and map rows once, or load related rows with a single `inList` query.
8. Batch writes with `Orders.batchInsert(rows) { this[Orders.totalMinor] = it.total }`.
9. Map rows to plain data classes at the repository edge; do not leak `ResultRow` or DAO entities into business code.
10. Set isolation and retries when needed: `transaction(transactionIsolation = Connection.TRANSACTION_SERIALIZABLE) { }` with a retry on serialization failures; keep transactions short.
11. Test repositories against the real engine with Testcontainers; enable `addLogger(StdOutSqlLogger)` in tests to inspect SQL.

## Checks (done when)
- No DB call happens outside a `transaction` block.
- Production schema changes come only from migration files.
- No raw SQL strings built from request data.
- Hot queries run a bounded number of statements.
- Repository tests pass on the production database engine.

## Pitfalls
- Lazy DAO references accessed outside the transaction, throwing errors.
- Calling blocking `transaction {}` directly inside Ktor handlers without a dispatcher switch.
- Mixing Exposed versions across modules, causing runtime `NoSuchMethodError`.
- Using `SchemaUtils.createMissingTablesAndColumns` in production and drifting from migrations.
- Large `inList` queries with thousands of ids; chunk them.
