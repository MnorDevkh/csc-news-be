"""
News article routes for CRUD operations
"""
from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_current_user
from app.schemas.news_schema import NewsCreate, NewsUpdate, News
from app.services.news_service import NewsService
from app.db.models.user_model import User

router = APIRouter()

@router.get("/", response_model=List[News])
async def list_news(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 10
) -> Any:
    """
    Retrieve news articles
    """
    news_service = NewsService(db)
    news = news_service.get_multi(skip=skip, limit=limit)
    return news

@router.post("/", response_model=News)
async def create_news(
    *,
    db: Session = Depends(get_db),
    news_in: NewsCreate,
    current_user: User = Depends(get_current_user)
) -> Any:
    """
    Create new news article
    """
    news_service = NewsService(db)
    news = news_service.create(obj_in=news_in, user_id=current_user.id)
    return news

@router.get("/{news_id}", response_model=News)
async def get_news(
    *,
    db: Session = Depends(get_db),
    news_id: int
) -> Any:
    """
    Get news article by ID
    """
    news_service = NewsService(db)
    news = news_service.get(id=news_id)
    if not news:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="News article not found"
        )
    return news

@router.put("/{news_id}", response_model=News)
async def update_news(
    *,
    db: Session = Depends(get_db),
    news_id: int,
    news_in: NewsUpdate,
    current_user: User = Depends(get_current_user)
) -> Any:
    """
    Update news article
    """
    news_service = NewsService(db)
    news = news_service.get(id=news_id)
    if not news:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="News article not found"
        )
    if news.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    news = news_service.update(db_obj=news, obj_in=news_in)
    return news

@router.delete("/{news_id}")
async def delete_news(
    *,
    db: Session = Depends(get_db),
    news_id: int,
    current_user: User = Depends(get_current_user)
) -> Any:
    """
    Delete news article
    """
    news_service = NewsService(db)
    news = news_service.get(id=news_id)
    if not news:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="News article not found"
        )
    if news.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    news = news_service.remove(id=news_id)
    return {"status": "success"}