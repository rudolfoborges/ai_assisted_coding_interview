---
name: money-ledger
description: Patterns for features that store or move money (accounts, balances, transactions, transfers, cards, limits, expenses, refunds). Covers integer cents, atomic balance updates that cannot overdraw under concurrency, an append-only ledger, idempotency keys and the tests to write. Use before modeling or changing anything with an amount.
---

# Money and ledger patterns

## Rules
1. **Integer minor units.** `amount_cents: int` + `currency: str(3)`. No floats or Decimal on the wire.
   Validate `amount_cents > 0` in the schema; direction comes from the operation (credit/debit), not the sign.
2. **Atomic balance changes.** One conditional `UPDATE`, never read-check-write (two requests would both pass the check).
3. **Append-only history.** Every balance change writes a ledger entry in the same transaction.
   Corrections are reversing entries. Invariant: `balance_cents == sum(entries.amount_cents)`.
4. **Idempotency.** Mutations that move money accept an idempotency key (REST header `Idempotency-Key`,
   GraphQL input field `idempotencyKey`). Same key + same payload → return the original result;
   same key + different payload → `ConflictError(code="idempotency_key_reused")`.
5. **Defense in depth.** `CheckConstraint("balance_cents >= 0")` on the table, unique index on `idempotency_key`.

## Model sketch
```python
class Account(TimestampMixin, Base):
    __tablename__ = "accounts"
    __table_args__ = (CheckConstraint("balance_cents >= 0", name="ck_accounts_balance_non_negative"),)
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(100))
    currency: Mapped[str] = mapped_column(String(3), default="USD")
    balance_cents: Mapped[int] = mapped_column(default=0)

class LedgerEntry(TimestampMixin, Base):
    __tablename__ = "ledger_entries"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("accounts.id"), index=True)
    kind: Mapped[str] = mapped_column(String(20))           # "credit" | "debit" | "reversal"
    amount_cents: Mapped[int]                               # signed: +credit, -debit
    balance_after_cents: Mapped[int]
    description: Mapped[str] = mapped_column(String(255), default="")
    idempotency_key: Mapped[str | None] = mapped_column(String(100), unique=True)
```

## Atomic debit in the service
```python
def debit(db: Session, account_id: UUID, data: DebitCreate, idempotency_key: str | None) -> LedgerEntry:
    if idempotency_key and (prior := _find_by_key(db, idempotency_key)):
        if prior.account_id != account_id or prior.amount_cents != -data.amount_cents:
            raise ConflictError("Idempotency key reused with a different request",
                                code="idempotency_key_reused")
        return prior
    get_account(db, account_id)  # raises NotFoundError -> 404
    rowcount = db.execute(
        update(Account)
        .where(Account.id == account_id, Account.balance_cents >= data.amount_cents)
        .values(balance_cents=Account.balance_cents - data.amount_cents)
    ).rowcount  # type: ignore[attr-defined]
    if rowcount == 0:
        db.rollback()
        raise BusinessRuleError("Insufficient funds", code="insufficient_funds",
                                details={"requested_cents": data.amount_cents})
    balance = db.scalar(select(Account.balance_cents).where(Account.id == account_id))
    entry = LedgerEntry(account_id=account_id, kind="debit", amount_cents=-data.amount_cents,
                        balance_after_cents=balance, description=data.description,
                        idempotency_key=idempotency_key)
    db.add(entry)
    db.commit()
    return entry
```
Credit is the same without the balance condition. A transfer is debit + credit in **one** commit.
Lock order by account id if you ever need explicit locks (avoids deadlocks on Postgres).

## Tests to write (each asserts the error code)
- debit of exactly the balance succeeds and leaves 0; balance + 1 cent → 422 `insufficient_funds`, balance unchanged
- amount 0, negative, or a non-integer → 422 `validation_error`
- unknown account → 404 `not_found`
- same idempotency key twice → one entry, same response; same key with another amount → 409 `idempotency_key_reused`
- after a sequence of operations: `balance_cents == sum(ledger amounts)`
- transfer to the same account → 422; transfer leaves both balances consistent

## Talking points for the interview
- Why cents: floats can't represent 0.10 exactly; rounding errors become money.
- Why a conditional UPDATE: the check and the write are one atomic statement, so concurrent debits can't both pass.
- Why append-only: auditability. Balances can be rebuilt from history; refunds are new entries.
- Production next steps: Postgres row-level locking/serializable for multi-row invariants, an outbox for events,
  reconciliation jobs, an idempotency TTL.
