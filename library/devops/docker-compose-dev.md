---
name: docker-compose-dev
description: Sets up a local development stack with Docker Compose, healthchecks and hot reload; use when onboarding needs one command to run app and dependencies.
category: devops
triggers: [docker compose, compose.yaml, local dev stack, hot reload docker, depends_on healthcheck, compose profiles, local postgres redis]
agents: [devops-master, backend-data-master]
---
# Local Dev Stack with Docker Compose

`docker compose up` starts the app and every dependency in a known state, with source hot reload and no secrets committed.

## When to use
- New contributors need more than one service (database, cache, queue, mail catcher) to run the app.
- "Works on my machine" bugs come from differing local database versions.
- Integration tests need disposable dependencies.

## Steps
1. Create `compose.yaml` at the repo root (the `version:` key is obsolete; omit it). Pin image tags to the versions used in production.
2. Gate startup on real readiness with healthchecks and `depends_on.condition`:
```yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-devonly}
    volumes: [dbdata:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
  app:
    build: { context: ., target: build }
    env_file: [.env]
    ports: ["127.0.0.1:3000:3000"]
    depends_on:
      db: { condition: service_healthy }
    develop:
      watch:
        - action: sync
          path: ./src
          target: /app/src
        - action: rebuild
          path: package-lock.json
volumes:
  dbdata:
```
3. Run with `docker compose up --watch` (or `docker compose watch`) for file sync; fall back to a bind mount if your Compose version lacks `develop.watch`.
4. Commit `.env.example` with placeholder values; git-ignore `.env`. Compose reads `.env` for variable interpolation automatically.
5. Put optional tools (admin UIs, mail catcher, tracing) behind `profiles: [tools]` and start them with `docker compose --profile tools up`.
6. Seed data through an idempotent script or `/docker-entrypoint-initdb.d/` for Postgres and MySQL, which runs only on an empty volume.
7. Use `compose.override.yaml` for personal tweaks and keep it git-ignored if it is machine-specific.
8. Reset state with `docker compose down -v` (deletes named volumes); document this in the README.

## Checks (done when)
- Fresh clone plus `cp .env.example .env && docker compose up` reaches a working app with no manual steps.
- `docker compose ps` shows every service `healthy` or `running`.
- Editing a source file reloads the app without rebuilding the image.
- `docker compose config` renders without warnings about unset variables.
- Ports are bound to `127.0.0.1`, not all interfaces.

## Pitfalls
- `depends_on` without a condition only orders container start, not readiness; the app races the database.
- Bind-mounting the whole repo over `/app` hides `node_modules` built in the image; use a named volume for it or `develop.watch`.
- Publishing `5432:5432` on all interfaces exposes the dev database on shared networks.
- File-watch hot reload can miss events on some host and VM combinations; enable polling in the dev server if changes are not picked up.
- Using the dev compose file in production: keep production manifests separate.
