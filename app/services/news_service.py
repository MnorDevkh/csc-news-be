"""
News service for business logic operations
"""
from typing import List, Optional
from sqlalchemy.orm import Session

from app.db.models.news_model import News
from app.schemas.news_schema import NewsCreate, NewsUpdate
from app.utils.slugify import slugify

class NewsService:
    def __init__(self, db: Session):
        self.db = db

    def get(self, id: int) -> Optional[News]:
        return self.db.query(News).filter(News.id == id).first()

    def get_multi(self, skip: int = 0, limit: int = 100) -> List[News]:
        return self.db.query(News).offset(skip).limit(limit).all()

    def create(self, obj_in: NewsCreate, user_id: int) -> News:
        db_obj = News(
            title=obj_in.title,
            slug=slugify(obj_in.title),
            content=obj_in.content,
            author_id=user_id
        )
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def update(self, db_obj: News, obj_in: NewsUpdate) -> News:
        update_data = obj_in.dict(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        self.db.add(db_obj)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def remove(self, id: int) -> News:
        obj = self.db.query(News).get(id)
        self.db.delete(obj)
        self.db.commit()
        return obj