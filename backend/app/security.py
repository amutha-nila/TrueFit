from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from app.config import settings

_hasher = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=2)
_serializer = URLSafeTimedSerializer(settings.app_secret_key, salt="truefit-session-v1")
_csrf = URLSafeTimedSerializer(settings.csrf_secret_key, salt="truefit-csrf-v1")

def hash_password(password: str) -> str:
    return _hasher.hash(password)

def verify_password(encoded: str, password: str) -> bool:
    try:
        return _hasher.verify(encoded, password)
    except (VerifyMismatchError, VerificationError):
        return False

def make_session(user_id: str) -> str:
    return _serializer.dumps({"uid": user_id})

def read_session(token: str) -> str | None:
    try:
        return _serializer.loads(token, max_age=settings.session_ttl_hours * 3600).get("uid")
    except (BadSignature, SignatureExpired, AttributeError):
        return None

def make_csrf() -> str:
    return _csrf.dumps({"nonce": __import__("secrets").token_urlsafe(24)})

def valid_csrf(token: str) -> bool:
    try:
        _csrf.loads(token, max_age=settings.session_ttl_hours * 3600)
        return True
    except (BadSignature, SignatureExpired):
        return False
