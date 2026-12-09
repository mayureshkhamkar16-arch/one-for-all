# Rules: Docker / containers

Load when the task touches Docker / containers. Apply on top of the field skill, never instead of it.

- Pin base image by tag + digest (`node:22-slim@sha256:...`); prefer slim/distroless. Multi-stage to drop build deps.
- Run as a non-root `USER`; read-only FS where possible; drop capabilities. No secrets in layers or `ENV`; use build secrets/mounts.
- `.dockerignore` to keep context small; copy lockfiles and install before copying source for cache hits.
- One concern per container; `HEALTHCHECK`; explicit `EXPOSE`; handle signals (exec form `CMD`).
- Scan images (trivy/grype) in CI; rebuild weekly for base patches.
