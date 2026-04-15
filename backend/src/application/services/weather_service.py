"""
WeatherService — thin wrapper around Open-Meteo with caching.

In Phase 0 it delegates directly to infrastructure. Phase 1 will
add the `weather_snapshots` cache check before hitting the API.
"""
import logging

from domain.entities.weather_snapshot import WeatherSnapshotEntity
from infrastructure.external.weather.open_meteo import fetch_current_weather

logger = logging.getLogger(__name__)


class WeatherService:
    async def get_current(
        self, latitude: float, longitude: float
    ) -> WeatherSnapshotEntity:
        # TODO(phase1): check weather_snapshots cache first (TTL-bounded)
        entity, _raw = await fetch_current_weather(latitude, longitude)
        return entity
