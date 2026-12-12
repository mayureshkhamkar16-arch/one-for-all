---
name: fastapi-service
description: Build a production FastAPI service with typed routes, Pydantic validation, async DB access, auth and tests; use when shipping Python HTTP APIs.
category: backend
triggers: [fastapi, python api, pydantic, uvicorn, async python, rest api python, openapi python]
agents: [backend-data-master, api-contract, security-master]
---
# FastAPI service

A typed, async FastAPI service with validated input, consistent errors, dependency-injected resources and a test suite.

## When to use
- Starting a new Python HTTP or JSON API.
- Adding endpoints, auth or DB access to an existing FastAPI app.
- Hardening a FastAPI prototype for production.

## Steps
1. Layout: `app/main.py` (app factory), `app/api/` (routers), `app/schemas/` (Pydantic models), `app/services/` (logic), `app/db/` (session, models). Keep routers thin.
2. Settings with `pydantic-settings`: `class Settings(BaseSettings)` reading env vars like `DATABASE_URL`; never hard-code secrets.
3. Define request and response models separately (`OrderCreate`, `OrderOut`) and set `response_model=OrderOut` so internal fields never leak.
4. Inject resources with `Depends`:
```python
async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session

@router.post("/orders", response_model=OrderOut, status_code=201)
async def create_order(body: OrderCreate, s: AsyncSession = Depends(get_session)):
    return await services.create_order(s, body)
```
5. Use SQLAlchemy 2.0 async with `asyncpg`, and Alembic for migrations (`alembic revision --autogenerate`, review, then `alembic upgrade head`).
6. Never call blocking I/O inside `async def`; use async drivers or declare the route with plain `def` so it runs in the threadpool.
7. Return errors in one shape: register `@app.exception_handler` for domain errors and map to `HTTPException` codes; consider RFC 9457 problem details.
8. Auth: verify bearer tokens in a dependency (`OAuth2PasswordBearer` or `HTTPBearer`), check signature, `exp`, `aud`, `iss`; enforce authorization per route.
9. Add CORS only for known origins via `CORSMiddleware`; never `allow_origins=["*"]` with credentials.
10. Use `lifespan` for startup and shutdown (pools, clients) instead of deprecated `on_event`.
11. Test with `httpx.AsyncClient(transport=ASGITransport(app=app))` and override dependencies via `app.dependency_overrides`.
12. Run with `uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4` or Gunicorn with the `uvicorn-worker` package behind a reverse proxy; add `/healthz` and `/readyz`.

## Checks (done when)
- `/docs` OpenAPI matches the intended contract; response models hide internal fields.
- Invalid input returns 422 with field errors; domain errors return the documented status.
- No blocking calls inside async routes (check DB, HTTP, file I/O).
- Tests cover happy path, validation failure, auth failure and not found.
- Migrations apply cleanly on an empty DB and on a copy of production schema.

## Pitfalls
- Returning ORM objects without `response_model`, leaking password hashes or internal IDs.
- Using `requests` inside async routes, blocking the event loop; use `httpx.AsyncClient`.
- Creating a DB engine per request; create once in `lifespan` and reuse.
- Leaving `/docs` public in production when the API is private; set `docs_url=None` or protect it.
- Trusting `X-Forwarded-For` without a trusted proxy config, breaking rate limits and audit logs.
