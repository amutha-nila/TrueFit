# Known Limitations

## Phase 1A verification limitations
- Most backend integration tests run on isolated in-memory SQLite; 1 PostgreSQL integration test passed inside the Compose API container.
- Direct-server Playwright starts FastAPI and Next.js with a separate SQLite database.
- Docker Compose Playwright passed 3 browser tests against running Compose services.
- Docker Compose uses a development `.env`; rotate all local/production secrets before any shared deployment.
- Browser tests require Chromium installed; CI must install browser binaries.
- Docker Compose API container's pytest cache is not writable by the non-root API user, producing cache warnings.
- Docker Compose Playwright registration leaves application data in the shared local database unless cleaned separately.

- The product catalogue contains one synthetic T-shirt chart.
- The deterministic engine cannot infer garment ease or cut safely.
- Multi-category, full-height and multi-measurement workflows are not complete.
- The Chrome extension is a starter only.
- Barcode/QR, retailer integrations and URL resolution are absent.
- Photo-based estimation is absent.
- AI, RAG, MCP and ML components are absent.
- Login throttling is not shared across replicas.
- Sessions are not server-side revocable.
- Password reset and email verification are absent.
- No production privacy or deletion workflow is implemented.
- Docker Compose has not been fully runtime-verified in this environment.
