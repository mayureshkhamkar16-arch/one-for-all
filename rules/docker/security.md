# Docker: security
Load with rules/docker.md when the task touches security.

## Do
- Pin base images by tag and digest: `FROM node:22-slim@sha256:<digest>`, and update the digest on a schedule.
- Use minimal bases: `-slim`, `alpine`, `gcr.io/distroless/...` or `scratch` for static binaries.
- Use multi-stage builds so compilers, package managers and source never reach the final image.
- Create and switch to a non-root user: `RUN useradd --uid 10001 --create-home app` then `USER 10001`.
- Pass build secrets with BuildKit: `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci` and `docker build --secret id=npmrc,src=.npmrc .`.
- Keep secrets out of `ENV`, `ARG` and `COPY`; inject them at runtime from the orchestrator's secret store.
- Run containers with `--read-only`, a `--tmpfs /tmp`, `--cap-drop ALL` and only the capabilities you need with `--cap-add`.
- Add `--security-opt no-new-privileges` (or `security_opt: [no-new-privileges:true]` in Compose).
- Set memory and CPU limits: `--memory 512m --cpus 1` or `deploy.resources.limits` in Compose.
- Keep a strict `.dockerignore` that excludes `.git`, `.env`, keys and local build output.
- Scan images in CI with `trivy image` or `grype` and fail on HIGH and CRITICAL findings that have a fix.
- Sign images with `cosign sign` and verify signatures before deploy.

## Avoid
- `--privileged` or mounting `/var/run/docker.sock` into app containers. Both give root on the host.
- `ADD https://...` for remote files. Use `curl` with checksum verification in a build stage, or `ADD --checksum=sha256:...`.
- `latest` tags in production. Pin a version and digest.
- Running as root because a port below 1024 is needed. Listen on 8080 and map the port.
- Copying the whole repo with `COPY . .` without a `.dockerignore`. Secrets and `.git` end up in layers.

## Check
- `trivy image --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 myapp:tag` passes.
- `docker run --rm myapp:tag id -u` prints a non-zero uid.
- `hadolint Dockerfile` is clean, and `docker history --no-trunc myapp:tag` shows no secrets in any layer.
