# Architecture Overview

High-level system map for the K-Fashion Weather App.

## Components

```
┌──────────────┐   push     ┌────────────────┐
│  Mobile app  │◀───────────│  FCM           │
│  (Expo RN)   │            └────────────────┘
│              │                   ▲
│              │  HTTPS            │
│              ├────────┐          │
└──────────────┘        ▼          │
                 ┌────────────────────┐
                 │  FastAPI backend   │
                 │  (Railway)         │
                 │                    │
                 │  api/              │
                 │   └─ application/  │
                 │       ├─ domain/   │
                 │       └─ infra/ ───┼────▶  Open-Meteo (weather)
                 │                    │       Musinsa/trend sources
                 │   APScheduler      │       FashionCLIP (Phase 1+)
                 └──────────┬─────────┘
                            │
                            ▼
                 ┌────────────────────┐
                 │  Postgres          │
                 │  (Supabase)        │
                 └────────────────────┘
```

## Data flow: daily recommendation

1. **Scheduler** fires in-process at 22:00 UTC (07:00 KST).
2. For each user with notifications enabled:
   - `WeatherService` fetches current weather (cached per lat/lon, TTL 1h).
   - `TrendService` loads latest `trend_profile` for the user's style region.
   - `RecommendationService` pulls candidate outfits from `OutfitRepository`.
   - Domain `rank_outfits()` produces a ranked list.
   - Top result written to `recommendations` table (unique per user+date).
   - `NotificationService` sends FCM push with deep link to the outfit screen.
3. Mobile app opens the deep-linked outfit detail screen and logs `opened_at`.
4. User taps feedback (liked / saved / wore it / skipped) → `user_feedback` row.

## Phase roadmap

- **Phase 0 (this scaffold)**: heuristic scoring only, mocked ML, single UTC cron, manually-seeded outfits, hand-set `trend_score`.
- **Phase 1**: FashionCLIP embeddings, pgvector similarity, real Musinsa ingestion, per-user timezone cron.
- **Phase 2**: learned ranker trained on `user_feedback`, personalization, A/B testing, affiliate links.

## Why these choices

- **In-process APScheduler** instead of Celery+Redis: zero extra infra at MVP scale. Acceptable under ~1000 users. Replace at scale.
- **Supabase as plain Postgres**: free tier, managed backups, no lock-in to Supabase auth/edge.
- **Expo** not bare RN: OTA updates + simpler CI. Accept the "dev build for push" tradeoff.
- **UUIDs everywhere**: enables future microservice split and avoids leaking enumerable IDs.
