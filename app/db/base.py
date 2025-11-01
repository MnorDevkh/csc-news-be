from sqlalchemy.orm import declarative_base

# This Base will be used by all models
Base = declarative_base()

# You can also import all your models here to ensure they are registered with SQLAlchemy's metadata
# from app.db.models.user_model import User
# from app.db.models.news_model import News