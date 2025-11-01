"""
Tests for news routes
"""
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.core.config import settings
from app.tests.utils.utils import get_superuser_token_headers
from app.tests.utils.news import create_random_news

client = TestClient(app)

def test_create_news(
    client: TestClient, superuser_token_headers: dict
) -> None:
    """Test creating a news article"""
    data = {
        "title": "Test news",
        "content": "Test content",
    }
    response = client.post(
        f"{settings.API_V1_STR}/news/",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == data["title"]
    assert content["content"] == data["content"]
    assert "id" in content

def test_read_news(
    client: TestClient, superuser_token_headers: dict, db: Session
) -> None:
    """Test reading a news article"""
    news = create_random_news(db)
    response = client.get(
        f"{settings.API_V1_STR}/news/{news.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == news.title
    assert content["content"] == news.content
    assert content["id"] == news.id