from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel
from app.schemas.base_common_schema import BaseCommonSchema
from app.schemas.bible_schema import BibleSchema, BibleWithoutChapters

class ChapterBase(BaseCommonSchema):
    chapter_number: int
    title: Optional[str] = None
    summary: Optional[str] = None
    status: str = "active"
    code: Optional[str] = None
    audio_url: Optional[str] = None
    video_url: Optional[str] = None
    is_featured: bool = False
    order_index: Optional[str] = None
    bible_id: UUID

class ChapterCreate(ChapterBase):
    pass

class ChapterUpdate(BaseModel):
    chapter_number: Optional[int] = None
    title: Optional[str] = None
    summary: Optional[str] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None
    order_index: Optional[str] = None
    bible_id: Optional[UUID] = None

class VerseInChapter(BaseModel):
    id: UUID
    verse_number: int
    content: str
    status: str = "active"
    
    class Config:
        from_attributes = True

class ChapterSchema(ChapterBase):
    id: UUID
    bible: Optional[BibleWithoutChapters] = None
    verses: List[VerseInChapter] = []