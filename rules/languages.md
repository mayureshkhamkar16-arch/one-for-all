# Language and stack rules (one file for every language we work in)

Extends `rules/common.md`. Common rules always apply. A section below may tighten a common rule but never loosen it. When the router picks a stack it loads this file plus `common.md`; the reviewer reads only the section that matches the file being reviewed.

Jump to a language: Python, TypeScript, JavaScript, Go, Rust, React, Next.js, Django, SQL, PHP, Laravel, WordPress, Java and Spring, Kotlin, Swift, C, C plus plus, C sharp and .NET, Dart and Flutter, Ruby and Rails, Bash and shell, Elixir and Phoenix, Embedded C (Arduino / ESP32 / STM32). Everything else: follow `common.md` and the closest language section.

---

## Python

- Python 3.11 minimum for new work (3.10 is end of life). 3.9 or older only on legacy that is not being rewritten.
- `uv` for environments and lockfiles. `pip-tools` or `poetry` acceptable. Bare `pip freeze` is not.
- `ruff` and `ruff format` in CI. `mypy --strict` on new modules.
- Type-annotate every public function. `from __future__ import annotations` on every new file until 3.14 is the floor (deferred annotations).
- `pathlib.Path` over `os.path`. `dict`, `list`, `set`, `tuple`. `dataclass(slots=True)` for value objects, `pydantic.BaseModel` at IO boundaries.
- `collections.defaultdict`, `Counter`, `deque`; `heapq` for min-heap; `bisect` for sorted inserts.
- `enumerate`, `zip`, `itertools.pairwise`, `itertools.chain`. Hand-rolled loop counters are a smell.
- Context managers for every file, socket, session: `with open(...)`.
- `asyncio` for IO-bound. Never `time.sleep` in async code; use `await asyncio.sleep`. `asyncio.TaskGroup` for structured concurrency on 3.11 plus.
- Catch specific exceptions. `except Exception:` only at the top boundary with a re-raise. Chain with `raise NewError(...) from e`.
- Perf: `in list` in a hot loop is O(n), use a set; `"".join(parts)` not string concat; compile regex once at module load; lazy log format `log.info("x=%s", x)`.
- `pytest` plus fixtures. `hypothesis` for property tests on pure logic. Coverage greater than or equal to 80 percent on changed files; new modules greater than or equal to 90 percent.

## TypeScript

- TypeScript 7 plus (native compiler). `strict: true`, `noUncheckedIndexedAccess: true`, `exactOptionalPropertyTypes: true`.
- `pnpm` or `npm` with a committed lockfile. No `yarn.lock` plus `package-lock.json` together.
- `eslint` plus `typescript-eslint` plus `prettier`. Lint on every PR. typescript-eslint peers on TypeScript below 6.1 at last check, so check its peer range before moving lint to 7.
- Zod or Valibot at every IO boundary; never trust an `unknown`.
- `satisfies` to keep inference. `as const` for literal unions. `never` to force exhaustive switches.
- No `any`. No `@ts-ignore` without a comment naming the upstream bug.
- Promises: always `await` or `void`; never a dangling promise.
- Dates: Temporal (polyfill where the runtime lacks it) or `date-fns`; avoid raw `Date` arithmetic.
- ESM only on new work; CJS only when a dep forces it.

## JavaScript (vanilla or Node)

- Follow TypeScript rules where the project allows adding JSDoc types; type the exports at least.
- Node 22 LTS minimum (Node 20 is end of life). `node:` prefix on built-in imports.
- No `require` on new work. `import` with ESM.
- `fetch` is built in; drop `node-fetch`.
- Strict equality `===`. `Object.freeze` for config constants.

## Go

- Go 1.26 plus (stay on a supported release). Modules required. `go.sum` committed.
- `gofmt`, `go vet`, `staticcheck`, `golangci-lint` on every PR.
- Errors are values: return them, wrap with `fmt.Errorf("context: %w", err)`. Never `panic` outside `main` and tests.
- `context.Context` is the first parameter on every function that does IO or spawns a goroutine.
- Channels for coordination, not data sharing. `sync.Mutex` for state.
- No goroutine without a known lifetime; every spawn pairs with a `context` cancellation or a `sync.WaitGroup`.
- Table-driven tests. `testing` plus `testify/require` only when asserts get verbose.
- Perf: preallocate slices with `make([]T, 0, n)`; `strings.Builder` not `+=`; buffered IO; pprof before you optimise.

