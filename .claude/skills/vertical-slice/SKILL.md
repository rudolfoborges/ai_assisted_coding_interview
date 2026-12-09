---
name: vertical-slice
description: Step-by-step recipe to add a feature end to end (DB model → service → REST + GraphQL → tests → codegen → UI → e2e) following the repo's reference "messages" slice. Use whenever implementing a slice from docs/features.json or adding a new entity/endpoint/screen.
---

# Vertical slice recipe

Copy the shape of the `messages` slice. Open the matching reference file before writing each step.
Keep each step small and run the narrowest check after it.

## 0. Frame it (30 seconds)
- Read the slice in `docs/features.json` (acceptance criteria) and the matching part of `docs/SPEC.md`.
- Tell the human in 2–3 lines: entities/fields, operations, rules + error codes, UI change.

## 1. Model: `backend-python/src/app/models/<entity>.py`
- `class X(TimestampMixin, Base)`, UUID `id`, explicit `nullable`, `String(n)` limits, indexes for list ordering/filters.
- Money: `amount_cents: Mapped[int]`, `currency: Mapped[str] = mapped_column(String(3), default="USD")`.
- Invariants as DB constraints when cheap: `CheckConstraint("balance_cents >= 0")`, `UniqueConstraint(...)`.
- Register it in `models/__init__.py` (the architecture test fails otherwise) and add demo rows to `database/seed.py`.

## 2. Schemas: `backend-python/src/app/schemas/<entity>.py`
- `XCreate` (input, with `str_strip_whitespace` and `Field` limits) and `XRead` (`from_attributes=True`).
- Lists use `Page[XRead]` from `schemas/common.py`.

## 3. Service: `backend-python/src/app/services/<entity>_service.py`
- Plain functions `(db: Session, ...)`. All rules, queries and the commit live here.
- Raise `NotFoundError` / `BusinessRuleError(code="specific_code")` / `ConflictError` / `InvalidInputError`.
- Anything that moves money: follow the `money-ledger` skill (atomic update, append-only entries, idempotency).

## 4. Tests first for the rules: `backend-python/tests/`
- Add `make_<entity>` to `tests/factories.py`.
- `test_<entity>_rest.py`: 201 happy path, 422 validation, 404, each business rule (asserting `error.code`), boundaries.
- `test_<entity>_graphql.py`: the operations the UI uses + one error case asserting `extensions.code`.
- Run them: `cd backend-python && .venv/bin/pytest tests/test_<entity>_rest.py -q`

## 5. REST: `backend-python/src/app/api/rest/<entities>.py`
- Thin handlers calling the service, `response_model`, `status_code=201` on create; register the router in `api/rest/__init__.py`.

## 6. GraphQL: `backend-python/src/app/api/graphql/<entities>.py`
- `@strawberry.type` output, `@strawberry.input` input, `XQuery` / `XMutation` classes.
- Mutations validate with `parse_input(XCreate, ...)`. Add both classes to `merge_types` in `api/graphql/schema.py`.

## 7. Codegen
- Write the operations in `frontend/src/features/<feature>/graphql.ts` (use a fragment), then `make codegen`.

## 8. UI: `frontend/src/features/<feature>/`
- Components use the generated hooks and `~/components/ui` primitives. Handle loading → error → empty → data.
- Forms: labelled `InputField`s, disabled submit while invalid or pending, `Alert` with `errorMessage(error)`,
  `refetchQueries` after mutations. Money: `parseMoneyToCents` in, `formatMoney` out.
- Wire the page in `frontend/src/app/` (keep `page.tsx` thin).

## 9. E2E: `frontend/e2e/<feature>.spec.ts`
- The slice's main journey as the user would do it, plus one key rejection. Use `verify-ui` for how-to.

## 10. Close the slice
- `make check` (the Stop hook runs it too) and `make e2e`.
- `docs/features.json` → `"passes": true`; 1–3 lines in `docs/PROGRESS.md` (decision + trade-off).
- `git add -A && git commit -m "feat(<id>): <summary>"`.
