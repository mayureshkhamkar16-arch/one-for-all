# Go: security
Load with rules/go.md when the task touches security.

## Do
- Use placeholders with `database/sql`: `db.QueryContext(ctx, "SELECT ... WHERE id = $1", id)`; never `fmt.Sprintf` into SQL.
- Render HTML with `html/template`, which escapes by context; never `text/template` for web output.
- Set server timeouts: `http.Server{ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 10 * time.Second, WriteTimeout: 30 * time.Second, IdleTimeout: 120 * time.Second}`.
- Cap request bodies with `http.MaxBytesReader(w, r.Body, 1<<20)` before decoding.
- Decode JSON strictly: `dec := json.NewDecoder(r.Body); dec.DisallowUnknownFields()` and validate fields after decode.
- Use `crypto/rand` (`rand.Read` or `rand.Text` in Go 1.24) for tokens; never `math/rand`.
- Compare secrets with `subtle.ConstantTimeCompare` and hash passwords with `golang.org/x/crypto/bcrypt` or `argon2`.
- Set a minimum TLS version on clients and servers: `tls.Config{MinVersion: tls.VersionTLS12}`.
- Give every outbound `http.Client` a `Timeout`; never use `http.DefaultClient` for external calls.
- Join user paths safely: use `os.Root` (Go 1.24) or `filepath.Clean` plus a prefix check against the base dir.
- Run commands with `exec.CommandContext(ctx, "git", "clone", "--", url)` with separate args; never `sh -c` with user input.
- Read secrets from the environment or a secret manager; keep them out of logs with a redacting `slog` handler or a `LogValue()` method.

## Avoid
- `InsecureSkipVerify: true` outside tests. Fix the CA bundle instead.
- `http.ListenAndServe` with the zero-value server in production. It has no timeouts; build an `http.Server`.
- Unbounded `io.ReadAll(r.Body)`. Wrap it in `io.LimitReader` or `MaxBytesReader`.
- Exposing `net/http/pprof` on the public listener. Serve it on a separate localhost or admin port.
- `unsafe` and `reflect` tricks in request handling. Keep them out of code that sees untrusted input.

## Check
- `govulncheck ./...` reports no reachable vulnerabilities.
- `gosec ./...` (or `golangci-lint run` with `gosec` enabled) reports no high findings.
- `go test -race ./...` passes, so no data races leak state across requests.