## Rust

- Stable Rust on `latest - 2` minor versions.
- `clippy -- -D warnings` and `cargo fmt` on every PR.
- No `unsafe` without a safety comment and a test. No `.unwrap()` in production code paths; use `?` or `expect` with a message.
- Errors: `thiserror` for libs, `anyhow` for binaries. Convert with `From`.
- Async: `tokio` for most apps, `async-std` only when the codebase already uses it. `tokio::select!` for concurrent branches.
- Perf: borrow before clone, iterators before collect, `Box<[T]>` over `Vec<T>` for immutable data.
- Tests: `cargo test` plus `proptest` for pure logic; `insta` for snapshot output.

## React

- React 19 plus, functional components only. Hooks follow the rules of hooks; ESLint plugin enforced.
- State: local first, then context for cross-cutting, then a store (Zustand, Jotai) only when prop drilling hurts. Redux only on legacy.
- Effects: one concern per effect. Clean up every subscription. Never fetch in an effect; use a loader or a query library.
- Keys on lists are stable ids, never array index on a list that reorders.
- Suspense boundaries at route and data-fetch edges; error boundaries at the same level.
- Styling: Tailwind or CSS Modules; no inline styles beyond dynamic values.
- A11y: `button` for actions, `a` for navigation; label every input; focus ring visible.
- Tests: React Testing Library plus `user-event`. Query by role, name or text; never by test id unless no other handle exists.

## Next.js

- Next 16 plus, App Router. Server Components by default; `use client` only when needed.
- Data fetching in server components with `fetch` or a server function; caching is opt-in, so set `use cache` with `cacheLife`, or `revalidate` and `tags`, explicitly.
- `await cookies()` and `await headers()` (async since Next 15) only in server components and server actions; never in client code. `middleware.ts` is `proxy.ts` since Next 16.
- `next/image` for every bitmap; `next/font` for every webfont. No `<img>` or `<link rel="stylesheet">` for fonts.
- Routing: parallel and intercepting routes for modals that keep URL state.
- Metadata API for every page: title, description, OpenGraph, Twitter, robots.
- Edge runtime only for latency-sensitive routes without Node APIs.
- Deployment: Vercel or self-hosted with a proven cache layer; never leave ISR without a known revalidate path.

## Django

- Django 6.0 plus on new projects, Python 3.12 plus. Django 5.2 LTS is fine on existing projects.
- One app per bounded context; `apps/<name>/` layout; avoid a god `core` app.
- Models: explicit `on_delete`, `related_name`, and `db_index` on every FK you query.
- Migrations: forward-only, reversible where feasible. `RunPython` has a reverse. Never squash in production.
- QuerySets: `select_related` for FK, `prefetch_related` for M2M; audit N plus 1 with `django-debug-toolbar` in dev.
- Views: class-based for CRUD, function-based for one-off endpoints. Never put business logic in views; move to services.
- Forms and serializers (DRF) at every IO boundary.
- Admin: register every model; add `list_select_related` and `search_fields`.
- Security: `SECURE_SSL_REDIRECT`, `CSRF_COOKIE_SECURE`, `SESSION_COOKIE_SECURE`, strict CSP (built in since Django 6.0: `SECURE_CSP`), `X-Frame-Options=DENY`.
- Tests: `pytest-django`, factories via `factory_boy`; one test file per view module.

## SQL

