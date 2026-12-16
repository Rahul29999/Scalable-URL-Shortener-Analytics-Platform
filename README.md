# Scalable URL Shortener & Analytics Platform

A backend project demonstrating REST API design, unique short-code generation, persistent storage, Redis caching, redirect handling, click analytics, validation, and containerized deployment.

## Architecture

`Client -> FastAPI -> Redis cache -> PostgreSQL`

- FastAPI provides URL creation, redirect, analytics, and deletion endpoints.
- PostgreSQL stores URL mappings and click counts.
- Redis caches code-to-URL mappings; a small in-process TTL cache is used if Redis is unavailable (development/test convenience).
- Docker Compose starts API, Redis, and PostgreSQL.

## Run

```bash
docker compose up --build
```

Open API docs at http://localhost:8000/docs.

Create a short URL:

```bash
curl -X POST http://localhost:8000/api/urls \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://www.cisco.com/","custom_alias":"cisco123"}'
```

Visit `http://localhost:8000/cisco123` to redirect. View analytics at `http://localhost:8000/api/urls/cisco123`.

## Tests

```bash
pip install -r requirements.txt
pytest -q
```

Tests use SQLite and do not require running Redis or PostgreSQL.

## Engineering notes

- Random codes use Python's `secrets` module. The database unique constraint is the final collision guard; production code should retry on generated-code collisions.
- Click counts are updated synchronously for clarity. At high traffic, move click events to a durable queue and aggregate asynchronously to avoid a write on every redirect.
- The in-process cache is per-process and not shared. Redis is the shared cache when available.
- For production, add authentication/authorization for management APIs, abuse prevention, URL safety checks, migrations, retention policies, and distributed rate limiting.
