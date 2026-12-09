# AGENTS.md

Full-stack MVP workspace: **FastAPI + SQLAlchemy + Strawberry GraphQL** in `backend-python/`,
**Next.js 15 + Apollo + Tailwind v4** in `frontend/`.

This file is a map. Read the linked doc when the task needs it, not up front.

| Need | Read |
|---|---|
| What we are building and why | `docs/SPEC.md` (product), `docs/features.json` (slices + status) |
| Where code goes, layer rules | `docs/ARCHITECTURE.md` |
| Money, errors, validation, pagination, idempotency | `docs/CONVENTIONS.md` |
| Domain vocabulary: use these words in code, API and UI | `GLOSSARY.md` (if present) |
| Hard-to-reverse decisions and why | `docs/adr/` (if present) |
| Decisions and progress so far | `docs/PROGRESS.md` |
| A complete slice to copy | the `messages` feature (file list in `docs/ARCHITECTURE.md`) |
| How the harness itself works (hooks, skills, agents, permissions) | `docs/HARNESS.md` |

## Commands (run from the repo root)

- `make dev`: backend on :8080 and frontend on :3000
- `make check`: format, lint, types and unit tests for both apps (~7 s). Must be green before you say "done".
- `make e2e`: Playwright user journeys (starts the servers if they are not running)
- `make codegen`: run after ANY change to the GraphQL schema or to a `gql` operation
- `make fmt`: auto-fix formatting
- `make test`: backend tests with coverage
- One backend test: `cd backend-python && .venv/bin/pytest tests/test_x.py -k name`
- API docs: http://localhost:8080/docs (REST), http://localhost:8080/graphql (GraphiQL)

## Workflow

1. Work on **one slice at a time** from `docs/features.json`: the lowest id with `"passes": false`.
2. Build it **vertically**: model → schema → service → REST + GraphQL → tests → `make codegen` → UI → e2e.
   The `vertical-slice` skill has the step-by-step recipe.
3. Tests ship in the same change. A slice is done only when its acceptance criteria are covered by tests.
4. When `make check` is green: set `"passes": true`, add 1–3 lines to `docs/PROGRESS.md`,
   and commit `feat(<slice-id>): <summary>`.
5. If a requirement is ambiguous, ask the human. Do not invent scope; park ideas under "Next" in `docs/PROGRESS.md`.

## Definition of done (per slice)

- Acceptance criteria from `features.json` are implemented and tested (backend tests always; e2e for the main journey).
- Failures return the standard error envelope with a specific `code`.
- The UI handles loading, empty and error states, labels every input, and uses no `any`.
- `make check` is green. No silent TODOs.

## Hard rules

- Money is **integer cents** (`amount_cents: int`), never float. Format only in the UI (`formatMoney`).
- Business rules live **only in `services/`**, shared by REST and GraphQL. API modules contain no SQL
  (`tests/test_architecture.py` enforces this).
- Raise `app.core.errors.*` (`NotFoundError`, `BusinessRuleError`, `ConflictError`, `InvalidInputError`), never `HTTPException`.
- Timestamps are timezone-aware UTC (`utcnow()`, `UTCDateTime`).
- A new model must be imported in `app/models/__init__.py`, and `seed.py` gets demo rows so the UI never starts empty.
- The frontend reads API data only through generated hooks (`src/generated/graphql.ts`). No hand-written API types.
- Reuse `src/components/ui` before creating a new primitive.
- Never hand-edit `frontend/src/generated/**`, `backend-python/schema.graphql` or lock files.
- Ask before adding a dependency.

## Gotchas

- The backend reloads on save and **recreates the DB** (`RESET_DB_ON_STARTUP=true`): no migrations, seed data comes back.
- GraphQL fields are camelCase on the wire (`created_at` → `createdAt`).
- In Playwright, `getByLabel("Message")` also matches `aria-label="Messages"`: prefer `getByRole(role, { name })`.
- If `make check` fails only on formatting, run `make fmt`.
