from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.models import Role


def hash_password(password: str) -> str:
    """Salted bcrypt hash. Never store or log the plain password."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    """True if the plain password matches the stored bcrypt hash."""
    return bcrypt.checkpw(password.encode(), password_hash.encode())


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
    payload = {
        "sub": str(user_id),
        "role": role.value,
        "exp": now + expires_in,
    }
    return jwt.encode(payload, secret, algorithm="HS256")


def decode_access_token(token: str, *, secret: str) -> TokenClaims:
    """Verify the signature and expiry, then return the claims."""
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return TokenClaims(
        user_id=int(payload["sub"]),
        role=Role(payload["role"]),
        expires_at=datetime.fromtimestamp(payload["exp"], tz=timezone.utc),
    )
