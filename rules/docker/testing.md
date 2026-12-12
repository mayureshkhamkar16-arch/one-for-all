# Docker: testing
Load with rules/docker.md when the task touches testing.

## Do
- Lint every Dockerfile with `hadolint` in CI and fix findings instead of ignoring them.
- Build the image in CI on every change with `docker buildx build --load -t app:test .` and fail the job on build errors.
- Run a smoke test after build: start the container, wait for health, and hit one real endpoint with `curl --fail`.
- Define `HEALTHCHECK` (or a Compose `healthcheck`) and use `docker compose up --wait` so tests start only when services are healthy.
- Test image structure with `container-structure-test` (files present, user is non-root, ports, entrypoint).
- Run integration tests against real dependencies with Testcontainers or a test `compose.yaml` that starts PostgreSQL, Redis and others.
- Use a separate build target for tests: `docker build --target test .` runs the test stage without shipping it.
- Verify the container handles `SIGTERM`: `docker stop` should exit within the grace period with code 0 or 143.
- Test with the same image that ships; promote the tested digest instead of rebuilding for production.
- Scan the built image (`trivy image`) as part of the test job.
- Clean up with `docker compose down -v` at the end of each test run.

## Avoid
- Testing on the host and assuming the image behaves the same. Run tests inside or against the built image.
- `sleep 30` to wait for services. Use healthchecks and `--wait`.
- Rebuilding a new image for production after tests pass. Deploy the tested digest.
- Shared long-lived test databases between CI jobs. Start fresh containers per job.

## Check
- `hadolint Dockerfile` exits 0.
- `docker compose -f compose.test.yaml up --wait` succeeds, the test command passes against it, and `docker compose -f compose.test.yaml down -v` cleans up.
- `container-structure-test test --image app:test --config structure-test.yaml` passes.
