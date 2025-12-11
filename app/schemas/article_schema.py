from typing import Optional
from datetime import datetime
from pydantic import BaseModel
from uuid import UUID

from app.schemas.base_common_schema import BaseCommonSchema
from app.schemas.category_schema import CategorySchema


class ArticleBase(BaseCommonSchema):
    title: str
    slug: Optional[str] = None
    content: str
    excerpt: Optional[str] = None

    category_id: UUID
    thumbnail: Optional[str] = None
    gallery: Optional[str] = None

    status: str = "draft"
    is_featured: bool = False
    priority: int = 0

    reading_time: int = 1
    view_count: int = 0
    like_count: int = 0
    dislike_count: int = 0

    tags: Optional[str] = None

    publish_at: Optional[datetime] = None
    scheduled_at: Optional[datetime] = None

    # SEO
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keywords: Optional[str] = None


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    content: Optional[str] = None
    excerpt: Optional[str] = None
    category_id: Optional[UUID] = None
    thumbnail: Optional[str] = None
    gallery: Optional[str] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None
    priority: Optional[int] = None
    reading_time: Optional[int] = None
    view_count: Optional[int] = None
    like_count: Optional[int] = None
    dislike_count: Optional[int] = None
    tags: Optional[str] = None
    publish_at: Optional[datetime] = None
    scheduled_at: Optional[datetime] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keywords: Optional[str] = None


class ArticleSchema(ArticleBase):
    id: UUID
    category: Optional[CategorySchema] = None
