# Security Audit

Audit date: 2026-12-17.

## Findings
- Account/session and fit workflows use reasonable starter controls.
- Authentication routes require HTTPS and secure cookies in production.
- Login throttling is process-local and unsuitable for multiple replicas.
- No audit log, session revocation or account recovery.
- No automated DAST/SAST, dependency scan or container scan in CI.
- Frontend dependency advisories were resolved; dependency audit now reports zero production npm vulnerabilities.
- No penetration test or production security assessment has been performed.
- Product URL handling does not fetch remote content, reducing SSRF risk.

## Blocking launch conditions
- HTTPS and `COOKIE_SECURE=true`.
- Strong unique deployment secrets.
- Shared rate limiting.
- Password reset and email verification.
- Backups and restore testing.
- Privacy policy and retention/deletion implementation.
- CSP and monitoring.
- Dependency/container/security scanning.
