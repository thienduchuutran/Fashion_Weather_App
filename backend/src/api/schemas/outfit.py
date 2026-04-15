from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class OutfitResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str = ""
    image_url: str
    style_tags: list[str] = Field(default_factory=list)
    weather_tags: list[str] = Field(default_factory=list)
    temp_min_c: float | None = None
    temp_max_c: float | None = None
    trend_score: float
