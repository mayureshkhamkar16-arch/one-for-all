---
name: flask-service
description: Structure a Flask service with the app factory, blueprints, config, SQLAlchemy, validation and tests; use when building or hardening Flask APIs.
category: backend
triggers: [flask, flask api, blueprint, app factory, flask sqlalchemy, gunicorn, python web]
agents: [backend-data-master, security-master]
---
# Flask service

A Flask app built from a factory, split into blueprints, configured by environment and tested with the built-in client.

## When to use
- Building a small to medium Python web API or server-rendered app with Flask.
- Refactoring a single-file Flask app into a maintainable layout.
- Preparing a Flask app for production deployment.

## Steps
1. Layout: `app/__init__.py` with `create_app(config=None)`, `app/<feature>/routes.py` as blueprints, `app/models.py`, `app/extensions.py` for shared extension objects.
2. Initialize extensions lazily: `db = SQLAlchemy()` in `extensions.py`, then `db.init_app(app)` in the factory. Use Flask-Migrate for Alembic migrations (`flask db migrate`, `flask db upgrade`).
3. Load config from env: `app.config.from_prefixed_env()` (Flask 2.2+) reads `FLASK_*` vars. Require `SECRET_KEY` from env and fail startup if missing.
4. Register blueprints with URL prefixes: `app.register_blueprint(orders_bp, url_prefix="/api/orders")`.
5. Validate input at the edge with a schema library (Pydantic or marshmallow); return 400 with field errors, never pass raw `request.json` to the DB.
6. Register JSON error handlers with `@app.errorhandler(HTTPException)` and a catch-all for 500 that logs and returns a generic body.
7. Set secure cookies: `SESSION_COOKIE_SECURE=True`, `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SAMESITE="Lax"`. Enable CSRF protection (Flask-WTF) for form posts.
8. Use the request-scoped session from Flask-SQLAlchemy; never share a session across threads.
9. Test with `app.test_client()` from a pytest fixture that builds the app with a test config and a fresh database:
```python
@pytest.fixture
def client():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite://"})
    with app.app_context():
        db.create_all()
    return app.test_client()
```
10. Serve with Gunicorn (`gunicorn "app:create_app()" -w 4 -b 0.0.0.0:8000`) behind a reverse proxy; wrap with `ProxyFix` only when you trust the proxy headers.

## Checks (done when)
- `create_app()` builds without side effects at import; tests build isolated apps.
- `DEBUG` is off in production and the Werkzeug debugger is never exposed.
- All mutating routes validate input and enforce auth.
- Error responses are JSON with a stable shape and no stack traces.
- Migrations are committed and apply cleanly.

## Pitfalls
- Running `flask run` or `app.run(debug=True)` in production; the debugger allows code execution.
- Global app object imported everywhere, causing circular imports; use `current_app` and blueprints.
- Building SQL with f-strings; use ORM queries or bound parameters.
- Forgetting `SECRET_KEY` rotation plan; sessions are signed with it, so rotate with care.
- Using SQLite in tests while production uses PostgreSQL, hiding dialect bugs; run integration tests on the real engine.
