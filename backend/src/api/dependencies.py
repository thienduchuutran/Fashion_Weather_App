"""FastAPI dependency providers. Single place where infrastructure is wired."""
from collections.abc import AsyncIterator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from application.services.notification_service import NotificationService
from application.services.recommendation_service import RecommendationService
from application.services.trend_service import TrendService
from application.services.weather_service import WeatherService
from infrastructure.db.repositories.outfit_repository import OutfitRepository
from infrastructure.db.repositories.recommendation_repository import RecommendationRepository
from infrastructure.db.repositories.user_repository import UserRepository
from infrastructure.db.session import async_session_factory
from infrastructure.notifications.fcm import FCMClient


async def get_db() -> AsyncIterator[AsyncSession]:
    async with async_session_factory() as session:
        try:
            yield session
        finally:
            await session.close()


def get_outfit_repository(db: AsyncSession = Depends(get_db)) -> OutfitRepository:
    return OutfitRepository(db)


def get_user_repository(db: AsyncSession = Depends(get_db)) -> UserRepository:
    return UserRepository(db)


def get_recommendation_repository(
    db: AsyncSession = Depends(get_db),
) -> RecommendationRepository:
    return RecommendationRepository(db)


def get_weather_service() -> WeatherService:
    return WeatherService()


def get_trend_service() -> TrendService:
    return TrendService()


def get_notification_service() -> NotificationService:
    return NotificationService(FCMClient())


def get_recommendation_service(
    outfit_repo: OutfitRepository = Depends(get_outfit_repository),
    rec_repo: RecommendationRepository = Depends(get_recommendation_repository),
    weather: WeatherService = Depends(get_weather_service),
    trend: TrendService = Depends(get_trend_service),
) -> RecommendationService:
    return RecommendationService(
        outfit_repo=outfit_repo,
        recommendation_repo=rec_repo,
        weather_service=weather,
        trend_service=trend,
    )
