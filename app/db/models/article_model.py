from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.models.base_common_model import BaseCommonModel
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone
import uuid
class Article(BaseCommonModel):
    __tablename__ = "articles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # main fields
    title = Column(String(300), nullable=False)
    slug = Column(String(350), unique=True, index=True)
    content = Column(Text, nullable=False)
    excerpt = Column(Text, nullable=True)

    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False)
    category = relationship("Category")

    thumbnail = Column(String(255), nullable=True)
    gallery = Column(Text, nullable=True)

    status = Column(String(20), default="draft")
    is_featured = Column(Boolean, default=False)
    priority = Column(Integer, default=0)

    reading_time = Column(Integer, default=1)
    view_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    dislike_count = Column(Integer, default=0)

    tags = Column(String(255), nullable=True)

    publish_at = Column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))
    scheduled_at = Column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))

    # SEO
    meta_title = Column(String(255), nullable=True)
    meta_description = Column(Text, nullable=True)
    meta_keywords = Column(String(255), nullable=True)
