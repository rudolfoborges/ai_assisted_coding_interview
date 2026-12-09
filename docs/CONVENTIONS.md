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
| `ConflictError` | 409 | `conflict` | duplicates, reused idempotency key with another payload |
| `BusinessRuleError` | 422 | `business_rule_violation` | valid input that breaks a rule. Pass a specific code, e.g. `code="insufficient_funds"` |

Messages are written for the end user ("Insufficient funds: balance is $12.00"). `details` carries machine data.

## Validation

- Pydantic schemas in `app/schemas/` are the contract: `str_strip_whitespace`, `min_length`/`max_length`, `gt=0`.
- GraphQL resolvers validate with `parse_input(Schema, **fields)`, which raises the same 422 error as REST.
- Limits shared with the UI live in one constant (e.g. `MESSAGE_MAX_LENGTH`), mirrored in the frontend.

## Money (see the `money-ledger` skill)

- Store and transfer **integer minor units**: `amount_cents: int` plus `currency: str` (ISO-4217, default `"USD"`).
- Never use floats for money. Parse user input with `parseMoneyToCents`; display with `formatMoney`.
- Balance changes are **atomic**: conditional `UPDATE ... WHERE balance_cents >= :amount`, never read-then-write.
- History is **append-only**: corrections are new reversing entries, never edits or deletes.
- Write endpoints that move money accept an **`Idempotency-Key`** header, so a retry never double-charges.

## Time

- `utcnow()` and `UTCDateTime` columns: timezone-aware UTC everywhere. The UI formats in the user's locale.

## Tests

- One test module per slice per API (`test_<feature>_rest.py`, `test_<feature>_graphql.py`), plus
  `test_<feature>_service.py` for rule-heavy logic.
- Names describe behavior: `test_debit_rejects_amount_above_balance`.
- Arrange data with `tests/factories.py` (`make_<model>(db, **overrides)`).
- Cover the edges for every rule: happy path, invalid input, not found, rule violation, and boundary values (0, max, exact balance).
- The main user journey of each slice gets a Playwright spec in `frontend/e2e/`.

## Frontend

- Each feature in `src/features/<name>/` has its own `graphql.ts` and components; pages stay thin.
- Every data view handles **loading → error → empty → data**, in that order (see `MessageList.tsx`).
- Forms: labelled inputs, the submit button disabled while invalid or pending, inline error from the API (`errorMessage`), reset on success.
- Copy is short and specific ("Post message", not "Submit"). Amounts are right-aligned with `tabular-nums`.
- Status uses `Badge` tones: success = done/approved, warning = pending, danger = failed/declined.
