from dataclasses import dataclass
from datetime import datetime

from domain.value_objects.weather_condition import TemperatureZone, WeatherCondition


@dataclass(frozen=True)
class WeatherSnapshotEntity:
    temperature_c: float
    feels_like_c: float
    condition: WeatherCondition
    wind_speed_ms: float
    humidity_pct: float
    fetched_at: datetime

    @property
    def temperature_zone(self) -> TemperatureZone:
        t = self.temperature_c
        if t < 0:
            return TemperatureZone.FREEZING
        if t < 5:
            return TemperatureZone.VERY_COLD
        if t < 12:
            return TemperatureZone.COLD
        if t < 17:
            return TemperatureZone.COOL
        if t < 22:
            return TemperatureZone.MILD
        if t < 27:
            return TemperatureZone.WARM
        return TemperatureZone.HOT

    @property
    def is_precipitation(self) -> bool:
        return self.condition in (WeatherCondition.RAINY, WeatherCondition.SNOWY)

    @property
    def weather_tags(self) -> list[str]:
        """Map raw weather to tags used for outfit matching."""
        zone_to_tags: dict[TemperatureZone, list[str]] = {
            TemperatureZone.FREEZING: ["cold", "layering"],
            TemperatureZone.VERY_COLD: ["cold", "layering"],
            TemperatureZone.COLD: ["cold"],
            TemperatureZone.COOL: ["cool", "layering"],
            TemperatureZone.MILD: ["mild"],
            TemperatureZone.WARM: ["warm"],
            TemperatureZone.HOT: ["hot", "warm"],
        }
        tags = list(zone_to_tags.get(self.temperature_zone, []))
        if self.is_precipitation:
            tags.append("rainy")
        return list(set(tags))