- Lowercase keywords on new code; uppercase in brownfield that already uses it.
- Explicit columns in SELECT, never `SELECT *` outside ad-hoc analysis.
- Every WHERE that filters more than a page's worth has an index.
- `EXPLAIN (ANALYZE, BUFFERS)` on every new query touching a user-sized table.
- Transactions: `BEGIN`, `COMMIT`, `ROLLBACK` explicit. Postgres DDL is transactional; MySQL DDL commits implicitly, so plan MySQL migrations step by step.
- Migrations: separate expand from contract. Add column nullable plus backfill, flip to not null, drop old column in a later release.
- Online DDL: Postgres `CREATE INDEX CONCURRENTLY`, MySQL `pt-online-schema-change` or `gh-ost` for anything over a million rows.
- Never run an unbounded `DELETE` in production: always a `WHERE`, batched (MySQL `LIMIT`, Postgres a keyed subselect). Snapshot first.
- `jsonb` with GIN indexes for flexible schemas; never replace relational with blob.

## PHP

- PHP 8.3 minimum (8.2 reaches end of life in Dec 2026). `composer` for every dep; `composer audit` in CI.
- PSR-12 enforced; `php-cs-fixer` or `pint`. `phpstan --level=max` on new code.
- `declare(strict_types=1);` at the top of every file.
- Readonly properties, enums, constructor property promotion for DTOs.
- Match over switch; named arguments on public APIs that take more than three params.
- `password_hash` with `PASSWORD_ARGON2ID`. `htmlspecialchars` with `ENT_QUOTES` on every echo. PDO prepared statements only. `random_bytes` for secrets.
- CSRF tokens on every state-changing form. `session_regenerate_id(true)` on login and privilege change.
- Tests: PHPUnit or Pest; coverage greater than or equal to 80 percent on changed files.

## Laravel

Extends PHP. Laravel 13 for new projects (needs PHP 8.3 plus).

- Thin controllers: validate, dispatch to an action class, return. Form Requests for validation.
- API Resources (`JsonResource`) for every JSON response. Never return raw models.
- Eloquent: eager load with `with` and `withCount`; chunk large reads; global scopes for tenant and soft deletes.
- Jobs for anything over 200 ms or that calls an external API. `ShouldQueue`, `tries`, `backoff`, `timeout` set. Horizon in production.
- Policies on every model used in routes; never check permissions in the controller.
- `config/` reads `env()` only; `env()` forbidden outside `config/` so `config:cache` works.
- Mass assignment: `$fillable` explicit, never `$guarded = []`.
- Tests: Pest or PHPUnit, `RefreshDatabase`, fake the queue, storage, mail, events.

## WordPress

Extends PHP. WordPress 6.9 plus, PHP 8.3 plus.

- Custom code in a plugin, never in the theme. Child themes only for templates and style.
- `nonce` on every admin form and AJAX endpoint. Capability checks: `current_user_can` not `is_admin`.
- Sanitise input (`sanitize_text_field`, `sanitize_email`, `wp_kses_post`). Escape output (`esc_html`, `esc_attr`, `esc_url`).
- `$wpdb->prepare` on every query. Never interpolate.
- Object cache in production (Redis or Memcached). Transients with user id in the key when user-specific.
- REST: `permission_callback` set, never `__return_true` on write routes; args validated.
- Keep autoloaded options under 800 KB combined (the Site Health warning threshold). Store large blobs in a custom table or object storage.

## Java and Spring

- Java 25 LTS on new work. Spring Boot 4 plus; Jakarta namespace.
- Records for DTOs; no Lombok on new modules. `var` only when the type is obvious.
- Null-hostile: `Optional` for return types only; never for fields or params.
- Spring: constructor injection only, field injection forbidden. `@ConfigurationProperties` records over scattered `@Value`.
- `@Transactional` at the service layer; never on controllers or repositories; never on private methods.
- Controllers return `ResponseEntity<T>` or a DTO; never an entity. Problem Details (RFC 9457) via `@ControllerAdvice`.
- JPA: `@EntityGraph` to avoid N plus 1; Flyway or Liquibase for migrations; never JPA auto-ddl in production.
- Virtual threads (Java 21 plus) for blocking IO: `spring.threads.virtual.enabled=true`. Never pool virtual threads.
- Tests: JUnit 5, AssertJ, Mockito. Slice tests (`@WebMvcTest`, `@DataJpaTest`). Testcontainers for real DBs; no H2 as a Postgres stand-in.

## Kotlin

