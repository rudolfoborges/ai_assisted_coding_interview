# SPEC: <product name>

> `/spec` fills this file in as `docs/SPEC.md`. Keep it to one screen: it is the contract for every slice.

## Problem
<!-- 1–2 sentences: who has what pain today. -->

## User and main journey
<!-- Persona in one line, then the happy path as 3–6 steps the demo will follow. -->
1.
2.
3.

## Scope

| MUST (demo breaks without it) | SHOULD (if time allows) | WON'T (said out loud as a cut) |
|---|---|---|
| | | |

## Data model
<!-- Entities, key fields with types (money = *_cents int), relations, invariants. -->

## API contract
<!-- GraphQL operations the UI uses + REST endpoints. Name the error codes for each rule. -->

## Business rules and edge cases
<!-- Each rule gets a test. e.g. "debit > balance → 422 insufficient_funds" -->

## Out of scope / production follow-ups
<!-- Auth, migrations, pagination at scale, observability, etc. -->
