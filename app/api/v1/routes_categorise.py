from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import category_schema
from app.services import category_service

router = APIRouter(prefix="/api/v1/categories", tags=["Categories"])


@router.post("/", response_model=category_schema.CategoryBase)
async def create_category(category: category_schema.CategoryCreate, db: Session = Depends(get_db)):
    # The service layer already handles these checks, so they can be removed from the router.
    new_category = await category_service.create_category(db=db, category=category)
    return new_category


@router.get("/", response_model=List[category_schema.CategoryBase])
async def read_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    categories = await category_service.get_categories(db, skip=skip, limit=limit)
    return categories


@router.get("/{category_id}", response_model=category_schema.CategoryBase)
async def read_category(category_id: str, db: Session = Depends(get_db)):
    # The service now raises HTTPException on not found, so no need to check for None.
    db_category = await category_service.get_category(db, category_id=category_id)
    return db_category


@router.put("/{category_id}", response_model=category_schema.CategoryBase)
async def update_category(category_id: str, category: category_schema.CategoryUpdate, db: Session = Depends(get_db)):
    # The service now raises HTTPException on not found, so no need to check for None.
    db_category = await category_service.update_category(db, category_id=category_id, category=category)
    return db_category


@router.delete("/{category_id}", status_code=status.HTTP_200_OK)
async def delete_category(category_id: str, db: Session = Depends(get_db)):
    # The service now raises HTTPException on not found, so no need to check for None.
    await category_service.delete_category(db, category_id=category_id)
    return {"message": "Category successfully deleted"}