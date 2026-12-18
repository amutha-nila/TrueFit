# Deployment Guide

## Verified Phase 1A local result (2026-12-18)
- Docker Compose started `db`, `api` and `web`; the API reported healthy.
- Alembic applied `0001_initial` and `alembic current` reported `0001_initial (head)`.
- PostgreSQL connectivity and persistence were verified with a real registration and profile through port 8000.
- Two registrations remained in PostgreSQL and an authenticated session remained usable after restarting the API container.
- The Docker Desktop daemon and Compose stack were available in this environment.

## Local
1. Copy `.env.example` to `.env`.
2. Replace every placeholder secret and password.
3. Set `NEXT_PUBLIC_API_URL` and `CORS_ORIGINS` for the intended hosts.
4. Run `docker compose up --build`.
5. Verify `/health`, API docs and the web UI.

## Production prerequisites
- Managed PostgreSQL or an equivalent supported database.
- HTTPS reverse proxy.
- `COOKIE_SECURE=true`.
- Secret manager.
- Shared Redis-backed rate limiting.
- Automated backups and restore drills.
- Monitoring, centralized logs and alerts.
- Dependency, image and secret scanning.
- A release process that separates migrations from application startup.

## Migration
Run Alembic migrations once, with a reviewable artifact and database backup:

```text
alembic upgrade head
```
