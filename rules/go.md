# Go rules

Extends `rules/common.md`.

## Version

- Go 1.22 minimum for new work. Prefer the latest stable within one minor of release.

## Tools

- `go vet` and `staticcheck` on every CI run.
- `gofumpt` for formatting (stricter than `gofmt`).
- `golangci-lint run` as the umbrella; enable `errcheck`, `gocritic`, `govet`, `revive`, `staticcheck`, `unparam`.

## Style

- Package names lowercase, short, no underscores.
- Exported identifiers have doc comments starting with the identifier name.
- Early return over nested branches. `if err != nil { return ...err }` at every step.
- Prefer value receivers for small structs, pointer receivers for anything larger than 128 bytes or with a mutex.

## Errors

- `errors.Is` and `errors.As`, never string matching on `err.Error()`.
- Wrap with `fmt.Errorf("context: %w", err)`.
- Define sentinel errors at package scope (`ErrNotFound`).
- Panic only in `init` and in truly unrecoverable states.

## Concurrency

- `context.Context` is the first parameter on anything that does IO or can block.
- Never store a `Context` in a struct; pass it through.
- Channels for ownership transfer; `sync.Mutex` for state protection.
- `errgroup.Group` for fan-out with cancellation. Use `WithContext`.
- `sync.Pool` only after measuring.

## Dependencies

- `go mod tidy` on every PR; lockfile committed.
- `govulncheck ./...` runs on every CI build.
- Vendored dependencies only when the build runs offline.

## Perf pitfalls

- Slices: `append` may reallocate; pre-allocate with `make([]T, 0, cap)` when size is known.
- `for range map` has random order; sort keys when you need determinism.
- `defer` in a hot loop is expensive; hoist.
- Reflection is slow; avoid in hot paths.
- Logging strings with `fmt.Sprintf` ahead of a level check; use the logger's lazy format.

## Tests

- `testing` + `testify/require` for assertions.
- Table-driven tests for anything with multiple cases.
- `t.Parallel()` wherever possible.
- `go test -race ./...` on CI; data races fail the build.
