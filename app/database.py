from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+asyncpg://postgres:123@localhost:5432/csc_news_db"

engine = create_async_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_db():
    async with SessionLocal() as session:
        yield session

async def init_db():
    # import all models here so they are registered with Base
    from app.db.models.category_model import Category
    from app.db.models.user_model import User
    from app.db.models.news_model import News
    from app.db.models.article_model import Article
    from app.db.models.bible_model import Bible
    from app.db.models.chapter_modal import Chapter
    from app.db.models.verse_model import Verse
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
