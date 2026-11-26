from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base

class TryOnResult(Base):
    __tablename__ = "try_on_results"

    id = Column(Integer, primary_key=True, index=True)
    recommendation_id = Column(Integer, ForeignKey("recommendations.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    original_image_id = Column(Integer, ForeignKey("user_images.id", ondelete="CASCADE"), nullable=False, index=True)
    braid_style_id = Column(Integer, ForeignKey("braid_styles.id", ondelete="CASCADE"), nullable=False, index=True)
    result_image_url = Column(String(500), nullable=True)
    status = Column(String(50), nullable=False, default="pending")
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    completed_at = Column(DateTime, nullable=True)

    # Relationships
    recommendation = relationship("Recommendation", back_populates="try_on_result")
    original_image = relationship("UserImage")
    braid_style = relationship("BraidStyle")
