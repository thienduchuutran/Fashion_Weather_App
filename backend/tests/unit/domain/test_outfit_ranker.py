from datetime import datetime, timezone
from uuid import uuid4

import pytest

from domain.entities.outfit import OutfitEntity
from domain.entities.weather_snapshot import WeatherSnapshotEntity
from domain.scoring.outfit_ranker import rank_outfits
from domain.value_objects.weather_condition import WeatherCondition


def _outfit(name: str, trend: float = 0.5, temp_min: float = 0, temp_max: float = 30, weather_tags=None) -> OutfitEntity:
    return OutfitEntity(
        id=uuid4(),
        name=name,
        style_tags=["casual"],
        weather_tags=weather_tags or ["mild"],
        temp_min_c=temp_min,
        temp_max_c=temp_max,
        image_url="https://x/y.jpg",
        trend_score=trend,
    )


def _weather(temp: float = 20.0) -> WeatherSnapshotEntity:
    return WeatherSnapshotEntity(
        temperature_c=temp,
        feels_like_c=temp,
        condition=WeatherCondition.CLEAR,
        wind_speed_ms=2.0,
        humidity_pct=50.0,
        fetched_at=datetime.now(timezone.utc),
    )


def test_empty_list_returns_empty():
    assert rank_outfits([], _weather()) == []


def test_all_zero_weather_scores_returns_empty():
    # All outfits are cold-only but weather is hot → hard-excluded
    outfits = [
        _outfit("a", temp_min=0, temp_max=5, weather_tags=["cold"]),
        _outfit("b", temp_min=0, temp_max=5, weather_tags=["cold"]),
    ]
    assert rank_outfits(outfits, _weather(30)) == []


def test_respects_top_n():
    outfits = [_outfit(f"o{i}", trend=0.5) for i in range(10)]
    result = rank_outfits(outfits, _weather(20), top_n=3)
    assert len(result) == 3


def test_sorted_descending_by_final_score():
    outfits = [
        _outfit("low", trend=0.1),
        _outfit("high", trend=0.9),
        _outfit("mid", trend=0.5),
    ]
    result = rank_outfits(outfits, _weather(20), top_n=5)
    scores = [r.final_score for r in result]
    assert scores == sorted(scores, reverse=True)
    assert result[0].outfit.name == "high"


def test_weights_applied_correctly():
    outfits = [_outfit("x", trend=1.0)]
    result = rank_outfits(outfits, _weather(20), weather_weight=0.5, trend_weight=0.5)
    assert len(result) == 1
    # weather_score ~1.0 + trend_score 1.0, equal weights -> ~1.0
    assert abs(result[0].final_score - 1.0) < 0.15


def test_weights_not_summing_to_one_raises():
    outfits = [_outfit("x")]
    with pytest.raises(AssertionError):
        rank_outfits(outfits, _weather(20), weather_weight=0.7, trend_weight=0.4)


def test_ranked_outfit_exposes_score_breakdown_dict():
    outfits = [_outfit("x", trend=0.7)]
    result = rank_outfits(outfits, _weather(20))
    assert len(result) == 1
    breakdown = result[0].score_breakdown
    assert "weather_score" in breakdown
    assert "trend_score" in breakdown
    assert "final_score" in breakdown
    assert "weather_condition" in breakdown
    assert "temperature_zone" in breakdown
