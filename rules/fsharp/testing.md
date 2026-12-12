# F#: testing
Load with rules/fsharp.md when the task touches testing.

## Do
- Use Expecto (`testList`, `testCase`, `Expect.equal actual expected "message"`) or xUnit with Unquote (`test <@ result = 3 @>`).
- Test pure functions directly; most domain code needs no mocks.
- Replace dependencies by passing stub functions or a record of functions.
- Write FsCheck properties (`testProperty` in Expecto, `Prop.forAll`) for parsers and invariants.
- Assert on `Result` values (`Error (InvalidEmail _)`) instead of expecting exceptions.
- Test ASP.NET Core apps in-process with `WebApplicationFactory`.
- Run database tests against real engines with Testcontainers.
- Inject `TimeProvider` and use `FakeTimeProvider` in tests.
- Snapshot complex output with Verify.
- Write async tests with `task { }` and await everything.
- Collect coverage with coverlet.

## Avoid
- Mocking frameworks for F# functions. Pass a function.
- Shared mutable state in test modules.
- `Async.RunSynchronously` inside contexts with a synchronisation context.
- Using exceptions to signal expected domain errors in tests or code.

## Check
- `dotnet test --collect:"XPlat Code Coverage"`
- `dotnet run --project tests/UnitTests -- --summary` for Expecto projects.
- `dotnet fantomas --check .`
