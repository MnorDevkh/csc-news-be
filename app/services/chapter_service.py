from typing import List, Optional
from uuid import UUID
import math
from fastapi import HTTPException, status
from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload

from app.db.models.chapter_modal import Chapter
from app.db.models.bible_model import Bible
from app.schemas.chapter_schema import ChapterCreate, ChapterUpdate
from app.utils.audit_utils import stamp_create, stamp_update, stamp_delete


async def get_chapters(db: Session, skip: int = 0, limit: int = 100, bible_id: Optional[UUID] = None, language: Optional[str] = None, order_by: str = "chapter_number"):
    query = select(Chapter).options(selectinload(Chapter.bible)).filter(Chapter.del_yn == 'N')
    count_query = select(func.count()).select_from(Chapter).filter(Chapter.del_yn == 'N')

    if bible_id:
        query = query.filter(Chapter.bible_id == bible_id)
        count_query = count_query.filter(Chapter.bible_id == bible_id)
    
    if language:
        query = query.join(Chapter.bible).filter(Bible.language == language)
        count_query = count_query.join(Chapter.bible).filter(Bible.language == language)
    
    if order_by and hasattr(Chapter, order_by):
        query = query.order_by(getattr(Chapter, order_by))
    
    total_elements = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(query.offset(skip).limit(limit))
    return {
        "items": result.scalars().all(),
        "page_index": (skip // limit) + 1 if limit > 0 else 1,
        "page_size": limit,
        "total_pages": math.ceil(total_elements / limit) if limit > 0 else 0,
        "total_elements": total_elements
    }


async def get_chapter(db: Session, chapter_id: UUID) -> Optional[Chapter]:
    result = await db.execute(
        select(Chapter).options(
            selectinload(Chapter.bible),
            selectinload(Chapter.verses)
        ).filter(Chapter.id == chapter_id, Chapter.del_yn == 'N')
    )
    chapter = result.scalars().first()
    if not chapter:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chapter not found")
    return chapter


async def create_chapter(db: Session, chapter: ChapterCreate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Chapter:
    chapter_data = chapter.model_dump()
    new_chapter = Chapter(**chapter_data)
    stamp_create(new_chapter, user_id=user_id, ip=client_ip)
    db.add(new_chapter)
    await db.commit()
    await db.refresh(new_chapter)
    await db.refresh(new_chapter, attribute_names=["bible"])
    return new_chapter


async def update_chapter(db: Session, chapter_id: UUID, chapter_update: ChapterUpdate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Chapter:
    db_chapter = await get_chapter(db, chapter_id)
    update_data = chapter_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_chapter, field, value)
    stamp_update(db_chapter, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(db_chapter)
    return db_chapter


async def delete_chapter(db: Session, chapter_id: UUID, user_id: Optional[int] = None, client_ip: Optional[str] = None):
    db_chapter = await get_chapter(db, chapter_id)
    stamp_delete(db_chapter, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(db_chapter)
    return db_chapter