from typing import Optional
from uuid import UUID
from pydantic import BaseModel
from app.schemas.base_common_schema import BaseCommonSchema
from app.schemas.chapter_schema import ChapterSchema

class VerseBase(BaseCommonSchema):
    verse_number: int
    content: str
    status: str = "active"
    is_featured: bool = False
    order_index: Optional[str] = None
    chapter_id: UUID

class VerseCreate(VerseBase):
    pass

class VerseUpdate(BaseModel):
    verse_number: Optional[int] = None
    content: Optional[str] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None
    order_index: Optional[str] = None
    chapter_id: Optional[UUID] = None

class VerseSchema(VerseBase):
    id: UUID
    chapter: Optional[ChapterSchema] = None