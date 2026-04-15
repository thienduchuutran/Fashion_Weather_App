"""
RecommendationService — orchestrates the full daily recommendation flow.

Steps:
  1. Fetch weather for user's location.
  2. Load latest trend profile (currently a stub in Phase 0).
  3. Pull candidate outfits.
  4. Pure-domain rank.
  5. Upsert into `recommendations` (idempotent per user+date).
"""
import logging
from datetime import date
from uuid import UUID

from application.services.trend_service import TrendService
from application.services.weather_service import WeatherService
from config import get_settings
from domain.scoring.outfit_ranker import RankedOutfit, rank_outfits
from infrastructure.db.repositories.outfit_repository import OutfitRepository
from infrastructure.db.repositories.recommendation_repository import RecommendationRepository

logger = logging.getLogger(__name__)
settings = get_settings()


class RecommendationService:
    def __init__(
        self,
        outfit_repo: OutfitRepository,
        recommendation_repo: RecommendationRepository,
        weather_service: WeatherService,
        trend_service: TrendService,
    ) -> None:
        self._outfits = outfit_repo
        self._recs = recommendation_repo
        self._weather = weather_service
        self._trends = trend_service

    async def get_or_create_daily(
        self,
        user_id: UUID,
        latitude: float,
        longitude: float,
        style_region: str = "k-fashion",
        for_date: date | None = None,
    ):
        target_date = for_date or date.today()

        existing = await self._recs.get_for_user_date(user_id, target_date)
        if existing is not None:
            return existing

        weather = await self._weather.get_current(latitude, longitude)
        _ = await self._trends.get_latest(style_region)  # reserved for phase1 boosts
        candidates = await self._outfits.list_active(style_region)

        ranked: list[RankedOutfit] = rank_outfits(
            outfits=candidates,
            weather=weather,
            weather_weight=settings.weather_weight,
            trend_weight=settings.trend_weight,
            top_n=5,
        )
        if not ranked:
            logger.warning("no outfits ranked for user_id=%s date=%s", user_id, target_date)
            return None

        top = ranked[0]
        created = await self._recs.create(
            user_id=user_id,
            outfit_id=top.outfit.id,
            recommended_date=target_date,
            score=top.final_score,
            score_breakdown=top.score_breakdown,
        )
        return created

    async def submit_feedback(self, recommendation_id: UUID, feedback_type: str) -> None:
        await self._recs.add_feedback(
            recommendation_id=recommendation_id, feedback_type=feedback_type
        )
