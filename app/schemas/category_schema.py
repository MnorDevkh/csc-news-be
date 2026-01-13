from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel
from uuid import UUID

from app.schemas.base_common_schema import BaseCommonSchema


class CategoryBase(BaseCommonSchema):
    name: str
    slug: Optional[str] = None
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    parent_id: Optional[int] = None
    order_no: int = 0
    status: str = "active"
    is_featured: bool = False
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keywords: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    parent_id: Optional[int] = None
    order_no: Optional[int] = None
    status: Optional[str] = None
    is_featured: Optional[bool] = None
    meta_title: Optional[str] = None
    meta_description: Optional[str] = None
    meta_keywords: Optional[str] = None

class CategorySchema(CategoryBase):
    id: UUID
    children: Optional[List['CategorySchema']] = None