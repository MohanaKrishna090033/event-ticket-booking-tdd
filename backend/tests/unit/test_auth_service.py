import pytest

from app.errors import EmailAlreadyRegistered
from app.models import Role, User
from app.services.auth import AuthService


class FakeUserRepository:
    def __init__(self):
        self._users: dict[str, User] = {}
        self._next_id = 1

    def get_by_email(self, email: str) -> User | None:
        return self._users.get(email)

    def add(self, user: User) -> User:
        user.id = self._next_id
        self._next_id += 1
        self._users[user.email] = user
        return user


def _make_service() -> AuthService:
    return AuthService(users=FakeUserRepository(), hasher=lambda p: f"hashed:{p}")


def test_register_stores_hashed_password_not_plain_text():
    service = _make_service()
    user = service.register("Alice", "alice@example.com", "password123")
    assert user.id == 1
    assert user.password_hash == "hashed:password123"
    assert user.password_hash != "password123"


def test_register_always_assigns_user_role():
    service = _make_service()
    user = service.register("Alice", "alice@example.com", "password123")
    assert user.role == Role.USER


def test_register_raises_when_email_already_registered():
    service = _make_service()
    service.register("Alice", "alice@example.com", "password123")

    with pytest.raises(EmailAlreadyRegistered):
        service.register("Alice Again", "alice@example.com", "password123")