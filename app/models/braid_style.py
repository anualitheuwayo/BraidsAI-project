from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, Text
from database import Base

class BraidStyle(Base):
    __tablename__ = "braid_styles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    image_url = Column(String(500), nullable=True)
    difficulty = Column(String(50), nullable=True)
    maintenance_level = Column(String(50), nullable=True)
    length_requirement = Column(String(50), nullable=True)
    face_shape_tags = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
