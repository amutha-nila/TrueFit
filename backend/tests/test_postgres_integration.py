import os
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.db import SessionLocal
from app.main import app
from app.models import User


pytestmark = pytest.mark.skipif(
    not os.environ.get("DATABASE_URL", "").startswith(("postgresql://", "postgresql+")),
    reason="PostgreSQL integration test requires DATABASE_URL",
)


def test_postgresql_registration_profile_and_session():
    email = f"postgres-integration-{uuid.uuid4()}@example.com"
    password = "correct-horse-battery"

    with TestClient(app) as client:
        register = client.post("/auth/register", json={"email": email, "password": password})
        assert register.status_code == 201
        assert client.get("/auth/me").status_code == 200

        csrf = client.get("/auth/csrf").json()["csrf_token"]
        profile = client.post(
            "/profiles",
            headers={"X-CSRF-Token": csrf},
            json={"name": "PostgreSQL integration profile"},
        )
        assert profile.status_code == 201
        assert profile.json()["name"] == "PostgreSQL integration profile"

    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.email == email))
        assert user is not None
        db.delete(user)
        db.commit()
