---
name: property-based-testing
description: Writes property-based tests that generate many inputs to check invariants such as round trips and idempotence, finding edge cases examples miss.
category: quality
triggers: [property based testing, hypothesis, fast-check, generative testing, invariants, fuzz inputs, quickcheck, edge cases]
agents: [test-swarm, tdd-loop, dsa-coach]
---
# Property-based testing

Core logic is checked against general rules that must hold for all valid inputs, with the framework generating hundreds of cases and shrinking any failure to a minimal example.

## When to use
- Parsers, serializers, encoders and formatters.
- Math, money, date and unit conversions.
- Data structures, sorting, merging, deduplication.
- State machines and anything with clear invariants.
- Example tests keep missing edge cases found in production.

## Steps
1. Pick the library: Hypothesis (Python), fast-check (JavaScript and TypeScript), jqwik (Java), proptest (Rust), `testing/quick` or rapid (Go), QuickCheck (Haskell).
2. Find properties. Useful patterns:
   - Round trip: `decode(encode(x)) == x`.
   - Idempotence: `normalize(normalize(x)) == normalize(x)`.
   - Invariant: sorted output has same length and elements as input, total never negative.
   - Oracle: matches a simple slow reference implementation.
   - Commutativity or order independence where expected.
   - No crash: any valid input returns a result or a typed error, never an unhandled exception.
3. Write generators that match the domain, including edge values (empty, zero, negative, max size, unicode, whitespace):
   ```python
   from hypothesis import given, settings, strategies as st

   @given(st.lists(st.integers()))
   @settings(max_examples=500)
   def test_sort_keeps_elements(xs):
       out = my_sort(xs)
       assert sorted(xs) == out
   ```
   ```ts
   fc.assert(fc.property(fc.string(), (s) => decode(encode(s)) === s), { numRuns: 500 });
   ```
4. Constrain generators instead of filtering heavily. Excessive `assume` or `filter` slows generation and may hide cases.
5. When a failure appears, read the shrunk minimal input. Pin it as a regular example test (`@example(...)` in Hypothesis, or a normal unit test) so it is always checked.
6. Make failures reproducible: record the seed the framework reports, and keep the example database (Hypothesis stores one by default) out of version control or in CI cache as you prefer.
7. Run a moderate number of examples in PR CI (100 to 500) and a larger run nightly.

## Checks (done when)
- Each core function has at least one meaningful property, not just "does not crash".
- Generators cover edge values relevant to the domain.
- Every failure found is pinned as a permanent example test.
- Property tests are deterministic enough to reproduce with the reported seed.
- PR runtime stays within budget, with a deeper scheduled run.

## Pitfalls
- Restating the implementation as the property. Use a simpler oracle or an invariant instead.
- Generators that only produce easy inputs (small ASCII strings, positive numbers).
- Heavy filtering that makes the framework give up or test very few cases.
- Ignoring shrunk failures as "weird input". They are often real production inputs.
- Replacing all example tests. Keep a few readable examples as documentation.
