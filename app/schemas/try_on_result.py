from datetime import datetime

from pydantic import BaseModel, ConfigDict


class TryOnResultResponse(BaseModel):
    id: int
    recommendation_id: int
    original_image_id: int
    braid_style_id: int
    result_image_url: str | None
    status: str
    error_message: str | None
    created_at: datetime
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)