import bcrypt


def hash_password(password: str) -> str:
    """Salted bcrypt hash. Never store or log the plain password."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
