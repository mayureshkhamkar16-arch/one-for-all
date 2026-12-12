---
name: mybatis-mapping
description: Write MyBatis mappers with safe parameter binding, result maps, dynamic SQL and batching in Spring Boot; use when a Java app uses MyBatis for SQL.
category: backend
triggers: [mybatis, mybatis mapper, sql mapping java, dynamic sql, resultmap, mybatis spring boot]
agents: [backend-data-master, security-master]
---
# MyBatis mapping

SQL-first data access with MyBatis that is injection-safe, maps results explicitly and performs well for lists and batches.

## When to use
- A Java or Kotlin service uses MyBatis instead of a full ORM.
- Writing complex reporting SQL that an ORM handles poorly.
- Reviewing mapper XML for SQL injection.

## Steps
1. Add `mybatis-spring-boot-starter`, then configure `mybatis.mapper-locations=classpath:mapper/*.xml` and `mybatis.configuration.map-underscore-to-camel-case=true`.
2. Declare mapper interfaces with `@Mapper` and keep SQL in XML for anything beyond one line; annotations are fine for trivial queries.
3. Bind values only with `#{}`, which creates prepared statement parameters. `${}` inlines raw text; use it only for identifiers chosen from a server-side allowlist:
```xml
<select id="findByStatus" resultMap="OrderMap">
  SELECT id, status, total_minor FROM orders
  WHERE status = #{status}
  ORDER BY ${sortColumn}  <!-- sortColumn validated against an allowlist in Java -->
  LIMIT #{limit}
</select>
```
4. Define `<resultMap>` for non-trivial mappings, with `<association>` and `<collection>` for nested objects. Prefer one joined query with nested result maps over nested selects, which cause N+1.
5. Use dynamic SQL tags: `<where>`, `<if test="...">`, `<choose>`, `<foreach collection="ids" item="id" open="(" separator="," close=")">`. Cap the size of `IN` lists.
6. Paginate with keyset or limit and offset parameters; never fetch whole tables.
7. Generated keys: `useGeneratedKeys="true" keyProperty="id"` on inserts.
8. Bulk writes: use a `SqlSession` opened with `ExecutorType.BATCH` from the `SqlSessionFactory`, flushing every few hundred rows.
9. Transactions come from Spring `@Transactional` on services; mappers stay transaction-agnostic.
10. Test mappers against the real database engine with Testcontainers and `@MybatisTest` or a slim Spring context.

## Checks (done when)
- `grep -rn '\${' src/main/resources/mapper` shows only allowlisted identifiers.
- Every list query has a limit or pagination.
- Nested objects load with a bounded number of queries.
- Mapper tests run against the production database engine.
- Column names map consistently via camel case setting or result maps.

## Pitfalls
- Building `ORDER BY` or `LIKE` clauses with `${}` from request input, enabling SQL injection.
- `LIKE '%${q}%'`; instead use `LIKE CONCAT('%', #{q}, '%')` or bind a pre-built pattern.
- Empty `<foreach>` producing `IN ()` syntax errors; guard with `<if test="ids != null and !ids.isEmpty()">`.
- Nested `select=` associations triggering one query per row.
- Silent null mapping because column aliases do not match property names.
