---
name: go-testing
description: Write table-driven Go tests with subtests, fakes, httptest, race detection, fuzzing and benchmarks; use when testing Go packages and services.
category: backend
triggers: [go test, golang testing, table driven tests, httptest, go fuzz, go benchmark, race detector]
agents: [tdd-loop, test-swarm, benchmark-suite]
---
# Go testing

A Go test suite built on the standard `testing` package that is fast, race-free and covers edge cases with tables and fuzzing.

## When to use
- Adding tests to a Go package or HTTP service.
- Hunting data races or flaky concurrent tests.
- Measuring performance changes with benchmarks.

## Steps
1. Keep tests next to code in `_test.go` files. Use package `foo_test` for black-box tests of the public API and package `foo` only when internals need testing.
2. Write table-driven tests with named subtests:
```go
tests := []struct{ name, in string; want int; wantErr bool }{
    {"empty", "", 0, true},
    {"single", "a", 1, false},
}
for _, tt := range tests {
    t.Run(tt.name, func(t *testing.T) {
        got, err := Parse(tt.in)
        if (err != nil) != tt.wantErr { t.Fatalf("err = %v", err) }
        if got != tt.want { t.Errorf("got %d, want %d", got, tt.want) }
    })
}
```
3. Use `t.Helper()` in assertion helpers, `t.Cleanup()` for teardown, `t.TempDir()` for files and `t.Setenv()` for env vars.
4. Mark independent tests `t.Parallel()`; never combine it with `t.Setenv`.
5. Test HTTP handlers with `httptest.NewRecorder()` and `httptest.NewRequest`; test clients against `httptest.NewServer`.
6. Replace dependencies with hand-written fakes behind small interfaces; avoid heavy mocking frameworks unless the team already uses one.
7. Compare structs with `github.com/google/go-cmp/cmp`: `if diff := cmp.Diff(want, got); diff != "" { t.Errorf("(-want +got)\n%s", diff) }`.
8. Run `go test -race -count=1 ./...` in CI. `-count=1` disables the test cache.
9. Add fuzz tests for parsers: `func FuzzParse(f *testing.F)` with `f.Add(seed)` and run `go test -fuzz=FuzzParse -fuzztime=30s`.
10. Benchmarks: `func BenchmarkX(b *testing.B)` using `for b.Loop()` (Go 1.24+) or `for i := 0; i < b.N; i++`; compare runs with `benchstat`.
11. Integration tests against real databases go behind a build tag (`//go:build integration`) or `testing.Short()` check.

## Checks (done when)
- `go test -race ./...` passes repeatedly with `-count=3`.
- Each exported function has at least happy path and error path cases.
- Parsers and decoders have fuzz targets with a seed corpus committed under `testdata/fuzz`.
- `go test -cover` shows coverage on changed packages; gaps are deliberate.
- No test sleeps to wait for goroutines; they synchronize with channels or contexts.

## Pitfalls
- Using `t.Fatal` from a goroutine other than the test goroutine; report with `t.Error` or send errors back.
- Shared mutable fixtures across parallel subtests causing races.
- Relying on map iteration order in assertions; sort first.
- Benchmarks that let the compiler optimize away the work; use the result (or `b.Loop`) so it is kept.
- Hiding slow integration tests in the default run so developers stop running tests.
