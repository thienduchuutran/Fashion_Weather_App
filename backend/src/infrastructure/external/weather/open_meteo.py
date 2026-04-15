"""
Open-Meteo weather API client. Free. No API key.
Docs: https://open-meteo.com/en/docs

WMO weather codes are mapped to our WeatherCondition enum.
"""
from datetime import datetime, timezone

import httpx

from config import get_settings
from domain.entities.weather_snapshot import WeatherSnapshotEntity
from domain.value_objects.weather_condition import WeatherCondition

settings = get_settings()

WMO_CODE_TO_CONDITION: dict[int, WeatherCondition] = {
    0: WeatherCondition.CLEAR,
    1: WeatherCondition.CLEAR,
    2: WeatherCondition.CLOUDY,
    3: WeatherCondition.CLOUDY,
    45: WeatherCondition.FOGGY,
    48: WeatherCondition.FOGGY,
    51: WeatherCondition.RAINY,
    53: WeatherCondition.RAINY,
    55: WeatherCondition.RAINY,
    61: WeatherCondition.RAINY,
    63: WeatherCondition.RAINY,
    65: WeatherCondition.RAINY,
    71: WeatherCondition.SNOWY,
    73: WeatherCondition.SNOWY,
    75: WeatherCondition.SNOWY,
    80: WeatherCondition.RAINY,
    81: WeatherCondition.RAINY,
    82: WeatherCondition.RAINY,
    85: WeatherCondition.SNOWY,
    86: WeatherCondition.SNOWY,
    95: WeatherCondition.RAINY,
    96: WeatherCondition.RAINY,
    99: WeatherCondition.RAINY,
}


async def fetch_current_weather(
    latitude: float, longitude: float
) -> tuple[WeatherSnapshotEntity, dict]:
    """
    Fetches current weather. Returns (entity, raw_response).
    Raw response is stored in `weather_snapshots.raw_response` for replay.
    Raises httpx.HTTPError on network failure.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True,
        "hourly": "apparent_temperature,relativehumidity_2m",
        "forecast_days": 1,
        "timezone": "auto",
    }

    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            f"{settings.open_meteo_base_url}/forecast", params=params
        )
        response.raise_for_status()
        data = response.json()

    current = data["current_weather"]
    temp_c: float = current["temperature"]
    wind_ms: float = current["windspeed"] / 3.6  # km/h → m/s
    wmo_code: int = current["weathercode"]
    condition = WMO_CODE_TO_CONDITION.get(wmo_code, WeatherCondition.CLOUDY)

    now_hour_index = datetime.now(timezone.utc).hour
    hourly = data.get("hourly", {})
    feels_like = hourly.get("apparent_temperature", [temp_c])[now_hour_index]
    humidity = hourly.get("relativehumidity_2m", [50])[now_hour_index]

    entity = WeatherSnapshotEntity(
        temperature_c=float(temp_c),
        feels_like_c=float(feels_like),
        condition=condition,
        wind_speed_ms=float(wind_ms),
        humidity_pct=float(humidity),
        fetched_at=datetime.now(timezone.utc),
    )
    return entity, data
