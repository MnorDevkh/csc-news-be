"""
Initial data for the database
"""
import logging

from app.db.session import get_db, engine
from app.db.base import Base
from app.db.models import User, News  # noqa
from app.schemas.user_schema import UserCreate
from app.services.user_service import UserService
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_db() -> None:
    """
    Initialize the database
    """
    db = next(get_db())

    # Create all tables
    Base.metadata.create_all(bind=engine)

    user_service = UserService(db)
    user = user_service.get_by_email(email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            full_name="Super User",
        )
        user = user_service.create_user(user_in, is_superuser=True)
        logger.info("Superuser created")
    else:
        logger.info("Superuser already exists")

if __name__ == "__main__":
    logger.info("Creating initial data")
    init_db()
    logger.info("Initial data created")