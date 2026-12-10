from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.config import get_settings
from app.db import get_db
from app.main import app


@pytest.fixture(scope="session")
def test_engine():
    engine = create_engine(get_settings().test_database_url, pool_pre_ping=True)
    yield engine
    engine.dispose()


@pytest.fixture
def client(test_engine) -> Iterator[TestClient]:
    """API client wired to the test database instead of the dev database."""
    TestSession = sessionmaker(bind=test_engine)

    def override_get_db() -> Iterator[Session]:
        with TestSession() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
