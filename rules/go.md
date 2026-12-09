# Rules: Go (1.22+)

Load when the task touches Go. Apply on top of the field skill, never instead of it.

- Handle every error explicitly; wrap with `fmt.Errorf("...: %w", err)`. Never discard with `_` unless intentional and noted.
- `context.Context` as the first arg for anything I/O or cancellable; honour cancellation.
- Guard goroutines: known lifecycle, no leaks; use `sync.WaitGroup`/`errgroup`; protect shared state with a mutex or channel.
- `defer` for cleanup (Close, Unlock). Check `defer f.Close()` errors on writes.
- Accept interfaces, return structs. Keep interfaces small and defined by the consumer.
- `go vet` + `staticcheck` + race detector in CI. Table-driven tests.
