from datetime import datetime, timedelta, timezone

from app.models import Role
from app.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)

SECRET = "unit-test-secret-that-is-at-least-32-bytes"


def _now() -> datetime:
    # JWT "exp" is in whole seconds, so drop microseconds to compare exactly.
    return datetime.now(timezone.utc).replace(microsecond=0)


def test_verify_password_accepts_the_correct_password():
    password_hash = hash_password("password123")

    assert verify_password("password123", password_hash) is True


def test_verify_password_rejects_a_wrong_password():
    password_hash = hash_password("password123")

    assert verify_password("wrong-password", password_hash) is False


def test_access_token_carries_user_id_and_role():
    token = create_access_token(
        42, Role.ADMIN, secret=SECRET, expires_in=timedelta(minutes=60), now=_now()
    )

    claims = decode_access_token(token, secret=SECRET)

    assert claims.user_id == 42
    assert claims.role == Role.ADMIN


def test_access_token_expires_after_the_configured_time():
    now = _now()

    token = create_access_token(
        7, Role.USER, secret=SECRET, expires_in=timedelta(minutes=30), now=now
    )

    assert decode_access_token(token, secret=SECRET).expires_at == now + timedelta(
        minutes=30
    )
