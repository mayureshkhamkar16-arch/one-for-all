# Docker: patterns
Load with rules/docker.md when the task touches patterns.

## Do
- Use multi-stage builds with named stages: `FROM golang:1.23 AS build` then `FROM gcr.io/distroless/static AS runtime`.
- Order layers from least to most frequently changed: base, system packages, lockfile, dependency install, then source.
- Copy lockfiles first and install before copying source: `COPY package.json package-lock.json ./` then `RUN npm ci`.
- Use exec form for `CMD` and `ENTRYPOINT`: `CMD ["node", "server.js"]`, so the process is PID 1 and receives signals.
- Add an init when the app spawns children: `docker run --init` or `tini` as `ENTRYPOINT`.
- Run one process per container and connect services with Compose networks.
- Configure through environment variables with safe defaults, and document them with `ENV` only for non-secret values.
- Log to stdout and stderr; let the runtime collect logs.
- Declare `EXPOSE`, `WORKDIR` and `HEALTHCHECK` explicitly.
- Use `LABEL org.opencontainers.image.source=...` and `org.opencontainers.image.revision=...` for traceability.
- Use Compose `profiles` for optional services and `depends_on` with `condition: service_healthy`.
- Tag images with the git commit SHA and a semver tag; never deploy a mutable tag alone.
- Keep the build context small with `.dockerignore` and a dedicated build directory.

## Avoid
- Shell form `CMD npm start`. It wraps the process in `/bin/sh` and signals are not forwarded.
- `apt-get update` in one `RUN` and `apt-get install` in another. Combine them so the cache is never stale.
- Storing data inside the container filesystem. Use named volumes or external storage.
- Using `docker commit` to make images. Every image must come from a Dockerfile in version control.
- Large `RUN` chains that mix unrelated steps. Group by change frequency for better caching.
- Running `npm start` or `yarn` as the entrypoint in production. Run the runtime directly.

## Check
- `hadolint Dockerfile` passes with no ignored rules beyond a documented list.
- `docker build --progress=plain .` twice in a row shows the dependency layer as `CACHED` after a source-only change.
- `docker stop` on the running container finishes in under 10 seconds, proving signals reach the app.
