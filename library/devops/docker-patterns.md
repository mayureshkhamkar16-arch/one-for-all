---
name: docker-patterns
description: Builds small, secure, cache-friendly container images with multi-stage Dockerfiles; use when writing or reviewing any Dockerfile for production.
category: devops
triggers: [dockerfile, docker image, multi-stage build, container image size, docker cache, distroless, non-root container, image hardening]
agents: [devops-master, security-master, build-error-resolver]
---
# Production Docker Image Patterns

A reproducible image that builds fast from cache, runs as a non-root user, ships only runtime files and passes a vulnerability scan.

## When to use
- Writing a new Dockerfile for a service, worker or CLI.
- An image is over a few hundred MB or rebuilds everything on each code change.
- A security review flags root users, leaked build secrets or stale base images.
- CI build time is dominated by `docker build`.

## Steps
1. Pin the base image by tag and digest, for example `FROM node:22-bookworm-slim@sha256:<DIGEST>`. Let a bot (Renovate or Dependabot) bump the digest.
2. Use multi-stage builds: a `build` stage with compilers and dev dependencies, a final stage with only the artifact.
3. Order layers from least to most volatile: copy lockfiles, install dependencies, then copy source.
```dockerfile
# syntax=docker/dockerfile:1
FROM node:22-bookworm-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM gcr.io/distroless/nodejs22-debian12 AS runtime
WORKDIR /app
COPY --from=build --chown=nonroot:nonroot /app/dist ./dist
COPY --from=build --chown=nonroot:nonroot /app/node_modules ./node_modules
USER nonroot
EXPOSE 8080
CMD ["dist/server.js"]
```
4. Add a `.dockerignore` that excludes `.git`, `node_modules`, `.env*`, test output and local caches, so the build context stays small and secrets never enter it.
5. Pass build-time secrets with BuildKit secret mounts (`RUN --mount=type=secret,id=npm_token ...` plus `docker build --secret id=npm_token,env=NPM_TOKEN`), never `ARG` or `ENV`, which persist in image history.
6. Use exec-form `CMD`/`ENTRYPOINT` so the process is PID 1 and receives SIGTERM; handle it for graceful shutdown, or add `--init` / tini when the app cannot.
7. Add a `HEALTHCHECK` only for plain Docker hosts; in Kubernetes rely on probes instead.
8. Label images with OCI labels (`org.opencontainers.image.source`, `org.opencontainers.image.revision`) and tag with the git SHA, not only `latest`.
9. Scan in CI (Trivy or Grype) and fail on fixable critical and high findings.
10. Check size and layers with `docker image ls` and `docker history <image>`; inspect with `dive` if layers look bloated.

## Checks (done when)
- `docker run --rm <image> id` (or the image config) shows a non-zero UID.
- A source-only change rebuilds only the last layers (dependency layer is CACHED in build output).
- `docker history --no-trunc <image>` shows no tokens, keys or `.env` content.
- Vulnerability scan reports zero fixable critical findings.
- Container stops within the grace period on `docker stop` (no 10 second SIGKILL wait).

## Pitfalls
- `COPY . .` before installing dependencies busts the cache on every commit; copy lockfiles first.
- `apt-get update` in its own layer goes stale; combine with `install` and `rm -rf /var/lib/apt/lists/*` in one `RUN`.
- Alpine (musl) can break native modules and DNS behavior; test it or use a slim glibc base.
- Shell-form `CMD npm start` wraps the app in a shell that swallows SIGTERM.
- Deleting a file in a later layer does not shrink the image; it still exists in the earlier layer.
