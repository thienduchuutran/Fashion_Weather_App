# Security Rules

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Secrets

- Never commit secrets. `.env` is gitignored; only `.env.example` is checked in.
- All config via `config.get_settings()`. Never read `os.environ` directly.
- Rotate `FCM_SERVER_KEY` and `DATABASE_URL` on any suspected exposure.
- Attribution URLs (`outfits.source_url`) are internal only — never returned in API responses.

## CORS

Phase 0:

```python
allow_origins=["*"]    # tighten before production
```

Before production cutover, restrict to the mobile app's known origins (or remove CORS entirely — native clients do not need CORS).

## PII

- We store **no email, no phone, no real name** in Phase 0.
- Users are identified by anonymous `device_id`.
- `latitude` / `longitude` are sent on every recommendation request but never persisted beyond the `weather_snapshots` cache (which is not linked to the user).
- When adding user accounts in Phase 2, run a PII review before the migration.

## Input validation

- All request bodies go through Pydantic v2 — automatic type + constraint validation.
- Validate lat/lon ranges (`-90 <= lat <= 90`, `-180 <= lon <= 180`) at the schema level, not in the route handler.
- UUID path params typed as `UUID` — FastAPI rejects malformed IDs at parse time.

## SQL injection

All queries go through SQLAlchemy 2.0 with parameterized statements. No f-string or `%` formatting into SQL, ever.

## Rate limiting

Not in Phase 0. Add when:

1. Moving to paid hosting tier, or
2. Observing abuse, or
3. Adding any billable external API in the request path.

Starter: per-IP via `slowapi`.

## Logging

- Never log FCM tokens, DB URLs, or raw request bodies for POST endpoints.
- Log user ids (UUIDs are fine), request ids, outcome, latency.
- Structured JSON logs in production so Railway log search works.

## Dependency updates

- Dependabot or `uv lock --upgrade` monthly.
- Pin minimum versions in `pyproject.toml`, track exact versions in `uv.lock`.
