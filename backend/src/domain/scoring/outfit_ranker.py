"""
Outfit ranker — combines weather score, trend score, and (future)
user preference score into a final ranked list.

Phase 0:
    final_score = weather_weight * weather_score + trend_weight * trend_score

Weather is weighted slightly higher so we never recommend something
genuinely wrong for the weather just because it is trending. Phase 2
replaces this with a learned ranker behind the same interface.
"""
from dataclasses import dataclass

from domain.entities.outfit import OutfitEntity
from domain.entities.weather_snapshot import WeatherSnapshotEntity
from domain.scoring.weather_scorer import score_outfit_for_weather


@dataclass
class RankedOutfit:
    outfit: OutfitEntity
    final_score: float
    weather_score: float
    trend_score: float
    score_breakdown: dict

    def to_score_breakdown(self) -> dict:
        return {
            "weather_score": round(self.weather_score, 4),
            "trend_score": round(self.trend_score, 4),
            "final_score": round(self.final_score, 4),
        }


def rank_outfits(
    outfits: list[OutfitEntity],
    weather: WeatherSnapshotEntity,
    weather_weight: float = 0.6,
    trend_weight: float = 0.4,
    top_n: int = 5,
) -> list[RankedOutfit]:
    """
    Ranks outfits by combined weather + trend score.
    Returns top_n results sorted descending by final_score.
    Outfits whose weather_score is 0.0 are excluded entirely.
    """
    assert abs(weather_weight + trend_weight - 1.0) < 0.001, (
        "Weights must sum to 1.0"
    )

    ranked: list[RankedOutfit] = []
    for outfit in outfits:
        w_score = score_outfit_for_weather(outfit, weather)
        if w_score == 0.0:
            continue
        t_score = outfit.trend_score
        final = (weather_weight * w_score) + (trend_weight * t_score)
        ranked.append(
            RankedOutfit(
                outfit=outfit,
                final_score=final,
                weather_score=w_score,
                trend_score=t_score,
                score_breakdown={
                    "weather_score": round(w_score, 4),
                    "trend_score": round(t_score, 4),
                    "final_score": round(final, 4),
                    "weather_condition": weather.condition.value,
                    "temperature_zone": weather.temperature_zone.value,
                },
            )
        )

    ranked.sort(key=lambda r: r.final_score, reverse=True)
    return ranked[:top_n]
