---
name: fsharp-testing
description: Test F# code with Expecto or xUnit, Unquote assertions, FsCheck property tests and integration tests for Giraffe or ASP.NET; use for F# projects.
category: backend
triggers: [f# tests, fsharp testing, expecto, fscheck, unquote, property based testing f#, giraffe tests]
agents: [tdd-loop, test-swarm]
---
# F# testing

F# tests that lean on pure functions and properties, read like specifications and cover the HTTP layer with real hosts.

## When to use
- Adding tests to F# libraries or services.
- Introducing property-based testing for domain logic.
- Testing F# web apps on Giraffe, Saturn, Falco or plain ASP.NET Core.

## Steps
1. Choose a runner: Expecto (tests as values, runs as a console app or via `dotnet test` with its adapter) or xUnit (familiar, works with `dotnet test`). Create with `dotnet new` templates and reference the project under test.
2. Keep domain logic pure so most tests need no setup: functions from input to output, effects at the edges.
3. Expecto example:
```fsharp
let tests =
  testList "pricing" [
    test "sums line totals" {
      Expect.equal (total [100L; 250L]) 350L "total"
    }
    testProperty "total is never negative" <| fun (xs: uint32 list) ->
      total (xs |> List.map int64) >= 0L
  ]
```
4. With xUnit, write `[<Fact>]` functions in modules and use Unquote for readable failures: `test <@ total [100L; 250L] = 350L @>`.
5. Property tests with FsCheck: state invariants (roundtrip, idempotence, ordering). Write custom generators (`Arb` registrations) for domain types with constraints.
6. Model results with `Result<'T, 'Error>` and assert on the error case: `Expect.isError (parse "") "empty input fails"`.
7. Test discriminated unions exhaustively by pattern matching in tests and keeping compiler warnings for incomplete matches as errors.
8. HTTP integration tests: host the app with `WebApplicationFactory` or `TestServer` and call it with `HttpClient`; assert status and JSON body.
9. Use Testcontainers for .NET for real database tests; keep them in a separate test project or category.
10. Run `dotnet test` in CI and publish results; for Expecto console runners, pass `--summary` and fail the build on a non-zero exit code.

## Checks (done when)
- Core domain functions have both example tests and at least one property test.
- Error paths of `Result`-returning functions are tested.
- Incomplete pattern match warnings are treated as errors.
- HTTP endpoints have integration tests through an in-memory host.
- Suite runs green in CI with published results.

## Pitfalls
- Property tests with generators that rarely hit edge cases; add shrinking-friendly custom generators.
- Testing private functions by making everything public; test through module signatures.
- Mixing mutable test state across Expecto tests that run in parallel by default; use `testSequenced` when needed.
- Float equality in assertions; use tolerance helpers such as `Expect.floatClose`.
- Ignoring compiler warnings in test projects, hiding incomplete matches.
