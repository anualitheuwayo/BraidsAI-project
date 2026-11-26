from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship
from database import Base

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    image_id = Column(Integer, ForeignKey("user_images.id", ondelete="CASCADE"), nullable=False, index=True)
    face_analysis_id = Column(Integer, ForeignKey("face_analyses.id", ondelete="CASCADE"), nullable=False, index=True)
    braid_style_id = Column(Integer, ForeignKey("braid_styles.id", ondelete="CASCADE"), nullable=False, index=True)
    rank = Column(Integer, nullable=False)
    score = Column(Float, nullable=False)
    reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="recommendations")
    image = relationship("UserImage", back_populates="recommendations")
    face_analysis = relationship("FaceAnalysis")
    braid_style = relationship("BraidStyle")
    try_on_result = relationship("TryOnResult", back_populates="recommendation", uselist=False, cascade="all, delete-orphan")
