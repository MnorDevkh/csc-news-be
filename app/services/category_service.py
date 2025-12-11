from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import models
from app.schemas.category_schema import CategoryCreate
from app.db.models.category_model import Category
from app.schemas import category_schema
# import Category
 
 
async def get_category_by_name(db: Session, name: str):
    result = await db.execute(select(Category).filter(Category.name == name))
    return result.scalars().first()


async def get_category_by_slug(db: Session, slug: str):
    result = await db.execute(select(Category).filter(Category.slug == slug))
    return result.scalars().first()


async def create_category(db: Session, category: CategoryCreate):
    existing_category = await get_category_by_name(db, category.name)
    if existing_category:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="Category with this name already exists")
    existing_slug = await get_category_by_slug(db, category.slug)
    if existing_slug:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="Category with this slug already exists")
    new_category = Category(**category.model_dump())
    db.add(new_category)
    await db.commit()
    await db.refresh(new_category)
    return new_category


async def get_categories(db: Session, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Category)
        .filter(models.Category.del_yn == 'n')
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


async def get_category(db: Session, category_id: str):
    result = await db.execute(
        select(models.Category).filter(models.Category.id == category_id, models.Category.del_yn == 'n')
    )
    category = result.scalars().first()
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category


async def update_category(db: Session, category_id: str, category: category_schema.CategoryUpdate):
    db_category = await get_category(db, category_id)
    update_data = category.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_category, key, value)
    await db.commit()
    await db.refresh(db_category)
    return db_category


async def delete_category(db: Session, category_id: str):
    db_category = await get_category(db, category_id)
    db_category.del_yn = 'y'
    await db.commit()
    await db.refresh(db_category)
    return db_category