from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class FaceAnalysis(Base):
    __tablename__ = "face_analyses"

    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("user_images.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    face_shape = Column(String(50), nullable=False)
    confidence = Column(Float, nullable=False)
    model_version = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    image = relationship("UserImage", back_populates="face_analysis")
