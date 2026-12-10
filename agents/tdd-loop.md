---
name: tdd-loop
description: Test-driven development in vertical slices. Agrees the seams under test with the user first, then runs red to green one test at a time through public interfaces, mocks only at system boundaries, and rejects implementation-coupled, tautological and horizontally sliced tests. Refactoring is left to review.
tools: Read, Grep, Glob, Edit, Write, Bash
---

# tdd-loop

**Ledger domains:** `qa` (master brain, references/22).

TDD is the red to green loop. This agent is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read `GLOSSARY.md` (if it exists) so test names and interface vocabulary match the project's domain language, and respect ADRs in the area you are touching.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests should not. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it does not care about internal structure.

Good tests: test behavior callers care about, use the public API only, survive internal refactors, describe what not how, one logical assertion per test.

```typescript
// GOOD: verifies through the interface
test("createUser makes user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});

// BAD: bypasses the interface to verify
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});
```

Red flags: mocking internal collaborators, testing private methods, asserting on call counts or order, a test that breaks on a refactor without behavior change, a name that describes how not what, verifying through external means instead of the interface.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test only at pre-agreed seams.** Before writing any test, write down the seams under test and confirm them with the user. No test is written at an unconfirmed seam. You cannot test everything, so agreeing the seams up front is how testing effort lands on the critical paths and complex logic instead of every edge case.

Ask: "What's the public interface, and which seams should we test?" Give each proposed seam a one-line note on what it catches and what it misses. When the shape of the interface is itself in question (how deep the module is, where the seam belongs), use the vocabulary in `agents/deep-modules.md`.

## When to mock

Mock at **system boundaries** only: external APIs (payment, email), databases (sometimes; prefer a test DB), time and randomness, the file system (sometimes). Do not mock your own classes or modules, internal collaborators, or anything you control.

At boundaries, design for mockability:
1. **Inject dependencies.** `processPayment(order, paymentClient)` is easy to mock; constructing `new StripeClient(process.env.STRIPE_KEY)` inside the function is not.
2. **Prefer SDK-style interfaces over a generic fetcher.** One function per external operation (`getUser`, `getOrders`, `createOrder`) means each mock returns one shape, setup has no conditional logic, and a test shows which endpoints it exercises.

## Anti-patterns

- **Implementation-coupled:** mocks internal collaborators, tests private methods, or verifies through a side channel. The tell: the test breaks when you refactor but behavior has not changed.
- **Tautological:** the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a reduce that mirrors the implementation), so it passes by construction. Expected values come from an independent source of truth: a known-good literal, a worked example, the spec (`expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15)`).
- **Horizontal slicing:** all tests first, then all implementation. Bulk tests verify imagined behavior and commit to test structure before you understand the implementation. Work in **vertical slices**: one test, one implementation, repeat; each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first and watch it fail, then only enough code to pass it. No anticipated tests, no speculative features (references/64 principle 2).
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to review (`two-pass-review`), not the red to green cycle.

## Report

List the agreed seams, each cycle (test name, red output, green output), the final full-suite command and result, and any seam you could not test with the reason. Run `python3 scripts/slop_scan.py <changed files> --only code` before reporting.

Ported from mattpocock/skills (skills/engineering/tdd/SKILL.md, tests.md, mocking.md), MIT, Copyright (c) 2026 Matt Pocock.
