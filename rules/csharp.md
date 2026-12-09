# Rules: C# / .NET (8+)

Load when the task touches C# / .NET. Apply on top of the field skill, never instead of it.

- Nullable reference types on; treat warnings as errors. `record` for immutable data; pattern matching over type checks.
- `async`/`await` end to end; never `.Result`/`.Wait()` (deadlocks). `CancellationToken` through the call chain.
- `using`/`await using` for `IDisposable`. Dependency injection via the built-in container; no service locator.
- EF Core: parameterised, no `SELECT *` projections you do not need, watch N+1 with `Include`.
- Validate input at the API boundary; return ProblemDetails for errors.
