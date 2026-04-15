# Scratchpad

Running notes for in-progress work. Delete entries once they land in a real doc or PR.

## Current phase

**Phase 0 — scaffolding.** Domain logic + heuristic scoring + skeleton API + mobile shell. No ML, no real trend ingestion, no notifications firing yet.

## Open questions

- [ ] Final hosting choice for backend (Railway vs Fly vs Render) — decide before first deploy.
- [ ] Image source for seed outfits — placeholder URLs until we pick a CDN.
- [ ] Per-user timezone notification scheduling — punted to Phase 2; Phase 0 uses single UTC cron.
- [ ] pgvector availability on target Supabase instance — confirm before first migration.

## Next up

1. Fill DATABASE_URL in `.env` from Supabase dashboard.
2. `cd backend && uv sync && uv run pytest` — confirm domain tests pass.
3. Write first Alembic migration (`uv run alembic revision --autogenerate -m "initial"`).
4. Seed outfits (`python data/seed/load_seed.py`).
5. `uv run uvicorn src.main:app --reload` and hit `/api/v1/health`.

## Known TODOs in code

Search the tree for `TODO(phase1)` and `TODO(phase2)` markers.
