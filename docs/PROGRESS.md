# Progress

> Short, append-only log. Agents add 1–3 lines per finished slice. It doubles as the demo script.

## Decisions and trade-offs
- SQLite with the schema recreated on start: no migrations during the MVP (see ARCHITECTURE.md).

## Log
- S0 messages: reference slice. REST + GraphQL share `message_service`; standard error envelope; e2e journey.

## Next (parked ideas, not in scope)
-
