---
name: jpa-hibernate
description: Design JPA and Hibernate entities, fetching, transactions and locking that avoid N+1 and lazy-load errors; use when working on Java ORM persistence.
category: backend
triggers: [jpa, hibernate, n+1, lazy loading, entity graph, spring data jpa, optimistic locking, orm java]
agents: [backend-data-master, speed-engineer]
---
# JPA and Hibernate done right

Entities that map cleanly to the schema, queries that load exactly what is needed, and transactions that are short and correct.

## When to use
- Designing entities and relationships for a Java or Kotlin service.
- Fixing N+1 queries, `LazyInitializationException` or slow saves.
- Adding concurrency control to updates.

## Steps
1. Let the schema lead: create tables with Flyway or Liquibase, map entities to them and run with `ddl-auto=validate`.
2. Make all associations lazy: `@ManyToOne(fetch = FetchType.LAZY)` (the default for `@ManyToOne` is eager). Collections are lazy by default; keep them that way.
3. Fetch per use case: `JOIN FETCH` in JPQL, `@EntityGraph(attributePaths = {"items"})` on Spring Data methods, or DTO projections for read-only views:
```java
@Query("select new com.acme.OrderRow(o.id, o.total, c.name) from Order o join o.customer c where o.status = :s")
List<OrderRow> findRows(@Param("s") Status s);
```
4. Never fetch-join two collections in one query (cartesian product); fetch the second with a separate query or `@BatchSize`.
5. Set `hibernate.default_batch_fetch_size` (for example 50) to turn N+1 lazy loads into batched `IN` queries.
6. Use `@Version` for optimistic locking on entities edited concurrently; handle `OptimisticLockException` with a retry or a 409.
7. Use `SEQUENCE` id generation with an allocation size matching the DB sequence increment for batch inserts; `IDENTITY` disables JDBC insert batching.
8. Enable batching for bulk writes: `hibernate.jdbc.batch_size=50`, `hibernate.order_inserts=true`, `hibernate.order_updates=true`.
9. Implement `equals` and `hashCode` on a stable business key or on id with a constant `hashCode`; never use all fields.
10. Keep transactions in the service layer and short; set `spring.jpa.open-in-view=false` so lazy loads in views fail fast.
11. Detect regressions: log SQL in tests, count statements with Hibernate statistics or a datasource proxy, and assert counts on hot paths.

## Checks (done when)
- No eager `@ManyToOne` or `@OneToOne` mappings unless justified.
- Hot endpoints run a constant number of queries regardless of row count.
- Entities edited by multiple users have `@Version`.
- `ddl-auto` is `validate` and migrations own the schema.
- Bulk inserts show batched statements in the SQL log.

## Pitfalls
- `CascadeType.ALL` with `orphanRemoval` on shared associations, deleting data unexpectedly.
- Bidirectional associations without helper methods that set both sides.
- Using `findAll()` then filtering in memory.
- `Lombok @Data` on entities generating equals, hashCode and toString over lazy collections.
- Long transactions holding row locks while calling remote services.
