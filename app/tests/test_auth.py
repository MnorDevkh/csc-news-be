"""
Tests for authentication routes
"""
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.core.config import settings
from app.tests.utils.utils import random_email, random_lower_string

client = TestClient(app)

def test_get_access_token() -> None:
    """Test getting access token"""
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/auth/login", data=login_data)
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]

def test_register_user() -> None:
    """Test user registration"""
    data = {
        "email": random_email(),
        "password": random_lower_string(),
        "full_name": random_lower_string(),
    }
    r = client.post(
        f"{settings.API_V1_STR}/auth/register",
        json=data,
    )
    assert 200 <= r.status_code < 300
    created_user = r.json()
    assert created_user["email"] == data["email"]
    assert "id" in created_user