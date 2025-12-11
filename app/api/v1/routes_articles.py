from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
from app.deps import get_client_ip
from app.database import get_db
from app.schemas.article_schema import ArticleCreate, ArticleUpdate, ArticleSchema

from app.services import article_service

router = APIRouter(prefix="/articles", tags=["Articles"])


@router.get("/", response_model=List[ArticleSchema])
async def list_articles(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return await article_service.get_articles(db, skip=skip, limit=limit)


@router.get("/{article_id}", response_model=ArticleSchema)
async def get_article(article_id: UUID, db: Session = Depends(get_db)):
    article = await article_service.get_article_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article

@router.get("/category/{category_id}", response_model=List[ArticleSchema])
async def get_articles_by_category(category_id: UUID, skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    articles = await article_service.get_articale_by_category(db, category_id, skip=skip, limit=limit)
    return articles

@router.post("/", response_model=ArticleSchema)
async def create_article(payload: ArticleCreate, db: Session = Depends(get_db)):
    # ip = get_client_ip(request)
    return await article_service.create_article(db, payload)


@router.put("/{article_id}", response_model=ArticleSchema)
async def update_article(
    article_id: UUID,
    payload: ArticleUpdate,
    request: Request,
    db: Session = Depends(get_db),
):
    ip = get_client_ip(request)
    article = await article_service.get_article_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    return await article_service.update_article(db, article, payload, user_id=None, client_ip=ip)


@router.delete("/{article_id}")
async def delete_article(
    article_id: UUID,
    request: Request,
    db: Session = Depends(get_db),
):
    ip = get_client_ip(request)
    article = await article_service.get_article_by_id(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    await article_service.soft_delete_article(db, article, user_id=None, client_ip=ip)
    return {"detail": "Article deleted successfully"}
