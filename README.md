# Brex AI Assisted Interview Playground

A full-stack starter (FastAPI backend + Next.js frontend) set up as a harness for AI-assisted development:
a coding agent can build vertical slices on its own, with fast, enforced feedback.

## Quick start

```bash
make setup     # backend .venv + frontend node_modules
make dev       # API on :8080 (REST /api, GraphQL /graphql, docs /docs) + UI on :3000
make check     # format + lint + types + unit tests, both apps (~7 s)
make e2e       # Playwright journeys in a real browser
make help      # everything else (codegen, fmt, test, reset-db, verify)
```

| File | Purpose |
|---|---|
| `AGENTS.md` / `CLAUDE.md` | The agent's map: commands, layer rules, definition of done |
| `docs/ARCHITECTURE.md`, `docs/CONVENTIONS.md` | Where code goes; errors, validation, tests |
| `.scratch/<feature>/` | Spec and tickets (local issue tracker, created by `/to-spec` and `/to-tickets`) |
| `docs/agents/` | Issue tracker and domain-doc rules the skills read |
| `.claude/` | Hooks (format on edit, quality gate on stop, state on session start) and skills: `/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement` |
| `.claude/skills/THIRD_PARTY_NOTICES.md` | Source, pinned commit and MIT license of the vendored [mattpocock/skills](https://github.com/mattpocock/skills) |
| `docs/HARNESS.md` | Guide to every harness piece: where it lives and what it is for (pt-BR) |
| `docs/PLAYBOOK.md` | Interview playbook (pt-BR) |

## Project structure

```
├── backend-python/          # FastAPI + SQLAlchemy + Strawberry GraphQL
│   ├── src/app/
│   │   ├── api/rest/        # REST routers (thin)
│   │   ├── api/graphql/     # GraphQL types and resolvers (thin)
│   │   ├── services/        # business rules, queries, transactions
│   │   ├── schemas/         # Pydantic contracts
│   │   ├── models/          # SQLAlchemy models
│   │   ├── database/        # engine, session, seed
│   │   └── core/            # settings, domain errors
│   ├── tests/               # API, architecture and schema-export tests
│   └── schema.graphql       # exported SDL (make codegen)
├── frontend/                # Next.js 15 (App Router) + Apollo + Tailwind v4
│   ├── src/app/             # pages
│   ├── src/features/        # one folder per feature (operations + components)
│   ├── src/components/ui/   # design-system primitives
│   ├── src/lib/             # Apollo client, formatting, error helpers
│   ├── src/generated/       # typed hooks generated from the SDL
│   └── e2e/                 # Playwright journeys
├── docs/
└── Makefile
```

Layer rules and the reference `messages` slice are described in `docs/ARCHITECTURE.md`.

## Prerequisites

- Python 3.11+ and Poetry (backend)
- Node.js 18+ and npm (frontend)

## Development

| What | URL |
|---|---|
| UI | http://localhost:3000 |
| REST API + OpenAPI docs | http://localhost:8080/api, http://localhost:8080/docs |
| GraphQL + GraphiQL | http://localhost:8080/graphql |

Run the apps separately with `make dev-backend` and `make dev-frontend`. The backend recreates and seeds
its SQLite database on every start (no migrations in the MVP); `make reset-db` deletes it.

### GraphQL types

`make codegen` exports the backend schema to `backend-python/schema.graphql` and regenerates the frontend's
typed hooks in `frontend/src/generated/graphql.ts`. The backend does not need to be running.
Run it after any change to the schema or to a `gql` operation; a backend test fails while the export is stale.

Example operations:

```graphql
query {
  latestMessages(limit: 10) {
    id
    content
    createdAt
  }
}

mutation {
  createMessage(input: { content: "Hello" }) {
    id
    content
    createdAt
  }
}
```

### Tests

```bash
make test      # backend tests with coverage
make e2e       # browser journeys (starts the servers if they are not running)
make verify    # check + e2e: the full definition of done
```
