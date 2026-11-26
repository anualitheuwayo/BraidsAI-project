from datetime import datetime

from pydantic import BaseModel, ConfigDict


class RecommendationResponse(BaseModel):
    id: int
    user_id: int
    image_id: int
    face_analysis_id: int
    braid_style_id: int
    rank: int
    score: float
    reason: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)