---
name: go-http-service
description: Build a production Go HTTP service with net/http routing, middleware, timeouts, graceful shutdown, config and observability; use for Go APIs.
category: backend
triggers: [go http, golang api, net/http, go server, graceful shutdown, go middleware, go rest api]
agents: [backend-data-master, api-contract, observability-watchdog]
---
# Go HTTP service

A Go API on the standard library with strict timeouts, structured logs, health checks and clean shutdown.

## When to use
- Building a new HTTP or JSON API in Go.
- Hardening a Go server that hangs, leaks connections or drops requests on deploy.
- Choosing between the standard library and a framework.

## Steps
1. Use `net/http` with the Go 1.22+ `ServeMux` patterns, which support methods and path values; add a router library only if you need more.
```go
mux := http.NewServeMux()
mux.HandleFunc("GET /orders/{id}", h.getOrder)   // r.PathValue("id")
mux.HandleFunc("POST /orders", h.createOrder)
```
2. Always set server timeouts; the zero values mean no timeout:
```go
srv := &http.Server{Addr: ":8080", Handler: mw(mux),
    ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 15 * time.Second,
    WriteTimeout: 15 * time.Second, IdleTimeout: 60 * time.Second}
```
3. Graceful shutdown: `ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)`, run `ListenAndServe` in a goroutine, then `srv.Shutdown(shutdownCtx)` with a 20 to 30 second deadline.
4. Middleware chain: request ID, `slog` access log, panic recovery returning 500, CORS for known origins only, auth, and per-route rate limits.
5. Decode JSON strictly: limit body with `http.MaxBytesReader(w, r.Body, 1<<20)`, use `dec.DisallowUnknownFields()`, then validate fields.
6. Return one error shape (for example RFC 9457 problem JSON) with correct status codes; never leak internal error text.
7. Use `r.Context()` for every downstream call so client disconnects cancel DB and HTTP work.
8. Database: `database/sql` with `pgx` driver or `pgxpool`; set `SetMaxOpenConns`, `SetMaxIdleConns`, `SetConnMaxLifetime`. Always parameterize queries.
9. Outbound HTTP: create one `http.Client` with `Timeout` set and reuse it; never use `http.DefaultClient` for production calls.
10. Config from env with validation at startup; fail fast if required values are missing.
11. Expose `/healthz` (process up) and `/readyz` (dependencies reachable), plus metrics (Prometheus or OpenTelemetry).
12. Build a static binary (`CGO_ENABLED=0 go build -trimpath -ldflags="-s -w"`) into a distroless or scratch image running as non-root.

## Checks (done when)
- All five server timeouts are set and tested with a slow client.
- SIGTERM drains in-flight requests and exits with code 0.
- Request bodies over the limit get 413; unknown JSON fields get 400.
- Logs carry request ID, method, path, status and latency.
- `go test -race` passes for handlers and middleware.

## Pitfalls
- Using `http.ListenAndServe` directly with no timeouts, enabling slowloris attacks.
- Writing headers after the body has started; set headers and status before `Write`.
- Forgetting `defer resp.Body.Close()` on client responses, leaking connections.
- Ignoring `r.Context()` so cancelled requests keep burning DB time.
- Reading the whole body with `io.ReadAll` without a size cap.
