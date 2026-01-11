from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_client_ip

from app.schemas.chapter_schema import ChapterSchema, ChapterCreate, ChapterUpdate

from app.services import chapter_service, verse_service
router = APIRouter()

@router.get("")
async def list_chapters(
    skip: int = 0,
    limit: int = 100,
    bible_id: Optional[UUID] = None,
    language: Optional[str] = None,
    order_by: str = "chapter_number",
    db: Session = Depends(get_db)
):
    return await chapter_service.get_chapters(db, skip=skip, limit=limit, bible_id=bible_id, language=language, order_by=order_by)

@router.get("/{chapter_id}", response_model=ChapterSchema)
async def get_chapter(
    chapter_id: UUID,
    db: Session = Depends(get_db)
):
    return await chapter_service.get_chapter(db, chapter_id)

@router.post("", response_model=ChapterSchema, status_code=status.HTTP_201_CREATED)
async def create_chapter(
    payload: ChapterCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await chapter_service.create_chapter(db, payload, client_ip=ip)

@router.put("/{chapter_id}", response_model=ChapterSchema)
async def update_chapter(
    chapter_id: UUID,
    payload: ChapterUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await chapter_service.update_chapter(db, chapter_id, payload, client_ip=ip)

@router.delete("/{chapter_id}")
async def delete_chapter(
    chapter_id: UUID,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    await chapter_service.delete_chapter(db, chapter_id, client_ip=ip)
    return {"detail": "Chapter deleted successfully"}
