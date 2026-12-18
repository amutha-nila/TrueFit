#!/usr/bin/env sh
python - <<'PY'
import secrets
print('APP_SECRET_KEY='+secrets.token_urlsafe(48))
print('CSRF_SECRET_KEY='+secrets.token_urlsafe(48))
print('POSTGRES_PASSWORD='+secrets.token_urlsafe(32))
PY
