"""
GetDailyRecommendationUseCase — the single-operation entry point
used by both the HTTP route and the notification worker.
Wraps RecommendationService.get_or_create_daily with a fixed shape.
"""
from dataclasses import dataclass
from datetime import date
from uuid import UUID

from application.services.recommendation_service import RecommendationService


@dataclass
class GetDailyRecommendationInput:
    user_id: UUID
    latitude: float
    longitude: float
    style_region: str = "k-fashion"
    for_date: date | None = None


class GetDailyRecommendationUseCase:
    def __init__(self, service: RecommendationService) -> None:
        self._service = service

    async def execute(self, inp: GetDailyRecommendationInput):
        return await self._service.get_or_create_daily(
            user_id=inp.user_id,
            latitude=inp.latitude,
            longitude=inp.longitude,
            style_region=inp.style_region,
            for_date=inp.for_date,
        )
