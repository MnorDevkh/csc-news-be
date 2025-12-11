from pydantic import BaseModel
from typing import Optional
from datetime import datetime

from .user_schema import User


# Shared properties
class NewsBase(BaseModel):
    title: str
    content: Optional[str] = None


# Properties to receive on item creation
class NewsCreate(NewsBase):
    pass


# Properties to receive on item update
class NewsUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


# Properties shared by models stored in DB
class NewsInDBBase(NewsBase):
    id: int
    slug: str
    author_id: int
    created_at: datetime
    published_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Properties to return to client
class News(NewsInDBBase):
    author: User