import uuid
from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.models.base_common_model import BaseCommonModel
from sqlalchemy.dialects.postgresql import UUID
class Chapter(BaseCommonModel):
    __tablename__ = "chapters"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    chapter_number = Column(Integer, nullable=False)    
    title = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    thumbnail = Column(String(255), nullable=True)
    audio_url = Column(String(255), nullable=True)
    video_url = Column(String(255), nullable=True)
    summary = Column(Text, nullable=True)
    status = Column(String(20), default="active")
    code = Column(String(50), nullable=True)
    is_featured = Column(Boolean, default=False)
    order_index = Column(String(255), nullable=True)
    bible_id = Column(UUID(as_uuid=True), ForeignKey("bible.id"), nullable=False)
    bible = relationship("Bible", back_populates="chapters", lazy="selectin")
    verses = relationship("Verse", back_populates="chapter", cascade="all, delete-orphan")
