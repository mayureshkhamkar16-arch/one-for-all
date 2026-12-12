# Go: patterns
Load with rules/go.md when the task touches patterns.

## Do
- Pass `context.Context` as the first parameter of every function that does IO or may block.
- Wrap errors with context: `fmt.Errorf("load user %d: %w", id, err)`, and test them with `errors.Is` and `errors.As`.
- Define sentinel errors (`var ErrNotFound = errors.New("not found")`) or typed errors for conditions callers handle.
- Accept interfaces, return concrete types; define interfaces in the consuming package and keep them to one or two methods.
- Use constructor functions (`NewServer(cfg Config) (*Server, error)`) and validate config there.
- Make the zero value useful where possible (`sync.Mutex`, `bytes.Buffer` style).
- Use functional options only when a constructor has many optional settings; otherwise a `Config` struct.
- Start goroutines with a clear owner and stop path; use `errgroup.WithContext` to run and cancel groups.
- Close resources with `defer f.Close()` right after a successful open, and check the close error on writes.
- Use `log/slog` for structured logging with key-value attributes.
- Lay out code as `cmd/<app>/main.go` for binaries and `internal/` for packages that must not be imported from outside.
- Keep packages named for what they provide (`billing`, `storage`), not `util` or `common`.

## Avoid
- `panic` for expected errors. Return an `error`; panic only for programmer bugs.
- Goroutines without cancellation. Every goroutine must exit when its context is done.
- Ignoring errors with `_`. Handle or wrap them; if truly ignorable, comment why.
- Package-level mutable globals for config or clients. Pass dependencies into constructors.
- Embedding a `context.Context` in a struct. Pass it per call.
- Huge interfaces declared next to their single implementation. Let consumers declare what they need.

## Check
- `go vet ./...` and `staticcheck ./...` are clean.
- `golangci-lint run` passes with `errcheck`, `errorlint` and `contextcheck` enabled.
- `gofmt -l .` prints nothing.
