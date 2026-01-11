from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel
from app.schemas.base_common_schema import BaseCommonSchema

class BibleBase(BaseCommonSchema):
    name: str
    slug: Optional[str] = None
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    type: Optional[str] = None
    language: Optional[str] = None
    audio_url: Optional[str] = None
    video_url: Optional[str] = None
    status: str = "active"
    is_featured: bool = False
    order_index: Optional[str] = None

class BibleCreate(BibleBase):
    pass

class BibleUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    type: Optional[str] = None
    language: Optional[str] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None
    order_index: Optional[str] = None

class ChapterInBible(BaseModel):
    id: UUID
    chapter_number: int
    title: Optional[str] = None
    summary: Optional[str] = None
    status: str = "active"
    is_featured: bool = False
    
    class Config:
        from_attributes = True

class BibleSchema(BibleBase):
    id: UUID
    chapters: List[ChapterInBible] = []

class BibleWithoutChapters(BibleBase):
    id: UUID