# Implementation roadmap

1. Stabilize foundation: run migrations, verify auth/session/CSRF and ownership tests; add email verification/reset.
2. Measurement UX: full front/back interactive body diagram, per-category measurement guidance, unit conversion and measurement history.
3. Chart governance: normalized chart versions, source/provenance/licence, review queue, body-vs-garment semantics, freshness.
4. Fit engine v1: category-specific required measurements, garment ease/cut, size ordering, alternatives, evidence scoring and abstention.
5. Product identity: taxonomy classifier with confidence and confirmation; site-specific permitted adapters; barcode/QR registry.
6. Browser extension: user-initiated supported adapters, secure OAuth/PKCE or short-lived scoped token handoff, no page token exposure.
7. Optional photo estimation: guided capture, consent, image privacy, accuracy benchmark, error bounds and human confirmation.
8. AI workflows: OCR for charts with human review, metadata-filtered retrieval, LLM grounded explanation, prompt-injection protections.
9. MCP/LangGraph: only controlled authenticated tools; deterministic services remain authoritative.
10. ML: feedback quality, representative consented dataset, leakage-safe splits, baselines, calibration and external validation.
11. Production: CI/CD deploy environments, secret management, observability, backup/restore, security testing and operational runbooks.
