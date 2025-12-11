from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_client_ip

from app.schemas.chapter_schema import ChapterSchema, ChapterCreate, ChapterUpdate

from app.services import chapter_service, verse_service
router = APIRouter(tags=["Bible"])

@router.get("/chapters", response_model=List[ChapterSchema])
async def list_chapters(
    skip: int = 0,
    limit: int = 100,
    bible_id: Optional[UUID] = None,
    db: Session = Depends(get_db)
):
    return await chapter_service.get_chapters(db, skip=skip, limit=limit, bible_id=bible_id)

@router.get("/chapters/{chapter_id}", response_model=ChapterSchema)
async def get_chapter(
    chapter_id: UUID,
    db: Session = Depends(get_db)
):
    return await chapter_service.get_chapter(db, chapter_id)

@router.post("/chapters", response_model=ChapterSchema, status_code=status.HTTP_201_CREATED)
async def create_chapter(
    payload: ChapterCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await chapter_service.create_chapter(db, payload, client_ip=ip)

@router.put("/chapters/{chapter_id}", response_model=ChapterSchema)
async def update_chapter(
    chapter_id: UUID,
    payload: ChapterUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await chapter_service.update_chapter(db, chapter_id, payload, client_ip=ip)

@router.delete("/chapters/{chapter_id}")
async def delete_chapter(
    chapter_id: UUID,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    await chapter_service.delete_chapter(db, chapter_id, client_ip=ip)
    return {"detail": "Chapter deleted successfully"}
