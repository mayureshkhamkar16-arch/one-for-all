# Go: testing
Load with rules/go.md when the task touches testing.

## Do
- Write table-driven tests with named cases and `t.Run(tc.name, func(t *testing.T) { ... })`.
- Mark helpers with `t.Helper()` so failures report the caller's line.
- Call `t.Parallel()` in independent tests and subtests to surface shared state bugs.
- Use `t.TempDir()`, `t.Setenv()` and `t.Cleanup()` instead of manual setup and teardown.
- Use `t.Context()` (Go 1.24) or `context.WithTimeout` so tests cannot hang forever.
- Test HTTP handlers with `httptest.NewRecorder()` and `httptest.NewRequest`, and clients with `httptest.NewServer`.
- Compare structs with `github.com/google/go-cmp/cmp.Diff(want, got)` and print the diff on failure.
- Depend on small interfaces defined by the consumer so tests can pass hand-written fakes.
- Put integration tests behind a build tag (`//go:build integration`) or `testing.Short()` checks, and run real databases with testcontainers-go.
- Write fuzz tests for parsers and decoders: `func FuzzParse(f *testing.F)` with `f.Add(seed)`.
- Write benchmarks as `func BenchmarkX(b *testing.B)` using `for b.Loop()` (Go 1.24) or `for i := 0; i < b.N; i++`.
- Keep golden files under `testdata/` and regenerate them with an `-update` flag defined in the test package.

## Avoid
- `time.Sleep` to wait for goroutines. Use channels, `sync.WaitGroup`, or `testing/synctest` (Go 1.25) for time-dependent code.
- Mocking frameworks for everything. A small fake struct is clearer for most interfaces.
- Tests that depend on map iteration order. Sort results or compare with `cmp` options.
- Global state changed by tests without restore. Use `t.Cleanup` to reset it.
- Ignoring returned errors in tests. Check them with `if err != nil { t.Fatal(err) }`.

## Check
- `go test -race -count=1 ./...` passes.
- `go test -coverprofile=cover.out ./... && go tool cover -func=cover.out` shows changed packages covered.
- `go test -fuzz=FuzzParse -fuzztime=30s ./parser` finds no crashes.
