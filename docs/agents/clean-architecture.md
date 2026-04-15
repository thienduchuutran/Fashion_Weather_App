# Clean Architecture Rules

## Layer Map

```
api/            Interface: routes, schemas, middleware, dependencies
application/    Orchestration: services, use cases
domain/         Business core: entities, value objects, scoring (pure Python)
infrastructure/ I/O: database, external APIs, ML, notifications
```

## Dependency Rules

Allowed:

- `api → application` ✅
- `api → domain` ✅ (read entity types for response mapping)
- `application → domain` ✅
- `application → infrastructure` ✅
- `infrastructure → domain` ✅

Forbidden:

- `domain → anything external` ❌ NEVER
- `api → infrastructure` ❌ NEVER (route handlers never call repositories directly)
- `infrastructure → application` ❌ NEVER
- `infrastructure → api` ❌ NEVER

## Where New Code Goes

| What | Where |
|---|---|
| New API endpoint | `api/routes/{resource}.py` |
| Request/response schema | `api/schemas/{resource}.py` |
| Business rule or orchestration | `application/services/` |
| Single operation workflow | `application/use_cases/` |
| Business entity | `domain/entities/` |
| Primitive with constraints | `domain/value_objects/` |
| Scoring or calculation | `domain/scoring/` |
| Database model (SQLAlchemy) | `infrastructure/db/models/` |
| Database query | `infrastructure/db/repositories/` |
| External HTTP call | `infrastructure/external/` |
| ML model call | `infrastructure/ml/` |
| Push notification | `infrastructure/notifications/` |

## Naming

- Routes: plural resource noun → `/api/v1/recommendations`
- Services: PascalCase + Service → `RecommendationService`
- Repositories: PascalCase + Repository → `OutfitRepository`
- Use cases: PascalCase + UseCase → `GetDailyRecommendationUseCase`
- Domain entities: PascalCase + Entity → `OutfitEntity`
- ORM models: PascalCase, no suffix → `Outfit`, `User`, `TrendProfile`
- Pydantic schemas: PascalCase + Request/Response → `OutfitResponse`, `UserCreateRequest`

## FastAPI Dependency Injection

All infrastructure dependencies (DB session, repositories, services) are provided via FastAPI's `Depends()` system defined in `api/dependencies.py`. Route handlers receive pre-built service objects. They never construct infrastructure objects themselves.

## Error Handling

- **Domain errors**: raise custom exceptions defined in `domain/`.
- **Application errors**: catch domain exceptions, translate to HTTP.
- **Infrastructure errors**: catch and wrap — never let SQLAlchemy or httpx exceptions propagate to `api/` layer raw.
- **Route handlers**: only catch application-level exceptions.

## Why these rules

The point of the layering is that swapping infrastructure (new DB, new ML model, new weather provider) never requires touching `domain/` or `application/`. If a change to the weather provider forces you to edit a scoring function, the scoring function was doing infrastructure's job.
