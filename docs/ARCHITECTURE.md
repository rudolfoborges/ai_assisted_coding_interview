# Architecture

## Shape

```
Browser ── Next.js (frontend/, :3000)
              │  Apollo hooks generated from the SDL (make codegen)
              ▼
           FastAPI (backend-python/, :8080)
              ├── /graphql   Strawberry: used by the UI
              ├── /api/*     REST: integrations, scripts, curl; OpenAPI at /docs
              ▼
           services/  ← every business rule and transaction lives here, shared by both APIs
              ▼
           SQLAlchemy models → SQLite (app.db; in-memory for tests)
```

## Backend layers (imports only point down)

| Layer | Folder | Owns | Must not |
|---|---|---|---|
| API | `app/api/rest`, `app/api/graphql` | HTTP/GraphQL shape, input parsing, status codes | run SQL, hold business rules |
| Service | `app/services` | rules, queries, transactions, raising `app.core.errors.*` | import FastAPI/Strawberry |
| Schema | `app/schemas` | Pydantic input/output contracts and validation limits | touch the DB |
| Model | `app/models` | tables, columns, indexes, constraints | import upper layers |
| Core | `app/core` | settings, error types + HTTP mapping | depend on features |

`tests/test_architecture.py` enforces these rules, and its failure messages say how to fix them.

## The reference slice: `messages`

Copy these files when adding a feature (the `vertical-slice` skill walks through it):

| Step | File |
|---|---|
| Model | `backend-python/src/app/models/message.py` (+ register in `models/__init__.py`) |
| Schemas | `backend-python/src/app/schemas/message.py` |
| Service | `backend-python/src/app/services/message_service.py` |
| REST | `backend-python/src/app/api/rest/messages.py` (+ register in `api/rest/__init__.py`) |
| GraphQL | `backend-python/src/app/api/graphql/messages.py` (+ merge in `api/graphql/schema.py`) |
| Seed | `backend-python/src/app/database/seed.py` |
| Tests | `backend-python/tests/test_messages_rest.py`, `test_messages_graphql.py`, `factories.py` |
| Operations | `frontend/src/features/messages/graphql.ts` → `make codegen` |
| UI | `frontend/src/features/messages/*.tsx`, page in `frontend/src/app/page.tsx` |
| E2E | `frontend/e2e/messages.spec.ts` |

## Frontend

- `src/features/<feature>/`: operations (`graphql.ts`) and components for one feature.
- `src/components/ui/`: design-system primitives (AppShell, Card, Button, InputField, SelectField,
  Badge, Alert, EmptyState, ErrorState, Skeleton). Neutral zinc palette; one primary action per view.
- `src/lib/`: `format.ts` (money/dates), `errors.ts` (error message and code from Apollo), `cn.ts`.
- `src/generated/graphql.ts`: generated typed hooks. Never edit by hand.

## Decisions and trade-offs (MVP)

| Decision | Why | In production |
|---|---|---|
| SQLite, schema recreated on start | zero setup, fast iteration in a short build | Postgres + Alembic migrations |
| Service layer, no repository layer | one less hop per feature; services are still testable | add repositories when queries get complex or reused |
| GraphQL for the UI, REST alongside | typed hooks for the UI, curl-able REST for integrations | same; add persisted queries and auth |
| Codegen from an exported SDL file | no running server needed; a test catches schema drift | same, wired into CI |
| Offset pagination (`limit`/`offset`) | simple and enough for MVP volumes | cursor pagination for large or append-heavy tables |
| No auth | out of scope for the exercise | session/JWT auth + per-user authorization in services |
