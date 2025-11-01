"""Create test fixtures for news articles"""
import random
import string
from typing import Optional

from sqlalchemy.orm import Session

from app.db.models.news_model import News
from app.schemas.news_schema import NewsCreate
from app.tests.utils.user import create_random_user

def create_random_news(
    db: Session, *, user_id: Optional[int] = None
) -> News:
    """Create a random news article"""
    if user_id is None:
        user = create_random_user(db)
        user_id = user.id
    
    title = "".join(random.choices(string.ascii_lowercase, k=32))
    content = "".join(random.choices(string.ascii_lowercase, k=128))
    news_in = NewsCreate(title=title, content=content)
    
    db_obj = News(**news_in.dict(), user_id=user_id)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj