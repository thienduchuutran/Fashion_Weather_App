"""
Morning notification dispatcher.

Phase 0: iterates every user with notifications enabled, generates
today's recommendation, and sends an FCM push.
Phase 2: per-user timezone scheduling instead of one UTC cron.
"""
import logging
from datetime import datetime, timezone

from application.services.notification_service import NotificationService
from application.services.recommendation_service import RecommendationService
from application.services.trend_service import TrendService
from application.services.weather_service import WeatherService
from infrastructure.db.models.notification import NotificationHistory
from infrastructure.db.repositories.outfit_repository import OutfitRepository
from infrastructure.db.repositories.recommendation_repository import RecommendationRepository
from infrastructure.db.repositories.user_repository import UserRepository
from infrastructure.db.session import async_session_factory
from infrastructure.notifications.fcm import FCMClient

logger = logging.getLogger(__name__)


async def run() -> None:
    async with async_session_factory() as session:
        user_repo = UserRepository(session)
        outfit_repo = OutfitRepository(session)
        rec_repo = RecommendationRepository(session)

        rec_service = RecommendationService(
            outfit_repo=outfit_repo,
            recommendation_repo=rec_repo,
            weather_service=WeatherService(),
            trend_service=TrendService(),
        )
        notif_service = NotificationService(FCMClient())

        users = await user_repo.list_with_notifications_enabled()
        logger.info("notification_dispatcher.run users=%d", len(users))

        for user in users:
            if not user.fcm_token:
                continue
            # TODO(phase1): persist last-known lat/lon per user or hit a geocoding cache
            latitude = 37.5665  # Seoul fallback
            longitude = 126.9780

            try:
                rec = await rec_service.get_or_create_daily(
                    user_id=user.id, latitude=latitude, longitude=longitude
                )
                if rec is None:
                    continue
                ok = await notif_service.send_recommendation_push(
                    user_id=user.id,
                    fcm_token=user.fcm_token,
                    outfit_id=rec.outfit_id,
                    title="Your K-fashion outfit for today",
                    body="Tap to see what you should wear.",
                )
                session.add(
                    NotificationHistory(
                        user_id=user.id,
                        recommendation_id=rec.id,
                        fcm_token=user.fcm_token,
                        sent_at=datetime.now(timezone.utc),
                        status="sent" if ok else "failed",
                    )
                )
                await session.commit()
            except Exception:  # noqa: BLE001
                logger.exception("notification dispatch failed for user_id=%s", user.id)
