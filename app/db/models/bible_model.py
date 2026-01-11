import uuid
from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.models.base_common_model import BaseCommonModel
from sqlalchemy.dialects.postgresql import UUID
class Bible(BaseCommonModel):
    __tablename__ = "bible"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text, nullable=True)
    thumbnail = Column(String(255), nullable=True)
    type = Column(String(255), nullable=True)
    code = Column(String(50), nullable=True)
    audio_url = Column(String(255), nullable=True)
    video_url = Column(String(255), nullable=True)
    language = Column(String(255), nullable=True)
    status = Column(String(20), default="active")
    is_featured = Column(Boolean, default=False)
    order_index = Column(String(255), nullable=True)

    chapters = relationship("Chapter", back_populates="bible", cascade="all, delete-orphan")