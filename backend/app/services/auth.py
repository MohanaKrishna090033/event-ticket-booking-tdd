from collections.abc import Callable
from typing import Protocol

from app.errors import EmailAlreadyRegistered, InvalidCredentials
from app.models import Role, User
from app.security import hash_password, verify_password


class UserStore(Protocol):
    def get_by_email(self, email: str) -> User | None: ...
    def add(self, user: User) -> User: ...


class AuthService:
    def __init__(
        self,
        users: UserStore,
        hasher: Callable[[str], str] = hash_password,
        verifier: Callable[[str, str], bool] = verify_password,
    ):
        self.users = users
        self.hasher = hasher
        self.verifier = verifier

    def register(self, name: str, email: str, password: str) -> User:
        if self.users.get_by_email(email) is not None:
            raise EmailAlreadyRegistered(email)
        # Role is always USER: admins come only from the seed command.
        user = User(
            name=name, email=email, password_hash=self.hasher(password), role=Role.USER
        )
        return self.users.add(user)

    def login(self, email: str, password: str) -> User:
        """Return the user if email and password match, else InvalidCredentials."""
        user = self.users.get_by_email(email)
        if user is None or not self.verifier(password, user.password_hash):
            raise InvalidCredentials()
        return user
