# Trend Pipeline

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Goal

Produce a rolling `trend_profile` row per `style_region` that captures which style tags and which specific outfits are currently trending in K-fashion. Consumed by the recommendation ranker as the `trend_score` input.

## Phase 0

- `trend_score` on outfits is hand-set at seed time (see `data/seed/outfits.json`).
- No real ingestion. `workers/trend_ingestion.py` is a stub that writes a placeholder `trend_profile` row once at startup so downstream code has something to read.

## Phase 1

- Source: Musinsa top-100 scrape + optional Instagram hashtag counts.
- Worker: `workers/trend_ingestion.py` runs daily at 00:00 UTC (via APScheduler).
- Produces a new `trend_profiles` row covering a 7-day rolling window.
- Raw source signals dumped into `raw_signals` JSONB for replay/debugging.
- `trend_score` on outfits recomputed as a normalized appearance frequency across recent windows.
- Every run logs an `ingestion_runs` row (status, items found/added/skipped, error message).

## Phase 2

- FashionCLIP text embeddings of trend captions → similarity against outfit embeddings → smoother trend-to-outfit attribution.

## Guardrails

- Never recommend an outfit whose `trend_score` is below a floor (e.g. 0.3) — even trending-weighted, we don't want dead inventory surfacing.
- Always respect `is_active = false` (soft delete).
- Honor attribution constraints: `source_url` is internal-only, never exposed to clients.