- Kotlin 2 plus on JVM (2.5 is current); Native and JS only when the team has done it before.
- Explicit API mode on libraries (`-Xexplicit-api=strict`). Public APIs type their return.
- `val` over `var`. Data classes for DTOs; sealed classes or sealed interfaces for state machines.
- Null safety: avoid `!!`. Use `?.`, `let`, `requireNotNull` with a message.
- Coroutines: structured concurrency with `coroutineScope`, `supervisorScope`. Never a free `GlobalScope`.
- Flows for streams of values; cold by default. `stateIn` or `shareIn` only with an explicit scope.
- Ktor or Spring on the server; prefer coroutines-native libraries.
- Compose: hoist state, use `remember` with a key, avoid recomposition traps (`LaunchedEffect` keys explicit).
- Tests: JUnit 5 plus `kotlin.test`; `mockk` over Mockito for Kotlin-friendly syntax.

## Swift

- Swift 6 plus; Swift 6 language mode (strict concurrency) on new code.
- Swift Package Manager first; CocoaPods only on legacy. Xcode version pinned in `.xcode-version`.
- Value types (`struct`, `enum`) for data; `class` only when reference semantics are needed.
- Optionals: no force unwraps outside tests. `guard let` for early exit. Never `try!` outside previews.
- Concurrency: `async`/`await`, actors for isolated state. `@MainActor` on UI code. `Task` has a known lifetime; cancel on view disappear.
- Memory: weak or unowned captures in closures that outlive `self`.
- SwiftUI: small views, extract subviews early. `@State` for local, `@StateObject` for owned, `@ObservedObject` for passed-in. `@Observable` on iOS 17 plus.
- Tests: Swift Testing or XCTest, snapshot tests (`swift-snapshot-testing`). UI tests only for critical paths.

## C

- C17 or C23 on new embedded or systems work. Clang or GCC with `-Wall -Wextra -Wpedantic -Werror`.
- No implicit function declarations. `size_t` for sizes, `ptrdiff_t` for offsets, fixed-width ints (`uint32_t`) over `int`.
- Every `malloc` paired with a `free`, documented ownership. Prefer arena allocators on embedded.
- Bounds-checked copies: `snprintf`, `strlcpy`, never `strcpy` or `strcat`.
- Check every return value that can fail.
- No VLAs (variable length arrays) in portable code; stack bounds matter.
- Build with ASan and UBSan in CI; TSan on multithreaded code.
- Tests: Unity, Ceedling, or CMock. Fuzz critical parsers with libFuzzer or AFL.

## C plus plus

- C plus plus 20 on new work (23 where every toolchain supports it); 17 on legacy. One compiler per target pinned.
- `-Wall -Wextra -Wpedantic -Werror`; `clang-tidy` and `clang-format` on every PR.
- RAII everywhere: no raw `new`/`delete` outside of library internals. `std::unique_ptr`, `std::shared_ptr` only when ownership is actually shared.
- `const` by default; `constexpr` when the compiler can evaluate it.
- Spans and views (`std::span`, `std::string_view`) for non-owning parameters.
- Ranges for transformations. Concepts for template constraints.
- No undefined behaviour: signed overflow, aliasing violations, dangling references. Enable UBSan.
- Threads: `std::jthread` with a stop token; `std::atomic` for simple shared state; `std::mutex` for the rest.
- Tests: GoogleTest or Catch2; benchmark with Google Benchmark.

## C sharp and .NET

- .NET 10 LTS on new work (.NET 8 reaches end of life in Nov 2026). `nullable` enabled on every project.
- `dotnet format` and analysers on every PR. `TreatWarningsAsErrors` true.
- `record` for DTOs; primary constructors since C sharp 12.
- `async`/`await` end to end; never `.Result` or `.Wait()`; `CancellationToken` on every public async method.
- EF Core: `AsNoTracking` on read-only queries; `Include` and `ThenInclude` explicit; avoid client-side evaluation.
- Minimal APIs for small services; MVC when controllers are warranted. Problem Details on errors.
- Config via `IOptions<T>`; secrets via User Secrets in dev and Key Vault or env in production.
- Blazor: Server for data-heavy internal apps, WASM for static-friendly public apps.
- Tests: xUnit plus Shouldly or AwesomeAssertions (FluentAssertions 8 plus needs a paid licence for commercial use); Testcontainers for integration.

