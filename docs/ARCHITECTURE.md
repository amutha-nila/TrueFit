# System architecture

```text
Next.js web UI ─────────┐
Chrome extension ──────┼── FastAPI REST API ── Auth/Profile service
Product URL/QR client ─┘                      ├─ Product taxonomy/catalogue
                                               ├─ Chart provenance/validation
                                               ├─ Deterministic fit engine
                                               ├─ Recommendation/feedback
                                               └─ Future: OCR, retrieval, LLM, LangGraph, MCP
                                                        |
                                                   PostgreSQL
```

## Key design decisions
- One shared fit engine for every interface.
- User-owned data is queried with both resource ID and authenticated owner ID.
- The LLM is not a sizing authority.
- Product link is never fetched by the API in this starter. This avoids turning user input into an SSRF primitive.
- Product classification and size-chart retrieval are separate; category inference cannot validate a chart.
- PostgreSQL is the system of record. pgvector, Redis and ANN are later additions only when justified.
- Photo measurement is not included in this runnable starter.

## Database
Initial migration includes users, profiles, measurements, category preferences, products, chart rows, recommendations and feedback. Foreign keys, unique constraints and lookup indexes are included. Production expansion should add chart version/source entities, consent/audit records, measurement provenance/history, barcode mappings and deletion/retention workflows.
