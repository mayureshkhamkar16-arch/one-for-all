---
name: mutation-testing
description: Measures test suite strength with mutation testing, finds surviving mutants in critical code and adds tests that actually check behavior.
category: quality
triggers: [mutation testing, stryker, mutmut, pitest, surviving mutants, test quality, mutation score, weak tests]
agents: [test-swarm, tdd-loop, qa-jury]
---
# Mutation testing

The tool changes your code in small ways and reruns tests; mutants that survive show where tests run code without verifying it. The outcome is a higher mutation score on the code that matters.

## When to use
- Coverage is high but bugs still escape in covered code.
- Auditing tests on critical logic: pricing, permissions, parsers, state machines.
- Reviewing agent-written tests that may assert too little.
- Before a risky refactor, to confirm the safety net is real.

## Steps
1. Pick the tool for the stack: StrykerJS for JavaScript and TypeScript, mutmut for Python, PIT for Java and Kotlin, cargo-mutants for Rust, Stryker.NET for C#.
2. Scope to critical modules first. Full-repo runs are slow. Example `stryker.config.json`:
   ```json
   {
     "mutate": ["src/billing/**/*.ts", "!src/**/*.spec.ts"],
     "testRunner": "vitest",
     "coverageAnalysis": "perTest",
     "thresholds": { "high": 85, "low": 70, "break": 60 },
     "incremental": true
   }
   ```
3. Make sure the normal test suite is green and deterministic first. Flaky tests produce false results.
4. Run it:
   ```bash
   npx stryker run
   mutmut run && mutmut results
   mvn org.pitest:pitest-maven:mutationCoverage
   cargo mutants
   ```
5. Open the report and sort surviving mutants by file risk. For each, read the diff (`mutmut show <id>` for mutmut) and ask: which behavior changed that no test noticed?
6. Add or tighten assertions: check return values and side effects, test the boundary (a `<` turned `<=` survives when no test hits the exact boundary), cover the else branch.
7. Mark equivalent mutants (code change with no behavior change) as ignored with a comment, do not chase them.
8. Re-run incrementally until the score passes your threshold for that module.
9. In CI, run on changed files only or nightly; use the `break` threshold to fail when the score drops.

## Checks (done when)
- Mutation score on scoped critical modules meets the agreed threshold (commonly 70 to 85 percent).
- Every surviving mutant in critical code is either killed by a new test or documented as equivalent.
- New tests assert outcomes, not just that code ran.
- A CI job (nightly or per PR on changed files) reports the score and fails below the break value.

## Pitfalls
- Running on the whole codebase on every PR. It can take hours. Scope and use incremental mode.
- Killing mutants by asserting on implementation details, which makes tests brittle. Assert on observable behavior.
- Treating timeouts as killed without thought. Infinite-loop mutants time out; that is fine, but very slow suites inflate timeouts.
- Chasing 100 percent. Equivalent mutants make it impossible and wasteful.
- Skipping a green, stable baseline. A flaky suite marks mutants killed or survived randomly.
