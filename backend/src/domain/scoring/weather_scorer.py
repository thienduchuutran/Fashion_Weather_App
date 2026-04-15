"""
Weather suitability scorer. Pure functions. No I/O.

Phase 0: heuristic. Phase 2: replaced by an ML-learned scorer
behind the same interface.
"""
from domain.entities.outfit import OutfitEntity
from domain.entities.weather_snapshot import WeatherSnapshotEntity


def score_outfit_for_weather(
    outfit: OutfitEntity,
    weather: WeatherSnapshotEntity,
) -> float:
    """Returns a weather suitability score between 0.0 and 1.0."""
    if not outfit.is_active:
        return 0.0

    temp = weather.temperature_c
    w_tags = weather.weather_tags

    # Hard disqualifiers: >5°C outside the outfit's range
    if outfit.temp_min_c is not None and temp < outfit.temp_min_c - 5:
        return 0.0
    if outfit.temp_max_c is not None and temp > outfit.temp_max_c + 5:
        return 0.0

    score = 1.0

    # Temperature range penalty — within 5°C of boundary
    if outfit.temp_min_c is not None and temp < outfit.temp_min_c:
        score -= min((outfit.temp_min_c - temp) / 5.0, 0.4)

    if outfit.temp_max_c is not None and temp > outfit.temp_max_c:
        score -= min((temp - outfit.temp_max_c) / 5.0, 0.4)

    # Tag overlap
    if outfit.weather_tags:
        overlap = set(outfit.weather_tags) & set(w_tags)
        overlap_ratio = len(overlap) / max(len(outfit.weather_tags), 1)
        if overlap_ratio == 0:
            score -= 0.5
        elif overlap_ratio >= 0.5:
            score += 0.1

    # Rain penalty for non-rainy outfits
    if weather.is_precipitation and "rainy" not in outfit.weather_tags:
        score -= 0.3

    return max(0.0, min(1.0, score))
