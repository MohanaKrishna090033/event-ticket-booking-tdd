from app.config import get_settings
from app.models import Role
from app.security import decode_access_token

PASSWORD = "password123"


def _register(client, email: str = "alice@example.com") -> dict:
    response = client.post(
        "/api/auth/register",
        json={"name": "Alice", "email": email, "password": PASSWORD},
    )
    assert response.status_code == 201
    return response.json()


def test_login_returns_token_and_user_for_correct_credentials(client):
    registered = _register(client)

    response = client.post(
        "/api/auth/login", json={"email": "alice@example.com", "password": PASSWORD}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["user"]["id"] == registered["id"]
    assert data["user"]["email"] == "alice@example.com"
    assert data["user"]["role"] == "USER"
    assert "password" not in data["user"]
    assert "password_hash" not in data["user"]

    claims = decode_access_token(data["access_token"], secret=get_settings().jwt_secret)
    assert claims.user_id == registered["id"]
    assert claims.role == Role.USER


def test_login_rejects_wrong_password_with_401(client):
    _register(client)

    response = client.post(
        "/api/auth/login",
        json={"email": "alice@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_CREDENTIALS"


def test_login_gives_unknown_email_the_same_response_as_wrong_password(client):
    _register(client)

    wrong_password = client.post(
        "/api/auth/login",
        json={"email": "alice@example.com", "password": "wrong-password"},
    )
    unknown_email = client.post(
        "/api/auth/login", json={"email": "nobody@example.com", "password": PASSWORD}
    )

    assert unknown_email.status_code == 401
    assert unknown_email.json() == wrong_password.json()


def test_login_rejects_missing_password_with_422(client):
    response = client.post("/api/auth/login", json={"email": "alice@example.com"})

    assert response.status_code == 422
