from dataclasses import dataclass
from datetime import datetime, timedelta

import bcrypt

from app.models import Role


def hash_password(password: str) -> str:
    """Salted bcrypt hash. Never store or log the plain password."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    """True if the plain password matches the stored bcrypt hash."""
    raise NotImplementedError  # Slice 2: green step


@dataclass(frozen=True)
class TokenClaims:
    """What the API trusts from a valid access token."""

    user_id: int
    role: Role
    expires_at: datetime


def create_access_token(
    user_id: int, role: Role, *, secret: str, expires_in: timedelta, now: datetime
) -> str:
    """Signed JWT (HS256) carrying the user id, role and expiry."""
    raise NotImplementedError  # Slice 2: green step


def decode_access_token(token: str, *, secret: str) -> TokenClaims:
    """Verify the signature and expiry, then return the claims."""
    raise NotImplementedError  # Slice 2: green step
