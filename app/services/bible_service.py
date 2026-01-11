from typing import List, Optional
from uuid import UUID
import math
from fastapi import HTTPException, status
from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload

from app.db.models.bible_model import Bible
from app.schemas.bible_schema import BibleCreate, BibleUpdate
from app.utils.slugify import slugify
from app.utils.audit_utils import stamp_create, stamp_update, stamp_delete


async def get_bibles(db: Session, skip: int = 0, limit: int = 100, language: Optional[str] = None, type: Optional[str] = None, order_by: str = "bible_number"):
    query = select(Bible).filter(Bible.del_yn == 'N')
    count_query = select(func.count()).select_from(Bible).filter(Bible.del_yn == 'N')
    
    if language:
        query = query.filter(Bible.language == language)
        count_query = count_query.filter(Bible.language == language)
    
    if type:
        query = query.filter(Bible.type == type)
        count_query = count_query.filter(Bible.type == type)
    
    if order_by and hasattr(Bible, order_by):
        query = query.order_by(getattr(Bible, order_by))
    
    total_elements = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(query.offset(skip).limit(limit))
    return {
        "items": result.scalars().all(),
        "page_index": (skip // limit) + 1 if limit > 0 else 1,
        "page_size": limit,
        "total_pages": math.ceil(total_elements / limit) if limit > 0 else 0,
        "total_elements": total_elements
    }


async def get_types(db: Session):
    query = select(Bible.type).filter(Bible.del_yn == 'N').distinct()
    result = await db.execute(query)
    return [t for t in result.scalars().all() if t]


async def get_bible(db: Session, bible_id: UUID) -> Optional[Bible]:
    result = await db.execute(
        select(Bible).options(selectinload(Bible.chapters)).filter(Bible.id == bible_id, Bible.del_yn == 'N')
    )
    bible = result.scalars().first()
    if not bible:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bible not found")
    return bible


async def get_bible_by_slug(db: Session, slug: str) -> Optional[Bible]:
    result = await db.execute(
        select(Bible).filter(Bible.slug == slug, Bible.del_yn == 'N')
    )
    return result.scalars().first()


async def create_bible(db: Session, bible: BibleCreate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Bible:
    bible_data = bible.model_dump()
    if not bible_data.get("slug"):
        bible_data["slug"] = slugify(bible_data["name"])

    existing_slug = await get_bible_by_slug(db, bible_data["slug"])
    if existing_slug:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Bible with this slug already exists")

    new_bible = Bible(**bible_data)
    stamp_create(new_bible, user_id=user_id, ip=client_ip)
    db.add(new_bible)
    await db.commit()
    await db.refresh(new_bible)
    return new_bible


async def update_bible(db: Session, bible_id: UUID, bible_update: BibleUpdate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Bible:
    db_bible = await get_bible(db, bible_id)
    update_data = bible_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_bible, field, value)
    # stamp_update(db_bible, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(db_bible)
    return db_bible


async def delete_bible(db: Session, bible_id: UUID, user_id: Optional[int] = None, client_ip: Optional[str] = None):
    db_bible = await get_bible(db, bible_id)
    # stamp_delete(db_bible, user_id=user_id, ip=client_ip)
    db_bible.del_yn = 'y'
    await db.commit()
    await db.refresh(db_bible)
    return db_bible