---
name: go-idioms
description: Write idiomatic Go with clear errors, small interfaces, safe concurrency and context propagation; use when writing or reviewing Go code.
category: backend
triggers: [go, golang, go idioms, go errors, goroutines, go interfaces, go review, gofmt]
agents: [language-reviewer, code-review-jury]
---
# Idiomatic Go

Go code that is simple, explicit about errors, leak-free with goroutines and easy for any Go developer to read.

## When to use
- Writing a new Go package, service or CLI.
- Reviewing Go code for correctness and style.
- Chasing goroutine leaks, data races or swallowed errors.

## Steps
1. Format and vet on every save and in CI: `gofmt -s`, `go vet ./...`, and `golangci-lint run` with `errcheck`, `staticcheck`, `govet`, `ineffassign`, `revive` enabled.
2. Layout: `cmd/<app>/main.go` for binaries, `internal/` for private packages, package names short and lowercase, no `util` or `common` dumping grounds.
3. Return errors as the last value and handle them immediately. Wrap with context: `return fmt.Errorf("load user %d: %w", id, err)`. Check with `errors.Is` and `errors.As`, never by string.
4. Define sentinel errors (`var ErrNotFound = errors.New("not found")`) or typed errors for callers that branch on them.
5. Accept interfaces, return concrete types. Define small interfaces in the consumer package, next to where they are used.
6. Pass `ctx context.Context` as the first argument of every function that does I/O or may block; respect `ctx.Done()` and never store a context in a struct.
7. Every goroutine needs an owner and an exit path. Use `errgroup.Group` from `golang.org/x/sync/errgroup` with `errgroup.WithContext` for fan-out work.
```go
g, ctx := errgroup.WithContext(ctx)
for _, id := range ids {
    g.Go(func() error { return fetch(ctx, id) })
}
if err := g.Wait(); err != nil { return err }
```
8. Protect shared state with `sync.Mutex` or confine it to one goroutine with channels; do not mix both for the same data.
9. Use `log/slog` for structured logs and `defer` for cleanup (`defer rows.Close()`), checking errors from `Close` on writes.
10. Make the zero value useful; use constructors (`NewServer(cfg)`) only when invariants need them. Use functional options only when there are many optional settings.
11. Use generics for containers and algorithms, not to replace small interfaces.

## Checks (done when)
- `go vet`, `golangci-lint` and `go test -race ./...` pass.
- No ignored errors except where explicitly commented with the reason.
- Every goroutine exits when its context is cancelled.
- Exported identifiers have doc comments starting with the name.
- No package-level mutable state except configuration set once at startup.

## Pitfalls
- Loop variable capture: fixed since Go 1.22 for `for` loops; ensure `go.mod` declares `go 1.22` or later before relying on it.
- Returning a typed nil pointer as an `error` interface, which is non-nil; return a literal `nil`.
- `defer` inside a long loop delaying cleanup until function return; move the body into a function.
- Unbuffered channel sends with no receiver, leaking goroutines; use context-aware selects.
- Using `panic` for normal errors; panic only for programmer bugs during init.
