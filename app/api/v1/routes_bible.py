from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_client_ip

from app.schemas.bible_schema import BibleSchema, BibleCreate, BibleUpdate

from app.services import bible_service

router = APIRouter(tags=["Bible"])


@router.get("")
async def list_bibles(
    skip: int = 0,
    limit: int = 100,
    language: Optional[str] = None,
    type: Optional[str] = None,
    order_by: str = "bible_number",
    db: Session = Depends(get_db)
):
    return await bible_service.get_bibles(db, skip=skip, limit=limit, language=language, type=type, order_by=order_by)

@router.get("/types")
async def list_types(
    db: Session = Depends(get_db)
):
    return await bible_service.get_types(db)

@router.get("/{bible_id}", response_model=BibleSchema)
async def get_bible(
    bible_id: UUID,
    db: Session = Depends(get_db)
):
    return await bible_service.get_bible(db, bible_id)

@router.post("/", response_model=BibleSchema, status_code=status.HTTP_201_CREATED)
async def create_bible(
    payload: BibleCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await bible_service.create_bible(db, payload, client_ip=ip)

@router.put("/{bible_id}", response_model=BibleSchema)
async def update_bible(
    bible_id: UUID,
    payload: BibleUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    return await bible_service.update_bible(db, bible_id, payload, client_ip=ip)

@router.delete("/{bible_id}")
async def delete_bible(
    bible_id: UUID,
    request: Request,
    db: Session = Depends(get_db)
):
    ip = get_client_ip(request)
    await bible_service.delete_bible(db, bible_id, client_ip=ip)
    return {"detail": "Bible deleted successfully"}
