# Go: performance
Load with rules/go.md when the task touches performance.

## Do
- Measure first with benchmarks and `-benchmem`; compare runs with `benchstat old.txt new.txt`.
- Profile real workloads with `pprof`: `go test -cpuprofile cpu.out -memprofile mem.out` or `net/http/pprof` on an admin port.
- Pre-size slices and maps when the size is known: `make([]T, 0, n)` and `make(map[K]V, n)`.
- Build strings with `strings.Builder` (call `Grow` when the size is known), not `+=` in loops.
- Reuse buffers for hot paths with `sync.Pool`, and reset them before putting them back.
- Check escape analysis with `go build -gcflags=-m` and keep hot values on the stack.
- Use buffered IO: `bufio.NewReader`, `bufio.NewWriter` (and `Flush`), and `bufio.Scanner` with a larger `Buffer` for long lines.
- Stream large JSON with `json.NewDecoder` and `json.NewEncoder` instead of loading whole bodies.
- Tune `database/sql` pools: `SetMaxOpenConns`, `SetMaxIdleConns`, `SetConnMaxLifetime`.
- Reuse one `http.Client` with a tuned `Transport` (`MaxIdleConnsPerHost`) and always drain and close response bodies.
- Bound concurrency with a worker pool or `errgroup.Group.SetLimit(n)`.
- Set `GOMEMLIMIT` in containers to keep the GC within the memory limit, and use profile-guided optimization with `default.pgo` for hot services.

## Avoid
- Spawning a goroutine per item for unbounded input. Use a bounded pool.
- `defer` inside long loops holding resources until the function returns. Close per iteration or move the body to a function.
- Converting between `[]byte` and `string` repeatedly in hot code. Keep one form.
- Using `reflect` or `fmt.Sprintf` in hot paths. Use typed code and `strconv`.
- Holding a mutex during IO. Copy what you need, unlock, then do the IO.

## Check
- `go test -bench=. -benchmem -count=10 ./... > new.txt` then `benchstat old.txt new.txt` shows a significant improvement.
- `go tool pprof -top cpu.out` shows the hot function dropped.
- `go test -race ./...` still passes after concurrency changes.
