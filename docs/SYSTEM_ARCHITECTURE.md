# System Architecture

```text
Next.js web app ─────┐
Chrome extension ────┼─> FastAPI ─> PostgreSQL
QR/barcode clients ──┘          ├─ Auth/session
                                ├─ Profiles/measurements
                                ├─ Products/charts
                                ├─ Deterministic fit engine
                                └─ Recommendations/feedback
```

## Components
- **Frontend:** Next.js, React and TypeScript.
- **API:** FastAPI, Pydantic, SQLAlchemy and Alembic.
- **Database:** PostgreSQL.
- **Deployment:** Docker Compose.
- **Fit engine:** deterministic chart-range matching with abstention.

## Trust boundaries
- Browser and extension inputs are untrusted.
- API authorization is resource-owner aware.
- CSRF applies to browser state-changing routes.
- Product-chart evidence is separate from product identity.
- AI components, if added, can explain but cannot choose a size.
