# C#: patterns
Load with rules/csharp.md when the task touches patterns.

## Do
- Turn on `<Nullable>enable</Nullable>` and treat nullable warnings as errors; express optional values with `T?`.
- Use `record` or `record struct` for immutable data and DTOs, with `init` setters or positional parameters.
- Register services with the built-in container: `AddScoped`, `AddSingleton`, `AddTransient`, and inject through constructors (primary constructors in C# 12).
- Bind settings with the options pattern: `services.AddOptions<SmtpOptions>().BindConfiguration("Smtp").ValidateDataAnnotations().ValidateOnStart()`.
- Pass `CancellationToken` through every async method and accept it as the last parameter.
- Use `async`/`await` all the way; return `Task` or `ValueTask`, never `async void` outside event handlers.
- Use pattern matching and switch expressions for branching on type or shape: `shape switch { Circle c => ..., _ => throw ... }`.
- Create `HttpClient` through `IHttpClientFactory` (typed clients via `AddHttpClient<T>()`).
- Use `ILogger<T>` with message templates: `logger.LogInformation("Order {OrderId} paid", id)`.
- Keep controllers thin; put logic in services or MediatR-style handlers that are easy to unit test.
- Throw specific exceptions and map them to `ProblemDetails` in one exception handler (`app.UseExceptionHandler`, or `IExceptionHandler` in .NET 8).
- Enable `<ImplicitUsings>` and file-scoped namespaces to cut noise.

## Avoid
- `new HttpClient()` per call. It exhausts sockets; use `IHttpClientFactory`.
- Service locator calls such as `provider.GetService<T>()` inside business code. Inject the dependency.
- Injecting a scoped service into a singleton. It captures one scope forever; use `IServiceScopeFactory` when you must.
- Catching `Exception` and swallowing it. Catch specific types or rethrow with `throw;`.
- String interpolation in log calls (`$"Order {id}"`). It defeats structured logging; use templates.

## Check
- `dotnet build -warnaserror` passes with nullable and analyzer warnings on.
- `dotnet format --verify-no-changes` exits 0.
- Start the host with `ValidateOnBuild = true` and `ValidateScopes = true` in `UseDefaultServiceProvider` so lifetime mistakes fail at startup.
