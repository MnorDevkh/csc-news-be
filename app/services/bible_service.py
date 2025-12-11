from typing import List, Optional
from uuid import UUID
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.bible_model import Bible
from app.schemas.bible_schema import BibleCreate, BibleUpdate
from app.utils.slugify import slugify
from app.utils.audit_utils import stamp_create, stamp_update, stamp_delete


async def get_bibles(db: Session, skip: int = 0, limit: int = 100) -> List[Bible]:
    result = await db.execute(
        select(Bible).filter(Bible.del_yn == 'n').offset(skip).limit(limit)
    )
    return result.scalars().all()


async def get_bible(db: Session, bible_id: UUID) -> Optional[Bible]:
    result = await db.execute(
        select(Bible).filter(Bible.id == bible_id, Bible.del_yn == 'n')
    )
    bible = result.scalars().first()
    if not bible:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bible not found")
    return bible


async def get_bible_by_slug(db: Session, slug: str) -> Optional[Bible]:
    result = await db.execute(
        select(Bible).filter(Bible.slug == slug, Bible.del_yn == 'n')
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