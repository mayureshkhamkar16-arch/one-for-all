# C#: security
Load with rules/csharp.md when the task touches security.

## Do
- Query with parameters only: EF Core LINQ, `FromSql($"... {id}")` (interpolation is parameterized), or `SqlParameter` with ADO.NET.
- Validate every request model with data annotations or FluentValidation and keep `[ApiController]` so invalid models return 400 automatically.
- Hash passwords with ASP.NET Core Identity `PasswordHasher<TUser>` (PBKDF2) or Argon2; never a bare SHA-256.
- Keep secrets out of `appsettings.json`: use `dotnet user-secrets` locally and Azure Key Vault or environment variables in production.
- Require auth by default: `builder.Services.AddAuthorization(o => o.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())` and opt out with `[AllowAnonymous]`.
- Authorize on resources, not only routes: check ownership with `IAuthorizationService.AuthorizeAsync(User, resource, policy)`.
- Turn on `app.UseHsts()` and `app.UseHttpsRedirection()` in production, and set cookies with `Secure`, `HttpOnly` and `SameSite=Lax` or `Strict`.
- Keep antiforgery on for cookie-auth forms: `[ValidateAntiForgeryToken]` or `AddControllersWithViews(o => o.Filters.Add(new AutoValidateAntiforgeryTokenAttribute()))`.
- Use `RandomNumberGenerator.GetBytes(32)` for tokens and `CryptographicOperations.FixedTimeEquals` to compare them.
- Use `System.Text.Json` and never enable `TypeNameHandling` other than `None` with Newtonsoft.Json.
- Rate limit public endpoints with `builder.Services.AddRateLimiter(...)` and `app.UseRateLimiter()` (.NET 7 or later).
- Return `ProblemDetails` without stack traces; `app.UseDeveloperExceptionPage()` only when `env.IsDevelopment()`.

## Avoid
- `BinaryFormatter`. It is obsolete and removed in .NET 9; use `System.Text.Json` with known types.
- String-built SQL such as `FromSqlRaw("... WHERE name = '" + name + "'")`. Use `FromSql` with interpolation or parameters.
- `Path.Combine(root, userInput)` without checking. Resolve with `Path.GetFullPath` and verify it still starts with `root`.
- Logging tokens, passwords or full request bodies. Log ids and redact sensitive fields.
- `AllowAnyOrigin()` together with credentials in CORS. List exact origins with `WithOrigins(...)`.
- `MD5` or `SHA1` for anything security related. Use `SHA256` for integrity and `HMACSHA256` for signatures.

## Check
- `dotnet list package --vulnerable --include-transitive` reports no known vulnerable packages.
- Build with `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>` and `<AnalysisMode>All</AnalysisMode>` so CA security rules (CA2100, CA5350, CA5351) fail the build.
- Call a protected endpoint without a token and with another user's token; both must return 401 or 403.
