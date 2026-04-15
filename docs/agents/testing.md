# Testing Rules

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available. The TDD rule is explicit in the brief and binding.

## Core rule — TDD is enforced

For any change to domain scoring, ranking, or entity behavior:

1. Write the failing test first.
2. Run it and confirm it fails (for the right reason).
3. Implement the minimum code to make it pass.
4. Refactor with green tests.

No implementation before a failing test exists. This rule applies to `domain/` and `application/` changes. `api/` and `infrastructure/` are expected to have tests but TDD is not strictly enforced there because those layers are mostly glue.

## Layout

```
backend/tests/
├── unit/
│   └── domain/
│       ├── test_weather_scorer.py
│       ├── test_outfit_ranker.py
│       └── test_weather_snapshot.py
├── integration/           (Phase 1+)
└── conftest.py
```

## Stack

- `pytest` + `pytest-asyncio` + `httpx.AsyncClient`.
- `asyncio_mode = "auto"` in `pyproject.toml` — every `async def test_*` runs without decoration.
- Unit tests import only from `domain/`. If a unit test needs `infrastructure/` or `httpx`, it's the wrong kind of test.

## What to test where

| Layer | Test kind | Lives in |
|---|---|---|
| `domain/` | Pure unit, no mocks | `tests/unit/domain/` |
| `application/` | Unit with repository fakes | `tests/unit/application/` |
| `api/` | Integration via `AsyncClient` | `tests/integration/api/` |
| `infrastructure/db/` | Integration against real Postgres | `tests/integration/db/` |

## No mocking the database

Integration tests for repositories hit a real Postgres (use a dedicated test database, truncate between tests). Mocked DB tests have burned people — a mocked `SELECT` does not catch a broken migration. This is called out explicitly in the brief.

## Running tests

```bash
cd backend
uv run pytest              # all tests
uv run pytest tests/unit   # unit only — fast, no DB
uv run pytest -k weather   # by keyword
```
