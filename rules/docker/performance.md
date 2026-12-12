# Docker: performance
Load with rules/docker.md when the task touches performance.

## Do
- Enable BuildKit (the default in Docker 23 and later) and use `docker buildx build`.
- Use cache mounts for package managers: `RUN --mount=type=cache,target=/root/.npm npm ci`, `--mount=type=cache,target=/root/.cache/pip`, `--mount=type=cache,target=/go/pkg/mod`.
- Share build cache in CI with `--cache-from type=gha --cache-to type=gha,mode=max` or a registry cache (`type=registry,ref=...`).
- Order instructions so source edits only invalidate the last layers.
- Keep the final image small: slim or distroless base, multi-stage, and remove package lists with `rm -rf /var/lib/apt/lists/*` in the same `RUN`.
- Use `apt-get install --no-install-recommends` and `pip install --no-cache-dir` where no cache mount is used.
- Measure size with `docker image ls` and layers with `dive`; target under 200 MB for typical app images.
- Keep the build context small with `.dockerignore`; check the "transferring context" size in build output.
- Build multi-arch images with `docker buildx build --platform linux/amd64,linux/arm64` only when you deploy to both.
- Set container limits (`--memory`, `--cpus`) and tune runtimes to them, for example `-XX:MaxRAMPercentage=75` for the JVM or `GOMAXPROCS` for Go.
- Add a `HEALTHCHECK` with sensible `--interval` and `--timeout` so orchestrators route traffic only to ready containers.
- Use bind mounts or `docker compose watch` for local development instead of rebuilding images on every edit.

## Avoid
- `COPY . .` before installing dependencies. Every code edit then reinstalls all packages.
- Installing build tools in the runtime image. Build in one stage and copy only artifacts.
- One image per environment built from scratch. Build once and configure with environment variables.
- Volume mounts of `node_modules` from macOS hosts in development. Keep dependencies in a named volume.

## Check
- `docker buildx build --progress=plain .` shows cache hits on dependency layers after a source-only change.
- `dive myapp:tag` reports image efficiency above 95 percent and no large wasted files.
- `docker stats` under load shows memory below the configured limit with no OOM kills.
