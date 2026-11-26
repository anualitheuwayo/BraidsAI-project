from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BraidStyleResponse(BaseModel):
    id: int
    name: str
    description: str | None
    image_url: str | None
    difficulty: str | None
    maintenance_level: str | None
    length_requirement: str | None
    face_shape_tags: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)