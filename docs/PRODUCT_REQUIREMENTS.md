# Product Requirements

## Purpose
TrueFit helps users compare body measurements with clothing size charts and distinguish a body-based size from an explicitly preferred fit.

## Implemented requirements
- Email/password registration and login.
- HttpOnly signed session cookies and CSRF protection.
- User-owned body profiles.
- Manual centimetre measurements.
- Per-category fit preferences.
- Synthetic demo product catalogue and size chart.
- Deterministic, chart-based fit recommendation.
- Explicit abstention for missing measurements and unusable charts.
- Recommendation persistence and fit feedback.
- Next.js web UI and a minimal Chrome extension.

## Required but not implemented
- Email verification and secure password reset.
- Complete measurement sets across all supported categories.
- Unit conversion and measurement history.
- Verified retailer, brand and product catalogue.
- Barcode/QR identity registry and retailer integrations.
- Garment ease, cut and fit rules backed by validated data.
- Photo-assisted estimation.
- OCR, LLM, RAG, LangGraph and MCP.
- ML recommendation calibration and external validation.
- Production identity, consent, retention and deletion workflows.

## Safety and product rules
- A recommendation must not be presented as guaranteed fit.
- Missing measurements or chart evidence must result in abstention.
- Demo charts must remain visibly identified as synthetic.
- LLM and ML components must never override the deterministic fit engine.
- User confirmations and consent are required before storing optional data.
