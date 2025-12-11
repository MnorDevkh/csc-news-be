from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.models.base_common_model import BaseCommonModel
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid

class Verse(BaseCommonModel):
    __tablename__ = "verses"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    verse_number = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    status = Column(String(20), default="active")
    is_featured = Column(Boolean, default=False)
    order_index = Column(String(255), nullable=True)

    chapter_id = Column(UUID(as_uuid=True), ForeignKey("chapters.id"), nullable=False)
    chapter = relationship("Chapter", back_populates="verses")