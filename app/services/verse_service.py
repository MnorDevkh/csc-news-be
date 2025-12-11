from typing import List, Optional
from uuid import UUID
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.verse_model import Verse
from app.schemas.verse_schema import VerseCreate, VerseUpdate
from app.utils.audit_utils import stamp_create, stamp_update, stamp_delete


async def get_verses(db: Session, skip: int = 0, limit: int = 100, chapter_id: Optional[UUID] = None) -> List[Verse]:
    query = select(Verse).options(selectinload(Verse.chapter)).filter(Verse.del_yn == 'n')
    if chapter_id:
        query = query.filter(Verse.chapter_id == chapter_id)
        
    result = await db.execute(query.offset(skip).limit(limit))
    return result.scalars().all()


async def get_verse(db: Session, verse_id: UUID) -> Optional[Verse]:
    result = await db.execute(
        select(Verse).options(selectinload(Verse.chapter)).filter(Verse.id == verse_id, Verse.del_yn == 'n')
    )
    verse = result.scalars().first()
    if not verse:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Verse not found")
    return verse


async def create_verse(db: Session, verse: VerseCreate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Verse:
    verse_data = verse.model_dump()
    new_verse = Verse(**verse_data)
    stamp_create(new_verse, user_id=user_id, ip=client_ip)
    db.add(new_verse)
    await db.commit()
    await db.refresh(new_verse)
    await db.refresh(new_verse, attribute_names=["chapter"])
    return new_verse


async def update_verse(db: Session, verse_id: UUID, verse_update: VerseUpdate, user_id: Optional[int] = None, client_ip: Optional[str] = None) -> Verse:
    db_verse = await get_verse(db, verse_id)
    update_data = verse_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_verse, field, value)
    stamp_update(db_verse, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(db_verse)
    return db_verse


async def delete_verse(db: Session, verse_id: UUID, user_id: Optional[int] = None, client_ip: Optional[str] = None):
    db_verse = await get_verse(db, verse_id)
    stamp_delete(db_verse, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(db_verse)
    return db_verse