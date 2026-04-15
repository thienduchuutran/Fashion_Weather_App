from datetime import datetime, timezone
from uuid import uuid4

import pytest

from domain.entities.outfit import OutfitEntity
from domain.entities.weather_snapshot import WeatherSnapshotEntity
from domain.scoring.weather_scorer import score_outfit_for_weather
from domain.value_objects.weather_condition import WeatherCondition


def _outfit(
    weather_tags: list[str] | None = None,
    temp_min_c: float | None = None,
    temp_max_c: float | None = None,
    is_active: bool = True,
) -> OutfitEntity:
    return OutfitEntity(
        id=uuid4(),
        name="Test",
        style_tags=["casual"],
        weather_tags=weather_tags or [],
        temp_min_c=temp_min_c,
        temp_max_c=temp_max_c,
        image_url="https://x/y.jpg",
        trend_score=0.5,
        is_active=is_active,
    )


def _weather(temp: float, condition: WeatherCondition = WeatherCondition.CLEAR) -> WeatherSnapshotEntity:
    return WeatherSnapshotEntity(
        temperature_c=temp,
        feels_like_c=temp,
        condition=condition,
        wind_speed_ms=2.0,
        humidity_pct=50.0,
        fetched_at=datetime.now(timezone.utc),
    )


def test_perfect_match_cold_outfit_cold_weather_high_score():
    outfit = _outfit(weather_tags=["cold"], temp_min_c=0, temp_max_c=10)
    score = score_outfit_for_weather(outfit, _weather(5))
    assert score >= 0.9


def test_hard_exclude_when_temp_far_below_min():
    outfit = _outfit(temp_min_c=15, temp_max_c=25)
    score = score_outfit_for_weather(outfit, _weather(2))
    assert score == 0.0


def test_hard_exclude_when_temp_far_above_max():
    outfit = _outfit(temp_min_c=0, temp_max_c=10)
    score = score_outfit_for_weather(outfit, _weather(30))
    assert score == 0.0


def test_rainy_penalty_for_non_rainy_outfit():
    outfit = _outfit(weather_tags=["mild"], temp_min_c=15, temp_max_c=25)
    clear = score_outfit_for_weather(outfit, _weather(20, WeatherCondition.CLEAR))
    rainy = score_outfit_for_weather(outfit, _weather(20, WeatherCondition.RAINY))
    assert rainy < clear


def test_outfit_with_no_weather_tags_not_penalized_by_tags():
    outfit = _outfit(weather_tags=[], temp_min_c=0, temp_max_c=30)
    score = score_outfit_for_weather(outfit, _weather(20))
    assert score >= 0.9


def test_borderline_temp_small_penalty_not_zero():
    outfit = _outfit(weather_tags=["mild"], temp_min_c=15, temp_max_c=25)
    score = score_outfit_for_weather(outfit, _weather(14))
    assert 0.0 < score < 1.0


def test_inactive_outfit_returns_zero():
    outfit = _outfit(weather_tags=["mild"], temp_min_c=15, temp_max_c=25, is_active=False)
    assert score_outfit_for_weather(outfit, _weather(20)) == 0.0


def test_score_bounded_between_zero_and_one():
    outfit = _outfit(weather_tags=["mild"], temp_min_c=15, temp_max_c=25)
    for t in [-10, 0, 10, 20, 30, 40]:
        score = score_outfit_for_weather(outfit, _weather(t))
        assert 0.0 <= score <= 1.0
