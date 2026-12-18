# Security baseline and remaining production work

## Implemented in starter
- Argon2id password hashing.
- Signed, time-limited session cookie with HttpOnly, SameSite=Lax and configurable Secure flag.
- CSRF token required for state-changing authenticated routes.
- Login attempt throttling (in-memory development limiter).
- CORS allowlist from environment.
- Security response headers.
- Pydantic request validation and bounded input fields.
- ORM parameterization; no string-built SQL.
- Owner-scoped profile and recommendation access.
- No arbitrary server-side URL fetching.
- Non-root API container user.
- Secrets read from environment; `.env` ignored by Git.

## Not yet production-complete
- Use Redis/shared rate limiting in multi-instance deployment.
- Add email verification and secure password reset flow.
- Add session revocation/storage and key rotation strategy.
- Add audit events, consent records, retention/deletion automation.
- Add upload quarantine, content-type sniffing, size limits and malware scanning before accepting photos.
- Add strict CSP at deployment/reverse-proxy layer.
- Add dependency scanning, SBOM, image scanning and DAST.
- Configure HTTPS, secure cookies, backups, restore drills, secrets manager and monitoring.
- Review privacy law applicability and AI-provider retention before sending any personal data to third parties.
- Threat-model extension messaging and retailer adapters before adding host permissions.

Do not claim the starter is penetration-tested or production-certified.
