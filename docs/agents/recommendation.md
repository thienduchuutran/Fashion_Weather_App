# Recommendation Flow

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Inputs

- User: `user_id`, `style_region`, `latitude`, `longitude` (from device on request).
- Weather: current `WeatherSnapshotEntity` for the user's lat/lon (fetched or cached).
- Trend: latest `trend_profile` for the user's `style_region`.
- Candidate outfits: all `is_active = true` outfits in the user's `style_region`.

## Steps

1. **Fetch weather**. `WeatherService.get_current(lat, lon)` — checks `weather_snapshots` cache (TTL 1h), falls back to Open-Meteo, stores the response.
2. **Load candidates**. `OutfitRepository.list_active(style_region)` → `list[OutfitEntity]`.
3. **Score + rank**. `domain.scoring.outfit_ranker.rank_outfits(candidates, weather, weather_weight, trend_weight, top_n)` → `list[RankedOutfit]`. Pure Python, no I/O.
4. **Persist**. Top result written to `recommendations` with `score_breakdown` JSONB, unique on `(user_id, recommended_date)`. Idempotent: if a row already exists for today, return it.
5. **Return** the `RankedOutfit` to the caller (service or route handler).

## Score breakdown — what we store

```json
{
  "weather_score": 0.91,
  "trend_score": 0.78,
  "final_score": 0.856,
  "weather_condition": "cold",
  "temperature_zone": "cold"
}
```

This is for explainability and debugging, not exposed to the client in Phase 0 but stored so we can analyze why a recommendation was made.

## Idempotency

One recommendation per user per day. If called twice on the same date, return the existing row. This matters because the morning cron and the user manually opening the app can both trigger generation.

## Where the code lives

- `application/services/recommendation_service.py` — orchestrates the full flow.
- `application/use_cases/get_daily_recommendation.py` — the single-operation wrapper used by both the route and the worker.
- `domain/scoring/outfit_ranker.py` — the ranking function (pure).
- `domain/scoring/weather_scorer.py` — the per-outfit weather score (pure).
- `infrastructure/db/repositories/recommendation_repository.py` — persistence.
