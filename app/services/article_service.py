from typing import List, Optional
import math
from fastapi import HTTPException, status
from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload
from uuid import UUID

from app.db.models.article_model import Article
from app.schemas.article_schema import ArticleCreate, ArticleUpdate
from app.utils.audit_utils import stamp_create, stamp_update, stamp_delete
from app.utils.slugify import slugify


async def get_articles(db: Session, skip: int = 0, limit: int = 100):
    query = select(Article).options(selectinload(Article.category)).filter(Article.del_yn == 'N')
    count_query = select(func.count()).select_from(Article).filter(Article.del_yn == 'N')
    total_elements = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(query.offset(skip).limit(limit))
    return {
        "items": result.scalars().all(),
        "page_index": (skip // limit) + 1 if limit > 0 else 1,
        "page_size": limit,
        "total_pages": math.ceil(total_elements / limit) if limit > 0 else 0,
        "total_elements": total_elements
    }


async def get_article_by_id(db: Session, article_id: UUID) -> Optional[Article]:
    result = await db.execute(
        select(Article).options(selectinload(Article.category)).filter(Article.id == article_id, Article.del_yn == 'N')
    )
    return result.scalars().first()

async def get_articale_by_category(db: Session, category_id: UUID, skip: int = 0, limit: int = 100):
    query = select(Article).options(selectinload(Article.category)).filter(Article.category_id == category_id, Article.del_yn == 'N')
    count_query = select(func.count()).select_from(Article).filter(Article.category_id == category_id, Article.del_yn == 'N')
    
    total_elements = (await db.execute(count_query)).scalar() or 0
    result = await db.execute(query.offset(skip).limit(limit))
    
    return {
        "items": result.scalars().all(),
        "page_index": (skip // limit) + 1 if limit > 0 else 1,
        "page_size": limit,
        "total_pages": math.ceil(total_elements / limit) if limit > 0 else 0,
        "total_elements": total_elements
    }


async def get_article_by_slug(db: Session, slug: str) -> Optional[Article]:
    result = await db.execute(select(Article).options(selectinload(Article.category)).filter(Article.slug == slug))
    return result.scalars().first()


async def create_article(db: Session, article_data: ArticleCreate):
    article_dict = article_data.model_dump()
    if not article_dict.get("slug"):
        article_dict["slug"] = slugify(article_dict["title"])

    existing_slug = await get_article_by_slug(db, article_dict["slug"])
    if existing_slug:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Article with this slug already exists")

    new_article = Article(**article_dict)
    # stamp_create(article, user_id=user_id, ip=client_ip)
    db.add(new_article)
    await db.commit()
    await db.refresh(new_article)
    await db.refresh(new_article, attribute_names=["category"])
    return new_article


async def update_article(db: Session, article: Article, update_data: ArticleUpdate, user_id: Optional[int], client_ip: Optional[str]) -> Article:
    update_dict = update_data.model_dump(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(article, field, value)
    stamp_update(article, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(article)
    await db.refresh(article, attribute_names=["category"])
    return article


async def soft_delete_article(db: Session, article: Article, user_id: Optional[int], client_ip: Optional[str]) -> Article:
    stamp_delete(article, user_id=user_id, ip=client_ip)
    await db.commit()
    await db.refresh(article)
    await db.refresh(article, attribute_names=["category"])
    return article
