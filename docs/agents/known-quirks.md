# Known Quirks

> **Note**: The original brief was truncated before fully specifying this file. Start with the items below; expand when the full text is available.

## Running list

### Expo Go vs dev build
Push notifications do **not** work in Expo Go. You need a dev build for any push-related testing. Document this to any new contributor before they waste an hour.

### Supabase connection pooling
Supabase offers two connection modes: direct (port 5432) and pooler (port 6543). For SQLAlchemy async + asyncpg, use the **direct** connection for long-lived backend processes. The pooler is only needed for serverless workloads.

### pgvector requires an explicit extension
`CREATE EXTENSION IF NOT EXISTS vector;` must be in the first Alembic migration or `outfits.embedding` will fail to create. Keep the column nullable in Phase 0 so the migration works even before the extension is enabled.

### Railway free tier cold start
Free-tier Railway dynos may idle and cold-start (10–20s). The mobile client surfaces this as a 503 → "Service temporarily unavailable" rather than crashing.

### Open-Meteo hourly indexing
`hourly.apparent_temperature` and `hourly.relativehumidity_2m` are arrays. Index by the current UTC hour; the array starts at the day's first hour in the requested timezone. Verify the index matches — off-by-one here silently ships wrong "feels like" values.

### WMO weather codes
Open-Meteo uses WMO codes (0–99), not the usual OpenWeatherMap-style short strings. The mapping lives in `infrastructure/external/weather/open_meteo.py`. When codes we haven't mapped appear, they fall back to `CLOUDY` — review the logs periodically.

### APScheduler + FastAPI lifespan
Scheduler is started in `main.py` lifespan. If the web process restarts mid-job, the job is lost. Acceptable at MVP scale. Move to Celery + Redis when this starts mattering.

### In-development `create_all` vs Alembic
`main.py` calls `Base.metadata.create_all` only when `environment == "development"`. Production uses Alembic exclusively. Do not add tables by touching models without a migration.

### One recommendation per user per day
`recommendations` has a unique constraint on `(user_id, recommended_date)`. The service is idempotent — calling it twice on the same date returns the existing row. Code that bypasses the service and inserts directly will hit a unique-violation.
