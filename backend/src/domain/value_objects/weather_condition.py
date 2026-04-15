from dataclasses import dataclass
from enum import Enum


class WeatherCondition(str, Enum):
    CLEAR = "clear"
    CLOUDY = "cloudy"
    RAINY = "rainy"
    SNOWY = "snowy"
    WINDY = "windy"
    FOGGY = "foggy"


class TemperatureZone(str, Enum):
    FREEZING = "freezing"
    VERY_COLD = "very_cold"
    COLD = "cold"
    COOL = "cool"
    MILD = "mild"
    WARM = "warm"
    HOT = "hot"


@dataclass(frozen=True)
class TemperatureRange:
    min_c: float | None
    max_c: float | None

    def contains(self, temp_c: float) -> bool:
        above_min = self.min_c is None or temp_c >= self.min_c
        below_max = self.max_c is None or temp_c <= self.max_c
        return above_min and below_max
