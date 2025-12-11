from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas import user_schema
from app.services import user_service
from app.database import get_db

router = APIRouter()


@router.post("/", response_model=user_schema.User)
async def create_user(user: user_schema.UserCreate, db: Session = Depends(get_db)):
    # You can add logic here to check if user already exists
    db_user = await user_service.create_user(db=db, user=user)
    return db_user