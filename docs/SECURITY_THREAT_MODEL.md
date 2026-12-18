# Security Threat Model

## Assets
- Password credentials and session tokens.
- Email addresses and body measurements.
- Fit preferences and feedback.
- Product/chart records.
- Optional future photos and consent records.

## Existing controls
- Argon2id password hashing.
- Signed HttpOnly cookies.
- CSRF token validation.
- CORS allowlisting.
- Owner-scoped profile and recommendation queries.
- Security headers.
- No server-side fetching of product URLs.
- Pydantic and ORM input controls.

## Primary threats
- Account takeover and credential stuffing.
- CSRF and session replay.
- Unauthorized access to another user's profile.
- Chart misrepresentation or unsafe synthetic data presentation.
- SSRF through future product/retailer adapters.
- Injection into LLM prompts or retrieved content.
- Photo content misuse or accidental public exposure.
- Secrets exposed through environment or logs.

## Required mitigations
- Shared rate limiting and lockout telemetry.
- Session storage/revocation and key rotation.
- Password reset and email verification.
- CSP and reverse-proxy HTTPS configuration.
- Scoped retailer credentials and strict allowlists.
- Data minimization, encryption at rest and retention controls.
- Dependency, container and secret scanning.
