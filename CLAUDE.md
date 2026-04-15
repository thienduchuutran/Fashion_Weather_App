# CLAUDE.md — K-Fashion Weather App

This file gives Claude Code and Cursor the project rules. Read before editing.

## What this project is

A mobile app that recommends a **specific, currently-trending K-fashion outfit** each morning, chosen to fit the user's local weather. The differentiator is not "wear a jacket when it's cold" — it's "here is a specific outfit that is both weather-appropriate AND trending in K-fashion culture right now." This is a recommendation engine first; everything else is secondary.

## Tech stack (do not deviate)

- **Backend**: Python 3.12+, FastAPI (async), SQLAlchemy 2.0 async + asyncpg, Alembic, Pydantic v2, pydantic-settings, uv (package manager), APScheduler, httpx.
- **Database**: Postgres via Supabase free tier. Used as plain hosted Postgres only — no Supabase Auth / Realtime / Edge Functions.
- **Mobile**: Expo SDK 51+, Expo Router v3, TypeScript strict, axios. Push via Expo Notifications + FCM. No Expo Go for push (dev build required).
- **ML**: FashionCLIP via a wrapper in `backend/src/infrastructure/ml/`. Phase 0 = mock/stub results, `ml_enabled=false`. Heuristic scoring only in Phase 0.
- **External APIs**: Open-Meteo (weather, free, no key), FCM (push), Cloudflare R2 (image storage, later).

## Clean architecture — non-negotiable layering

```
api/           interface layer (routes, schemas, middleware) — no logic
application/   orchestration (services, use cases)
domain/        pure Python business rules (entities, VOs, scoring) — zero external imports
infrastructure/ all I/O (db, external APIs, ML, notifications)
```

Allowed dependency edges:

- `api → application` ✅
- `api → domain` ✅ (entity types in responses)
- `application → domain` ✅
- `application → infrastructure` ✅
- `infrastructure → domain` ✅

Forbidden:

- `domain → anything external` ❌ NEVER
- `api → infrastructure` ❌ (route handlers go through application)
- `infrastructure → application` ❌
- `infrastructure → api` ❌

See [docs/agents/clean-architecture.md](docs/agents/clean-architecture.md) for the full rule map of where each kind of new code goes.

## TDD is enforced

For any domain scoring / ranking / entity behavior change: **write the failing test first**, confirm it fails, then implement. Tests live in `backend/tests/unit/domain/`. See [docs/agents/testing.md](docs/agents/testing.md).

## Key rules

- API is versioned from day one: all routes under `/api/v1/...`.
- UUIDs everywhere as primary keys — never serial integers.
- All DB tables have `id`, `created_at`, `updated_at`.
- Repositories return **domain entities**, not SQLAlchemy ORM models. Mapping happens inside the repository method.
- Route handlers are thin: parse → call one service/use-case → return response schema. No business logic.
- All infra dependencies injected via FastAPI `Depends()` from `api/dependencies.py`.
- No raw SQL or ORM expressions outside `infrastructure/db/repositories/`.
- Never read `os.environ` directly — always go through `config.get_settings()`.
- Log user feedback from day one (`user_feedback` table) — this is the future ML training signal.

## Per-area rule docs

- [docs/agents/architecture.md](docs/agents/architecture.md) — system overview
- [docs/agents/clean-architecture.md](docs/agents/clean-architecture.md) — layer rules
- [docs/agents/backend.md](docs/agents/backend.md) — FastAPI / Python patterns
- [docs/agents/database.md](docs/agents/database.md) — Postgres / SQLAlchemy / Alembic
- [docs/agents/frontend.md](docs/agents/frontend.md) — Expo / React Native / TS
- [docs/agents/ml-pipeline.md](docs/agents/ml-pipeline.md) — FashionCLIP wrapper, phases
- [docs/agents/trend-pipeline.md](docs/agents/trend-pipeline.md) — trend ingestion
- [docs/agents/recommendation.md](docs/agents/recommendation.md) — recommendation flow
- [docs/agents/notifications.md](docs/agents/notifications.md) — FCM / scheduling
- [docs/agents/testing.md](docs/agents/testing.md) — TDD rules
- [docs/agents/security.md](docs/agents/security.md) — secrets, CORS, PII
- [docs/agents/known-quirks.md](docs/agents/known-quirks.md) — gotchas
