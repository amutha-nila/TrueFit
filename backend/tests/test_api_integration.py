import uuid

from app.models import Product, SizeChartRow


PASSWORD = "correct-horse-battery"


def register(client, email="user@example.com"):
    response = client.post("/auth/register", json={"email": email, "password": PASSWORD})
    assert response.status_code == 201
    return response


def csrf_headers(client):
    response = client.get("/auth/csrf")
    assert response.status_code == 200
    token = response.json()["csrf_token"]
    return {"X-CSRF-Token": token}


def authenticated_client(client, email="user@example.com"):
    register(client, email)
    return csrf_headers(client)


def test_registration_login_invalid_credentials_and_session(client):
    registration = register(client)
    assert registration.json()["email"] == "user@example.com"
    assert client.get("/auth/me").status_code == 200

    client.post("/auth/logout", headers=csrf_headers(client))
    assert client.get("/auth/me").status_code == 401

    login = client.post("/auth/login", json={"email": "user@example.com", "password": "wrong-password"})
    assert login.status_code == 401

    login = client.post("/auth/login", json={"email": "user@example.com", "password": PASSWORD})
    assert login.status_code == 200
    assert client.get("/auth/me").status_code == 200


def test_logout_requires_csrf_and_authentication(client):
    headers = authenticated_client(client)
    assert client.post("/auth/logout", headers={"X-CSRF-Token": "invalid"}).status_code == 403
    assert client.post("/auth/logout", headers=headers).status_code == 200
    assert client.get("/auth/me").status_code == 401


def test_csrf_requires_matching_cookie_and_header(client):
    register(client)
    get_csrf = client.get("/auth/csrf")
    token = get_csrf.json()["csrf_token"]
    assert client.post("/profiles", headers={"X-CSRF-Token": "invalid"},
                       json={"name": "Profile"}).status_code == 403
    assert client.post("/profiles", headers={"X-CSRF-Token": token},
                       json={"name": "Profile"}).status_code == 201


def test_profile_ownership_and_measurement_lifecycle(client):
    headers = authenticated_client(client)
    profile = client.post("/profiles", headers=headers, json={"name": "Primary"} )
    assert profile.status_code == 201
    profile_id = profile.json()["id"]

    assert client.put(f"/profiles/{profile_id}/measurements", headers=headers,
                      json={"values_cm": {"chest": 90, "waist": 75}}).status_code == 200
    measurements = client.get(f"/profiles/{profile_id}/measurements")
    assert measurements.status_code == 200
    assert measurements.json()["values_cm"] == {"chest": 90.0, "waist": 75.0}

    update = client.put(f"/profiles/{profile_id}/measurements", headers=headers,
                        json={"values_cm": {"chest": 91}})
    assert update.status_code == 200
    assert client.get(f"/profiles/{profile_id}/measurements").json()["values_cm"]["chest"] == 91.0

    assert client.put(f"/profiles/{profile_id}/measurements", headers=headers,
                      json={"values_cm": {"unknown": 90}}).status_code == 422
    assert client.put(f"/profiles/{profile_id}/measurements", headers=headers,
                      json={"values_cm": {"chest": 300}}).status_code == 422


def test_unauthorized_and_other_user_profile_isolation(client):
    assert client.get("/profiles").status_code == 401
    headers = authenticated_client(client)
    profile = client.post("/profiles", headers=headers, json={"name": "Mine"})
    profile_id = profile.json()["id"]

    other = client.__class__(client.app)
    other.post("/auth/register", json={"email": "other@example.com", "password": PASSWORD})
    other_headers = csrf_headers(other)
    assert other.get(f"/profiles/{profile_id}/measurements").status_code == 404
    assert other.put(f"/profiles/{profile_id}/measurements", headers=other_headers,
                     json={"values_cm": {"chest": 90}}).status_code == 404


def test_recommendation_and_insufficient_chart_evidence(client, db_session):
    product = Product(brand="Test", name="Tee", category="tshirts", subcategory="t-shirt",
                      cut="regular", region="INT", source_status="synthetic_demo")
    db_session.add(product)
    db_session.flush()
    db_session.add(SizeChartRow(product_id=product.id, size_label="M", chest_min_cm=92,
                                 chest_max_cm=100, measurement_basis="body"))
    db_session.commit()

    headers = authenticated_client(client)
    profile = client.post("/profiles", headers=headers, json={"name": "Profile"}).json()
    result = client.post("/recommendations", headers=headers,
                         json={"profile_id": profile["id"], "product_id": str(product.id)})
    assert result.status_code == 200
    assert result.json()["status"] == "needs_measurements"

    save = client.put(f"/profiles/{profile['id']}/measurements", headers=headers,
                      json={"values_cm": {"chest": 96}})
    assert save.status_code == 200
    result = client.post("/recommendations", headers=headers,
                         json={"profile_id": profile["id"], "product_id": str(product.id)})
    assert result.status_code == 200
    assert result.json()["status"] == "matched"


def test_feedback_ownership(client, db_session):
    product = Product(brand="Test", name="Tee", category="tshirts", subcategory="t-shirt",
                      cut="regular", region="INT", source_status="synthetic_demo")
    db_session.add(product)
    db_session.flush()
    db_session.add(SizeChartRow(product_id=product.id, size_label="M", chest_min_cm=92,
                                 chest_max_cm=100, measurement_basis="body"))
    db_session.commit()

    headers = authenticated_client(client)
    profile = client.post("/profiles", headers=headers, json={"name": "Profile"}).json()
    client.put(f"/profiles/{profile['id']}/measurements", headers=headers,
               json={"values_cm": {"chest": 96}})
    recommendation = client.post("/recommendations", headers=headers,
                                 json={"profile_id": profile["id"], "product_id": str(product.id)})
    recommendation_id = recommendation.json()["id"]
    feedback = client.post(f"/recommendations/{recommendation_id}/feedback", headers=headers,
                           json={"outcome": "good", "comment": "Fit well"})
    assert feedback.status_code == 201

    other = client.__class__(client.app)
    other.post("/auth/register", json={"email": "other-feedback@example.com", "password": PASSWORD})
    other_headers = csrf_headers(other)
    assert other.post(f"/recommendations/{recommendation_id}/feedback", headers=other_headers,
                      json={"outcome": "good"}).status_code == 404
