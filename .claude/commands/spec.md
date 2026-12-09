---
description: Turn the interview problem into docs/SPEC.md and a sliced docs/features.json (no code)
argument-hint: <problem statement + my scoping decisions>
---

Problem and my decisions so far:

$ARGUMENTS

Plan the product. **Write no application code in this step.**

0. If `/grill-with-docs` ran earlier in this conversation, its answers are **decisions**: carry each one into
   the spec precisely (numbers, defaults, ordering, the explicit "no"s). Don't soften them into vague prose.
   Use the terms from `GLOSSARY.md` for entities, fields and UI copy, and respect `docs/adr/` if they exist.
   Questions the grilling left open become stated assumptions.
1. If something still blocks the plan, ask me at most 3 short questions, then stop and wait.
   Otherwise state your assumptions in the spec and continue.
2. Write `docs/SPEC.md` from `docs/SPEC.template.md`. Keep it to one screen:
   - the main journey as 3–6 concrete steps (the demo script)
   - MUST / SHOULD / WON'T. MUST is the smallest set that makes the journey work end to end and production-credible.
   - data model with types (money as `*_cents: int`), API operations, each business rule with its error code
3. Replace `docs/features.json` (keep S0 messages as is) with 3–6 **vertical** slices, ordered so the
   demo works after every slice: the riskiest MUST first, SHOULDs last. Each slice has `id`, `title`,
   `user_story`, testable `acceptance` criteria (including the edge cases), the `tests` it will add,
   and `"passes": false`. A slice should take ~5–8 minutes.
4. If the domain involves money, apply the `money-ledger` skill to the data model and rules.
5. Reply with: the journey, the slice list (one line each), the cuts (WON'T) and the open risks. Under 15 lines.
   Then wait for my approval before building.
