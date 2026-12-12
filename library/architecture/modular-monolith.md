---
name: modular-monolith
description: Splits one deployable application into strongly bounded modules with owned data and explicit interfaces; use instead of premature microservices.
category: architecture
triggers: [modular monolith, module boundaries, bounded context, monolith vs microservices, split monolith, module api, internal modules]
agents: [archify, deep-modules, backend-data-master]
---
# Build a modular monolith

One deployable unit, many modules with hard boundaries: each module owns its tables and exposes a small public API, so you keep deployment simplicity and can extract a service later if numbers demand it.

## When to use
- A new product with one team or a few teams and no proven need for independent scaling.
- An existing monolith where any change ripples across unrelated features.
- A team considering microservices mainly for code organisation.
- Preparing to extract one service later without a rewrite.

## Steps
1. Find module boundaries from the business, not the tech layers: `catalog`, `orders`, `billing`, `identity`, `notifications`. Use event storming or a list of nouns and who changes them.
2. Lay out code by module, each with `api/` (public interface and DTOs), `internal/` (domain, persistence, handlers) and tests. Example: `modules/orders/api`, `modules/orders/internal`.
3. Data ownership: each module owns its tables, ideally in its own database schema (`orders.*`, `billing.*`). No module reads or writes another module's tables; no cross-module foreign keys or joins.
4. Communication rules:
   - Synchronous: call the other module's `api` interface in process.
   - Asynchronous: publish domain events (`OrderPlaced`) through an in-process bus or an outbox table; subscribers react in their own transaction.
5. Enforce boundaries automatically: language visibility (Java packages plus ArchUnit, .NET internal plus assembly per module, Go `internal/` directories) or lint rules (`dependency-cruiser`, `import-linter`) failing CI on imports of another module's internals.
6. Shared kernel stays tiny: IDs, money type, clock, logging. Anything else shared needs a written reason.
7. Give each module an owner in `CODEOWNERS` and a short README listing its public API and events.
8. Keep one build and one deploy, but run each module's tests in isolation so failures point at one module.
9. Define extraction criteria up front (independent scaling, different release cadence, separate compliance scope). Only when one is met, move a module behind a network API; its boundaries already match.

## Checks (done when)
- CI fails if any module imports another module's internals.
- No SQL query touches tables of two modules.
- Each module has an owner, a README with its public API, and its own test suite.
- Cross-module side effects use events or the public API only.
- A dependency graph of modules has no cycles (check with `madge --circular` or the language equivalent).

## Pitfalls
- Splitting by technical layer (controllers, services, repositories) instead of by business capability: boundaries then cut every feature.
- A shared "common" module that grows into a dumping ground: review every addition.
- Cross-module joins for a report: build a read model fed by events or a reporting replica instead.
- Distributed transactions inside a monolith via shared tables: use events and eventual consistency between modules.
- Extracting services before boundaries are stable: fix boundaries in process first, it is far cheaper.
