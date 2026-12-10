import bcrypt
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import User

def test_register_creates_user_with_user_role(client):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Alice",
            "email": "alice@example.com",
            "password": "password123",
            "role": "ADMIN",  
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "alice@example.com"
    assert data["name"] == "Alice"
    assert data["role"] == "USER"
    assert "password" not in data
    assert "password_hash" not in data


def test_register_rejects_duplicate_email(client):
    payload = {
        "name": "Alice",
        "email": "dup@example.com",
        "password": "password123",
    }
    first = client.post("/api/auth/register", json=payload)
    assert first.status_code == 201

    second = client.post("/api/auth/register", json=payload)
    assert second.status_code == 409
    assert second.json()["error"]["code"] == "EMAIL_TAKEN"


def test_register_rejects_invalid_email_or_short_password(client):
    bad_email = client.post(
        "/api/auth/register",
        json={"name": "Bob", "email": "not-an-email", "password": "password123"},
    )
    assert bad_email.status_code == 422

    short_pw = client.post(
        "/api/auth/register",
        json={"name": "Bob", "email": "bob@example.com", "password": "123"},
    )
    assert short_pw.status_code == 422

def test_register_stores_hashed_password_in_db(client, test_engine):
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Alice",
            "email": "hashed@example.com",
            "password": "password123",
        },
    )
    assert response.status_code == 201

    with Session(test_engine) as session:
        user = session.scalar(select(User).where(User.email == "hashed@example.com"))

    assert user is not None
    assert user.password_hash != "password123"
    assert bcrypt.checkpw(b"password123", user.password_hash.encode())