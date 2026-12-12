---
name: hexagonal-architecture
description: Structures a service as a domain core with ports and adapters so business logic is testable without frameworks; use when logic is tangled with I/O.
category: architecture
triggers: [hexagonal architecture, ports and adapters, clean architecture, domain core, dependency inversion, testable business logic, decouple framework]
agents: [archify, deep-modules, backend-data-master]
---
# Apply ports and adapters

Business rules live in a core that imports nothing from the web framework, database driver or vendor SDKs; adapters plug into ports at the edges, so the core runs in fast unit tests.

## When to use
- Business rules are mixed into controllers, ORM models or message handlers.
- Tests need a running database or HTTP server to check simple logic.
- You expect to swap infrastructure (database, queue, payment vendor) or add new entry points (CLI, queue consumer).
- A service is growing past a few thousand lines and changes keep breaking unrelated parts.

## Steps
1. Identify use cases as application services: `PlaceOrder`, `CancelOrder`, `IssueRefund`. Each takes a plain input object and returns a result or a domain error.
2. Put domain entities, value objects and rules in `core/domain`. They must not import framework, ORM, HTTP or SDK packages.
3. Define ports as interfaces owned by the core:
   - Driving ports: the use case interfaces called from outside.
   - Driven ports: what the core needs, named in domain terms (`OrderRepository`, `PaymentGateway`, `Clock`, `EventPublisher`).
4. Implement adapters outside the core: `adapters/http` (controllers), `adapters/db` (repository using your ORM or SQL), `adapters/payments` (vendor client), `adapters/messaging`.
5. Wire everything in one composition root (`main` or app bootstrap): construct adapters, inject them into use cases. No service locator calls inside the core.
6. Keep transactions at the application service level: the use case opens a unit of work through a port, the adapter maps it to a real transaction.
7. Map at the boundary: HTTP DTOs to use case inputs, ORM rows to domain entities. Do not pass ORM objects into the core.
8. Enforce the dependency rule with a tool, for example `import-linter` contracts in Python, `dependency-cruiser` rules in JS or TS, or ArchUnit tests in Java, so `core` may never import `adapters`.
9. Test the core with in-memory fakes of driven ports; test each adapter with an integration test against the real dependency (container database, vendor sandbox).
10. Migrate incrementally: pick one use case, extract it, route the old controller through it, repeat.

## Checks (done when)
- `core` has zero imports of framework, ORM or SDK packages, enforced in CI.
- Each use case has unit tests that run without network or database in under a second.
- Each adapter has at least one integration test against the real dependency.
- One composition root constructs all dependencies.
- Swapping an adapter (for example the payment vendor) touches only adapter code and wiring.

## Pitfalls
- Creating a port for everything, including stable libraries like date parsing: only abstract I/O and volatile dependencies.
- Anemic domain with all logic in services: put invariants in entities and value objects.
- Leaking ORM lazy-loading into the core, which then triggers queries mid-logic: map to plain objects.
- Generic repositories (`findAll`, `save` for every type) that hide intent: name methods by use case need.
- Big-bang rewrites: migrate one use case at a time behind the existing entry points.
