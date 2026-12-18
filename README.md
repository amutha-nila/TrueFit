# TrueFit

A runnable, security-conscious foundation for the TrueFit clothing-fit platform.

## Run locally

Requirements: Docker Desktop (or Docker Engine + Compose), Git.

1. Copy `.env.example` to `.env`.
2. Replace `CHANGE_ME...` values with long random secrets.
3. Run `docker compose up --build`.
4. Open:
   - Web app: http://localhost:3000
   - API docs: http://localhost:8000/docs
   - API health: http://localhost:8000/health

The first run creates the PostgreSQL schema through Alembic. The API seeds a small **clearly labelled demo catalogue**. Demo charts are illustrative and must not be used as real sizing advice.

## What is included

- Next.js + React + TypeScript + Tailwind UI with animated onboarding/dashboard/product flow.
- FastAPI backend with Pydantic validation, SQLAlchemy, Alembic and PostgreSQL.
- Password hashing with Argon2id, signed HTTP-only session cookie, CSRF protection for state-changing browser requests, login rate limiting, CORS allowlist and security headers.
- User-owned profiles, manual measurements, category fit preferences, products, size charts, recommendation history and feedback.
- Deterministic, explainable fit calculation with explicit uncertainty/abstention. LLM is not used to choose sizes.
- Product taxonomy and product-link/QR lookup API foundations.
- Chrome Manifest V3 extension starter with minimal permissions and user-initiated product-page capture.
- Pytest backend tests, Playwright frontend smoke test, GitHub Actions CI, Docker Compose, health checks and security notes.

## Important scope boundary

This is a runnable MVP foundation, not a fully integrated commercial service. Retailer integrations, production barcode catalogue, verified brand charts, photo-based body measurement, calibrated ML, live LLM provider, LangGraph and MCP server are intentionally not represented as finished features. They require real data, provider credentials, legal/permission review, validation and dedicated testing. Photo-based estimates must never silently overwrite manual measurements.

## First account

Register through the UI. The demo product catalogue is available after startup. Use the demo products only to exercise the workflow; their size chart is synthetic.

## Security before deployment

- Set strong unique secrets in `.env`; never commit `.env`.
- Configure `CORS_ORIGINS` and `COOKIE_SECURE=true` behind HTTPS.
- Add email verification and a real password-reset delivery provider before public launch.
- Add backups, secret manager, monitoring, vulnerability scanning, privacy/retention policy and a reviewed threat model.
- Do not enable arbitrary URL fetching. The link lookup endpoint currently accepts a URL as an identifier only; it does not fetch it.
- The extension does not scrape arbitrary sites or read page credentials/payment details.

## Useful commands

```bash
docker compose up --build
docker compose down
docker compose down -v   # DELETES local database data
docker compose exec api pytest
```

## Architecture

See `docs/ARCHITECTURE.md`, `docs/SECURITY.md`, `docs/PRODUCT_SPEC.md` and `docs/ROADMAP.md`.