## Dart and Flutter

- Dart 3 plus; current stable Flutter.
- Null safety strict; no `late` without a comment.
- State: Riverpod 3 plus or BLoC. `setState` only in the smallest leaf widgets.
- Freezed for data classes; `json_serializable` for IO.
- `const` constructors everywhere they apply; measurable rebuild savings.
- One widget per file over ~150 lines; extract subwidgets early.
- Platform channels wrapped in a Dart-friendly API; errors mapped to domain exceptions.
- Tests: `flutter_test` for widgets, `mocktail` for mocks, golden tests for pixel-stable UI.

## Ruby and Rails

- Ruby 3.4 plus; Rails 8.1 plus.
- Rubocop plus the Rails and Performance cops. Standard formatter acceptable.
- Fat models are a smell past ~200 lines; extract concerns, services, form objects.
- Strong parameters on every controller write action.
- Active Record: `includes` to avoid N plus 1; `pluck` to avoid instantiating rows; `find_each` for large iterations.
- Migrations: `strong_migrations` gem catches the obvious footguns.
- Background jobs via Solid Queue (Rails 8 default) or Sidekiq; one responsibility per job; `sidekiq_options retry: n`.
- Caching: fragment cache in views, Russian-doll cache keys including updated-at.
- Tests: RSpec or Minitest; FactoryBot; VCR for third-party HTTP.

## Bash and shell

- `#!/usr/bin/env bash` and `set -euo pipefail` at the top of every script.
- `IFS=$'\n\t'` for safer word splitting.
- Quote every expansion: `"$var"`, `"${array[@]}"`. Never `[ $var = foo ]`; use `[[ $var == foo ]]`.
- Trap EXIT for cleanup of temp files; `mktemp -d` for temp dirs.
- `command -v tool >/dev/null || { echo "need tool" >&2; exit 2; }` at the start.
- `shellcheck` on every script in CI; fix every finding.
- No subshells on the hot path when a builtin works.
- POSIX `/bin/sh` only when portability matters; otherwise bash is fine.
- Long scripts above 200 lines: rewrite in Python.

## Elixir and Phoenix

- Elixir 1.19 plus; Erlang/OTP 28 plus; Phoenix 1.8 plus.
- `mix format`, `credo --strict`, `dialyzer` on every PR.
- Let it crash: supervise everything; recovery is the supervisor's job.
- GenServers hold state; pure modules hold logic. Never a GenServer for pure functions.
- Ecto: `preload` to avoid N plus 1; multi-step changes via `Ecto.Multi`.
- LiveView: assigns small, streams for large or growing lists (not temp assigns).
- Telemetry on every public function on the critical path.
- Tests: ExUnit; `async: true` where safe; property tests with StreamData.

## Embedded C (Arduino, ESP32, STM32)

Extends C. Low RAM, real hardware, timing matters.

- Pin the toolchain: PlatformIO or the vendor SDK version; commit the config.
- Watchdog enabled on production firmware; feed it from the main loop; never from an ISR.
- ISRs: short, no `delay`, no `printf`, no `malloc`. Use flags or ring buffers.
- No dynamic allocation after setup; static or stack. If you must, use a pool allocator with known bounds.
- `volatile` on every variable shared between ISR and main.
- Debounce every button in software (20 to 50 ms) or hardware (RC plus Schmitt).
- Sleep aggressively on battery-powered targets; measure actual draw before claiming battery life.
- Flash wear: never write to flash in a tight loop; use the EEPROM emulation library or external FRAM.
- OTA: signed firmware only; rollback slot kept on device.
- Calibration on real hardware is non-negotiable; sensor datasheets lie about the typical.
- Logging over UART in dev, over the fleet manager in production; never expose a raw console on a shipped device.
- Tests: host-side unit tests for pure logic with `ceedling`; hardware-in-the-loop for drivers; never ship without a serial-only smoke test.
