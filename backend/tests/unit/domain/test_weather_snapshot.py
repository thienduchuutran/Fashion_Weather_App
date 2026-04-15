from datetime import datetime, timezone

import pytest

from domain.entities.weather_snapshot import WeatherSnapshotEntity
from domain.value_objects.weather_condition import TemperatureZone, WeatherCondition


def _snap(temp: float, condition: WeatherCondition = WeatherCondition.CLEAR) -> WeatherSnapshotEntity:
    return WeatherSnapshotEntity(
        temperature_c=temp,
        feels_like_c=temp,
        condition=condition,
        wind_speed_ms=2.0,
        humidity_pct=50.0,
        fetched_at=datetime.now(timezone.utc),
    )


@pytest.mark.parametrize(
    "temp,expected",
    [
        (-5.0, TemperatureZone.FREEZING),
        (0.0, TemperatureZone.VERY_COLD),
        (4.9, TemperatureZone.VERY_COLD),
        (5.0, TemperatureZone.COLD),
        (11.9, TemperatureZone.COLD),
        (12.0, TemperatureZone.COOL),
        (16.9, TemperatureZone.COOL),
        (17.0, TemperatureZone.MILD),
        (21.9, TemperatureZone.MILD),
        (22.0, TemperatureZone.WARM),
        (26.9, TemperatureZone.WARM),
        (27.0, TemperatureZone.HOT),
        (35.0, TemperatureZone.HOT),
    ],
)
def test_temperature_zone_boundaries(temp, expected):
    assert _snap(temp).temperature_zone == expected


def test_is_precipitation_true_for_rain_and_snow():
    assert _snap(10, WeatherCondition.RAINY).is_precipitation is True
    assert _snap(-2, WeatherCondition.SNOWY).is_precipitation is True


def test_is_precipitation_false_for_clear_and_cloudy():
    assert _snap(10, WeatherCondition.CLEAR).is_precipitation is False
    assert _snap(10, WeatherCondition.CLOUDY).is_precipitation is False
    assert _snap(10, WeatherCondition.FOGGY).is_precipitation is False


def test_weather_tags_cold_and_rainy():
    tags = _snap(3.0, WeatherCondition.RAINY).weather_tags
    assert "cold" in tags
    assert "rainy" in tags


def test_weather_tags_mild_and_clear():
    tags = _snap(19.0, WeatherCondition.CLEAR).weather_tags
    assert "mild" in tags
    assert "rainy" not in tags


def test_weather_tags_freezing_adds_layering():
    tags = _snap(-3.0).weather_tags
    assert "cold" in tags
    assert "layering" in tags


def test_weather_tags_cool_adds_layering():
    tags = _snap(14.0).weather_tags
    assert "cool" in tags
    assert "layering" in tags
