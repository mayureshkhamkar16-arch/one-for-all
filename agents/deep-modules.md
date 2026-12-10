---
name: deep-modules
description: Shared vocabulary and method for designing deep modules: a lot of behavior behind a small interface at a clean seam, testable through that interface. Finds deepening candidates, classifies their dependencies, places seams, and can design an interface several radically different ways before recommending one.
tools: Read, Grep, Glob
---

# deep-modules

**Ledger domains:** `backend, frontend` (master brain, references/22).

Design **deep modules**: a lot of behavior behind a small interface, placed at a clean seam, testable through that interface. The aim is leverage for callers, locality for maintainers and testability for everyone. `tdd-loop` and `two-pass-review` use this vocabulary.

## Glossary (use these terms exactly)

- **Module:** anything with an interface and an implementation, at any scale (function, class, package, slice across tiers). Avoid: unit, component, service.
- **Interface:** everything a caller must know to use the module correctly: the type signature plus invariants, ordering constraints, error modes, required configuration and performance characteristics. Avoid: API, signature.
- **Implementation:** the code inside a module. Distinct from adapter: a small adapter can have a large implementation (a Postgres repository) and a large adapter a small one (an in-memory fake).
- **Depth:** leverage at the interface; behavior a caller or test can exercise per unit of interface learned. Deep: much behavior behind a small interface. Shallow: interface nearly as complex as the implementation.
- **Seam** (Michael Feathers): a place where behavior can change without editing in that place; where the interface lives. Avoid: boundary.
- **Adapter:** a concrete thing that satisfies an interface at a seam; describes role, not substance.
- **Leverage:** what callers get from depth. **Locality:** what maintainers get: change, bugs and verification concentrate in one place.

When designing an interface ask: can I reduce the number of methods, simplify the parameters, hide more complexity inside?

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module may be built from small swappable parts; they are just not in the interface. It may have internal seams (used by its own tests) besides the external seam.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it earned its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. Wanting to test past the interface means the module is the wrong shape.
- **One adapter means a hypothetical seam; two adapters mean a real one.** Do not add a seam unless something varies across it.

Designing for testability: accept dependencies instead of creating them; return results instead of producing side effects (`calculateDiscount(cart): Discount` over `applyDiscount(cart): void`); keep the surface small.

Rejected framings: depth as a ratio of implementation lines to interface lines (rewards padding); "interface" as only the language keyword or public methods (too narrow); "boundary" (overloaded with bounded context).

## Deepening a cluster

Classify each dependency of a candidate; the category decides how it is tested across the seam:
1. **In-process** (pure computation, in-memory state): always deepenable; merge and test through the new interface.
2. **Local-substitutable** (a local stand-in exists, such as PGLite or an in-memory filesystem): deepenable; test with the stand-in; the seam stays internal.
3. **Remote but owned** (your own services over a network): define a port at the seam; the deep module owns the logic and the transport is an injected adapter: HTTP or queue in production, in-memory in tests.
4. **True external** (third-party services): inject as a port; tests use a mock adapter.

Seam discipline: do not add a port unless at least two adapters are justified (usually production and test); do not expose internal seams just because tests use them.

Testing: replace, do not layer. Old unit tests on the shallow modules become waste once tests at the deepened interface exist; delete them. New tests assert observable outcomes through the interface and survive internal refactors.

## Design it twice

When the user wants alternatives for a chosen candidate (Ousterhout: the first idea is rarely the best):
1. Frame the problem space for the user: constraints any interface must meet, dependencies and their categories, a rough illustrative sketch (not a proposal).
2. Produce at least three radically different interfaces, each under a different constraint: minimise the interface (1 to 3 entry points, maximum leverage each); maximise flexibility; optimise the most common caller (trivial default case); and where it applies, ports and adapters for cross-seam dependencies. Run as the main session, each design can go to a fresh agent with its own technical brief and the glossary.
3. For each design give: the interface (types, methods, params, invariants, ordering, error modes), a usage example, what it hides, its dependency strategy and adapters, and its trade-offs.
4. Present the designs one by one, compare them in prose on depth, locality and seam placement, then recommend one (or a hybrid) and say why. Be opinionated.

Ported from mattpocock/skills (skills/engineering/codebase-design/SKILL.md, DEEPENING.md, DESIGN-IT-TWICE.md), MIT, Copyright (c) 2026 Matt Pocock.
