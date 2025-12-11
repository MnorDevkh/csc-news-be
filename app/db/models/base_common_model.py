from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base

# Base = declarative_base()

class BaseCommonModel(Base):
    __abstract__ = True

    create_id = Column(Integer)
    create_ip = Column(String)
    create_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    mod_id = Column(Integer)
    mod_ip = Column(String)
    mod_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc),onupdate=lambda: datetime.now(timezone.utc))
    del_yn = Column(String(1) , default = "n")
    del_id = Column(Integer)
    del_ip = Column(String)
    del_at = Column(DateTime(timezone=True))