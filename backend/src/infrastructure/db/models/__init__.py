"""Import all models so Alembic autogenerate + create_all picks them up."""
from infrastructure.db.models.notification import IngestionRun, NotificationHistory
from infrastructure.db.models.outfit import Outfit
from infrastructure.db.models.recommendation import (
    Recommendation,
    UserFeedback,
    WeatherSnapshot,
)
from infrastructure.db.models.trend import TrendProfile
from infrastructure.db.models.user import User

__all__ = [
    "User",
    "Outfit",
    "TrendProfile",
    "Recommendation",
    "WeatherSnapshot",
    "UserFeedback",
    "NotificationHistory",
    "IngestionRun",
]
