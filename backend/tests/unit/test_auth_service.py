import pytest

from app.errors import EmailAlreadyRegistered, InvalidCredentials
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
    return AuthService(
        users=FakeUserRepository(),
        hasher=lambda p: f"hashed:{p}",
        verifier=lambda p, h: h == f"hashed:{p}",
    )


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


def test_login_returns_the_user_for_correct_credentials():
    service = _make_service()
    registered = service.register("Alice", "alice@example.com", "password123")

    user = service.login("alice@example.com", "password123")

    assert user.id == registered.id


def test_login_raises_for_wrong_password():
    service = _make_service()
    service.register("Alice", "alice@example.com", "password123")

    with pytest.raises(InvalidCredentials):
        service.login("alice@example.com", "wrong-password")


def test_login_raises_for_unknown_email():
    service = _make_service()

    with pytest.raises(InvalidCredentials):
        service.login("nobody@example.com", "password123")
