# Conventions

## API

- REST: plural nouns (`/api/accounts`, `/api/accounts/{id}/transactions`). `POST` returns **201** with the created resource.
- List endpoints return `Page[T]`: `{"items": [...], "total": n, "limit": 20, "offset": 0}` (max limit 100).
- GraphQL: queries are nouns (`accounts`, `account(id)`); mutations are `verbNoun(input: VerbNounInput!)`.
- IDs are UUIDs. Timestamps are ISO-8601 UTC.

## Errors

Services raise `app.core.errors.*`. REST maps them to `{"error": {"code", "message", "details"}}`;
GraphQL puts the same code in `errors[].extensions.code`.

| Error class | HTTP | Default code | Use for |
|---|---|---|---|
| `InvalidInputError` | 422 | `validation_error` | malformed input (also used for Pydantic failures) |
| `NotFoundError` | 404 | `not_found` | unknown id |
| `ConflictError` | 409 | `conflict` | duplicates: a unique value already taken |
| `BusinessRuleError` | 422 | `business_rule_violation` | valid input that breaks a rule. Pass a specific code, e.g. `code="event_full"` |

Messages are written for the end user ("This event is full: 50 of 50 spots taken"). `details` carries machine data.

## Validation

- Pydantic schemas in `app/schemas/` are the contract: `str_strip_whitespace`, `min_length`/`max_length`, `gt=0`.
- GraphQL resolvers validate with `parse_input(Schema, **fields)`, which raises the same 422 error as REST.
- Limits shared with the UI live in one constant (e.g. `MESSAGE_MAX_LENGTH`), mirrored in the frontend.

## Time

- `utcnow()` and `UTCDateTime` columns: timezone-aware UTC everywhere. The UI formats in the user's locale.

## Tests

- One test module per slice per API (`test_<feature>_rest.py`, `test_<feature>_graphql.py`), plus
  `test_<feature>_service.py` for rule-heavy logic.
- Names describe behavior: `test_register_rejects_when_event_is_full`.
- Arrange data with `tests/factories.py` (`make_<model>(db, **overrides)`).
- Cover the edges for every rule: happy path, invalid input, not found, rule violation, and boundary values (0, max, exactly at the limit).
- The main user journey of each slice gets a Playwright spec in `frontend/e2e/`.

## Frontend

- Each feature in `src/features/<name>/` has its own `graphql.ts` and components; pages stay thin.
- Every data view handles **loading → error → empty → data**, in that order (see `MessageList.tsx`).
- Forms: labelled inputs, the submit button disabled while invalid or pending, inline error from the API (`errorMessage`), reset on success.
- Copy is short and specific ("Post message", not "Submit"). Amounts are right-aligned with `tabular-nums`.
- Status uses `Badge` tones with text and icon, never color alone; the tone of each status is in `docs/DESIGN.md`.
