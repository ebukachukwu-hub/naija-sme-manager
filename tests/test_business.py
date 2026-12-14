
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


# Create an isolated test database
TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


# Prepare the test database before each test
@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def test_register_business_successfully(client):
    response = client.post(
        "/businesses/",
        json={
            "name": "Test Supermarket",
            "email": "test@example.com",
            "business_type": "Supermarket"
        }
    )

    assert response.status_code == 201
    assert response.json()["business"]["name"] == "Test Supermarket"


def test_register_business_with_duplicate_email(client):
    payload = {
        "name": "Test Supermarket",
        "email": "test@example.com",
        "business_type": "Supermarket"
    }

    client.post("/businesses/", json=payload)
    response = client.post("/businesses/", json=payload)

    assert response.status_code == 409


def test_register_business_with_invalid_email(client):
    response = client.post(
        "/businesses/",
        json={
            "name": "Test Supermarket",
            "email": "invalid-email",
            "business_type": "Supermarket"
        }
    )

    assert response.status_code == 422


def test_register_business_with_short_name(client):
    response = client.post(
        "/businesses/",
        json={
            "name": "E",
            "email": "valid@example.com",
            "business_type": "Supermarket"
        }
    )

    assert response.status_code == 422
