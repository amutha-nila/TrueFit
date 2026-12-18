# Test Strategy

## Phase 1A verification commands

Backend unit and integration tests:

```text
cd backend
python -m pip install -r requirements.txt
pytest -q
```

Frontend browser tests (Chromium must be installed with `npx playwright install chromium`):

```text
cd frontend
npm install
npx playwright test --reporter=line
```

Frontend build and type-check:

```text
cd frontend
npm run build
npx tsc --noEmit
```

Docker stack:

```text
docker compose up --build -d
docker compose ps
docker compose exec api alembic current
```

PostgreSQL-backed integration test inside the API container:

```text
docker compose exec api pytest -q tests/test_postgres_integration.py
```

Docker Compose-backed browser tests:

```text
cd frontend
npx playwright test -c playwright.compose.config.ts --reporter=line
```

## Phase 1A implemented coverage
- 7 fit-engine and API integration tests plus 3 existing fit-engine tests: 10 backend tests passed.
- 4 Playwright Chromium tests passed against the real FastAPI and Next.js development servers.
- API tests use an isolated in-memory SQLite database.
- 1 PostgreSQL-gated integration test passed inside the running Compose API container.
- 3 Docker Compose Playwright tests passed against the running Compose web/API services.
- Browser tests use a separate SQLite Playwright database and are not mocked.
- Docker Compose API migration and real HTTP workflow were run against PostgreSQL.

## Backend
- Unit: deterministic fit-engine cases.
- Integration: registration, login, logout, CSRF, profile ownership, measurements and recommendation persistence.
- Security: unauthorized access, CSRF failure and invalid input.
- Migration: upgrade and downgrade on PostgreSQL.

## Frontend
- TypeScript type-check.
- Playwright landing-page smoke test.
- Playwright auth/profile/recommendation workflow with a test API.
- Responsive accessibility checks.

## AI and ML
- Grounded-output tests.
- Prompt-injection tests.
- Metadata-filter tests.
- Leakage-safe evaluation and subgroup calibration.

## Release gates
- Migrations succeed.
- Backend and integration suites pass.
- Frontend build, type-check and E2E workflow pass.
- Dependency scan reports no unresolved critical/high production findings.
