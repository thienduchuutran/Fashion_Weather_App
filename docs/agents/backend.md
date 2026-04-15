# Backend Rules — FastAPI / Python

## Framework Patterns

### Route handlers are thin

Route handlers do exactly three things:

1. Parse and validate the request (Pydantic does this automatically).
2. Call one application service or use case.
3. Return the response schema.

They contain no logic. No `if` statements beyond auth checks. No database calls. No business rules.

### Services own orchestration

Application services coordinate domain logic + infrastructure. They are the only layer allowed to call both domain functions and infrastructure repositories in the same method.

### Repositories own queries

All database queries live in `infrastructure/db/repositories/`. No raw SQL or SQLAlchemy expressions in services or routes. Repositories return **domain entities**, not ORM models. The mapping from ORM model → domain entity happens inside the repository method, before returning.

## Async Rules

- All route handlers are `async def`.
- All repository methods are `async def`.
- All external HTTP calls use `httpx.AsyncClient` as a context manager.
- Never use `time.sleep()` — use `asyncio.sleep()`.
- Never call sync SQLAlchemy in async context.

## Pydantic v2

- All request/response models use Pydantic v2 syntax.
- Use `model_config = ConfigDict(...)` — not `class Config`.
- Use `model_validator` and `field_validator` — not `@validator`.
- All monetary/score values: `float`, not `Decimal` for MVP.

## Settings

- All configuration via `config.get_settings()`.
- Never hardcode URLs, credentials, or feature flags.
- Never read `os.environ` directly — always via `Settings`.

## Logging

- Use Python's standard `logging` module.
- Logger name = module path: `logger = logging.getLogger(__name__)`.
- Log at INFO for normal operations, ERROR for failures.
- Never log secrets, tokens, or PII.

## API Versioning

- All routes prefixed with `/api/v1/`.
- When breaking changes are needed: add `/api/v2/` alongside `v1`.
- Never modify existing route signatures in a breaking way.

## Key dependencies (see `backend/pyproject.toml`)

```toml
fastapi          >= 0.111
uvicorn[standard]>= 0.29
sqlalchemy[asyncio] >= 2.0
asyncpg          >= 0.29
alembic          >= 1.13
pydantic         >= 2.7
pydantic-settings>= 2.2
httpx            >= 0.27
apscheduler      >= 3.10
```

Optional extras:

```toml
[ml] torch, transformers, Pillow  # Phase 1+
```

Test config: `asyncio_mode = "auto"`, `testpaths = ["tests"]`.

## Running locally (no Docker)

```bash
# Install uv: curl -LsSf https://astral.sh/uv/install.sh | sh
cd backend
uv sync
cp ../.env.example .env
# Fill DATABASE_URL with your Supabase connection string
uv run alembic upgrade head
uv run uvicorn src.main:app --reload --port 8000
```
