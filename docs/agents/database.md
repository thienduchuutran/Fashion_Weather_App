# Database Rules — PostgreSQL / SQLAlchemy / Alembic

> **Note**: The brief for this file was truncated mid-section. The rules below reflect everything explicit in the brief's schema specification; expand this doc when the rest of section 14's text is available.

## Connection

- Driver: **asyncpg** (async only — never psycopg2 in async context).
- Connection string format: `postgresql+asyncpg://user:password@host:port/dbname`.
- Source: Supabase dashboard → Settings → Database → URI (asyncpg format).
- Pool: SQLAlchemy async engine, min 2, max 10 connections.

## Standards for every table

- `id` — UUID primary key, default `gen_random_uuid()`.
- `created_at` — `timestamptz`, default `now()`, not null.
- `updated_at` — `timestamptz`, default `now()`, not null, bumped on every update (application layer or trigger).
- No serial integer primary keys, ever. Reason: future microservice split, external references, no enumerable IDs exposed to clients.

## Tables

See the full SQL-ish schema in [the brief section 5](../../CLAUDE.md) and the SQLAlchemy models under `backend/src/infrastructure/db/models/`. Summary:

- **users** — anonymous, keyed by `device_id`; holds timezone, notification preferences, `style_region`.
- **outfits** — catalog rows. Has `style_tags`, `weather_tags`, `temp_min_c`, `temp_max_c`, `trend_score`, optional `embedding VECTOR(512)` (pgvector, nullable in Phase 0), `metadata JSONB`.
- **weather_snapshots** — cache of Open-Meteo responses per lat/lon with `expires_at`. Raw response in JSONB.
- **trend_profiles** — rolling trend window per style region. Stores top tags, top outfit ids, and raw signal dump.
- **recommendations** — one per user per day (unique constraint). Holds `score_breakdown` JSONB, `notification_sent_at`, `opened_at`.
- **user_feedback** — future ML training signal. `liked | disliked | saved | wore_it | skipped`. Log from day one.
- **notification_history** — every FCM send attempt, with status + error message.
- **ingestion_runs** — audit log for every background data ingestion run.

## pgvector

Outfits table has an `embedding VECTOR(512)` column (FashionCLIP dim). Enable the extension in the first Alembic migration:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Supabase free tier has pgvector available. Keep the column nullable in Phase 0 — it stays NULL until ML is enabled.

## Repository conventions

- All queries live in `infrastructure/db/repositories/`.
- Repositories return **domain entities**, not ORM models.
- Map ORM → entity inside the repository method, before return.
- One file per aggregate: `OutfitRepository`, `UserRepository`, `RecommendationRepository`, etc.
- `BaseRepository` holds shared helpers (generic get-by-id, session handling).

## Alembic

- Migrations live in `backend/alembic/versions/`.
- `alembic.ini` points at `src` package.
- `env.py` imports `Base.metadata` from `infrastructure.db.base`.
- Autogenerate from SQLAlchemy models: `uv run alembic revision --autogenerate -m "..."`.
- Dev convenience only: `main.py` lifespan does `Base.metadata.create_all` when `environment == "development"`. Never in production.

## Indexes to create explicitly

- `weather_snapshots (latitude, longitude, expires_at)` — cache lookup.
- `trend_profiles (style_region, window_end DESC)` — latest profile lookup.
- `recommendations (user_id, recommended_date DESC)` — history lookup.
- `recommendations UNIQUE (user_id, recommended_date)` — one per user per day.
