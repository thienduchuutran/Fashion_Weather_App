from datetime import date, datetime, timezone
from uuid import UUID

from sqlalchemy import select

from infrastructure.db.models.recommendation import Recommendation, UserFeedback
from infrastructure.db.repositories.base_repository import BaseRepository


class RecommendationRepository(BaseRepository):
    async def get_for_user_date(
        self, user_id: UUID, recommended_date: date
    ) -> Recommendation | None:
        result = await self._session.execute(
            select(Recommendation).where(
                Recommendation.user_id == user_id,
                Recommendation.recommended_date == recommended_date,
            )
        )
        return result.scalar_one_or_none()

    async def create(
        self,
        user_id: UUID,
        outfit_id: UUID,
        recommended_date: date,
        score: float,
        score_breakdown: dict,
        weather_snapshot_id: UUID | None = None,
    ) -> Recommendation:
        rec = Recommendation(
            user_id=user_id,
            outfit_id=outfit_id,
            recommended_date=recommended_date,
            score=score,
            score_breakdown=score_breakdown,
            weather_snapshot_id=weather_snapshot_id,
        )
        self._session.add(rec)
        await self._session.commit()
        await self._session.refresh(rec)
        return rec

    async def mark_opened(self, recommendation_id: UUID) -> None:
        rec = await self._session.get(Recommendation, recommendation_id)
        if rec is None:
            return
        rec.opened_at = datetime.now(timezone.utc)
        await self._session.commit()

    async def add_feedback(
        self, recommendation_id: UUID, feedback_type: str
    ) -> UserFeedback | None:
        rec = await self._session.get(Recommendation, recommendation_id)
        if rec is None:
            return None
        fb = UserFeedback(
            user_id=rec.user_id,
            recommendation_id=recommendation_id,
            feedback_type=feedback_type,
        )
        self._session.add(fb)
        await self._session.commit()
        await self._session.refresh(fb)
        return fb
