# Java Spring: performance
Load with rules/java-spring.md when the task touches performance.

## Do
- Find N plus 1 queries with `spring.jpa.properties.hibernate.generate_statistics=true` or a query counter in tests, then fix them with `JOIN FETCH`, `@EntityGraph` or DTO projections.
- Default associations to `FetchType.LAZY`, including `@ManyToOne` and `@OneToOne`.
- Page large reads with `Pageable` and `Slice` (no count query), or keyset pagination for deep pages.
- Batch writes: `spring.jpa.properties.hibernate.jdbc.batch_size=50` with `order_inserts=true` and `order_updates=true`.
- Use interface or record projections to load only needed columns.
- Tune HikariCP: set `spring.datasource.hikari.maximum-pool-size` from measured load, often 10 to 20 per instance, not hundreds.
- Cache hot, rarely changing reads with `@Cacheable` backed by Caffeine or Redis and set a TTL.
- Turn on virtual threads for blocking IO workloads with `spring.threads.virtual.enabled=true` (Spring Boot 3.2 and Java 21 or later).
- Set connect and read timeouts on every outbound client.
- Turn on response compression with `server.compression.enabled=true` for JSON APIs.
- Monitor with Micrometer and Actuator metrics (`http.server.requests`, `hikaricp.connections.pending`).
- Profile with Java Flight Recorder (`-XX:StartFlightRecording`) or async-profiler before optimizing code.
- Set container-aware memory flags such as `-XX:MaxRAMPercentage=75`.

## Avoid
- `FetchType.EAGER` on collections. It loads huge graphs on every query.
- Open Session in View for APIs. Set `spring.jpa.open-in-view=false` and fetch what the endpoint needs.
- `findAll()` on large tables. Page or stream with a bounded query.
- Blocking calls inside WebFlux handlers. Use reactive drivers or offload with `Schedulers.boundedElastic()`.
- Long transactions that include remote HTTP calls. Call out first, then open the transaction.

## Check
- Hibernate statistics or a datasource-proxy query count show a fixed number of queries per request.
- A load test with Gatling, k6 or JMeter meets the p95 latency target.
- `/actuator/metrics/hikaricp.connections.pending` stays near zero under load.
