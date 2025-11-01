"""Test utilities"""
import random
import string
from typing import Dict
from fastapi.testclient import TestClient

from app.core.config import settings

def random_lower_string() -> str:
    """Generate a random lowercase string"""
    return "".join(random.choices(string.ascii_lowercase, k=32))

def random_email() -> str:
    """Generate a random email"""
    return f"{random_lower_string()}@{random_lower_string()}.com"

def get_superuser_token_headers(client: TestClient) -> Dict[str, str]:
    """Get superuser token headers"""
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/auth/login", data=login_data)
    tokens = r.json()
    auth_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers