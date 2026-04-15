from datetime import date
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from api.schemas.outfit import OutfitResponse


class WeatherInfoResponse(BaseModel):
    temperature_c: float
    feels_like_c: float
    condition: str
    temperature_zone: str


class ScoreBreakdownResponse(BaseModel):
    weather_score: float
    trend_score: float
    final_score: float
    weather_condition: str
    temperature_zone: str


class DailyRecommendationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    outfit: OutfitResponse
    weather: WeatherInfoResponse
    score_breakdown: ScoreBreakdownResponse
    recommended_date: date


class FeedbackRequest(BaseModel):
    feedback_type: str = Field(
        pattern="^(liked|disliked|saved|wore_it|skipped)$"
    )
