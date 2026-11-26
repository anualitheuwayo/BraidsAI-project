from datetime import datetime

from pydantic import BaseModel, ConfigDict


class FaceAnalysisResponse(BaseModel):
    id: int
    image_id: int
    face_shape: str
    confidence: float
    model_version: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
    