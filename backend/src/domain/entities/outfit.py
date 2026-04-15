from dataclasses import dataclass, field
from uuid import UUID


@dataclass
class OutfitEntity:
    id: UUID
    name: str
    style_tags: list[str]
    weather_tags: list[str]
    temp_min_c: float | None
    temp_max_c: float | None
    image_url: str
    trend_score: float
    is_active: bool = True
    description: str = ""

    def is_weather_appropriate(
        self, temperature_c: float, weather_tags: list[str]
    ) -> bool:
        """
        True if this outfit is appropriate for the given weather.
        Two checks: temperature range, then tag overlap.
        """
        if self.temp_min_c is not None and temperature_c < self.temp_min_c:
            return False
        if self.temp_max_c is not None and temperature_c > self.temp_max_c:
            return False
        if self.weather_tags:
            if not (set(self.weather_tags) & set(weather_tags)):
                return False
        return True
