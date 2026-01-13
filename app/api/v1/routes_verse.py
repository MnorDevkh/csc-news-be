
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_client_ip

from app.schemas.verse_schema import VerseSchema, VerseCreate, VerseUpdate

from app.services import verse_service
router = APIRouter()

# --- Verse Endpoints ---

@router.get("")
async def list_verses(
    skip: int = 0,
    limit: int = 100,
    chapter_id: Optional[UUID] = None,
    language: Optional[str] = None,
    order_by: str = "verse_number",
    db: Session = Depends(get_db)
):
    return await verse_service.get_verses(db, skip=skip, limit=limit, chapter_id=chapter_id, language=language, order_by=order_by)

@router.get("/{verse_id}", response_model=VerseSchema)
async def get_verse(
    verse_id: UUID,
    db: Session = Depends(get_db)
):
    return await verse_service.get_verse(db, verse_id)

@router.post("", response_model=VerseSchema, status_code=status.HTTP_201_CREATED)
async def create_verse(
    payload: VerseCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await verse_service.create_verse(db, payload, client_ip=ip)

@router.put("/{verse_id}", response_model=VerseSchema)
async def update_verse(
    verse_id: UUID,
    payload: VerseUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await verse_service.update_verse(db, verse_id, payload, client_ip=ip)

@router.delete("/{verse_id}")
async def delete_verse(
    verse_id: UUID,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    await verse_service.delete_verse(db, verse_id, client_ip=ip)
    return {"detail": "Verse deleted successfully"}