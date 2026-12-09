---
description: Implement the next (or given) slice from docs/features.json end to end, verify, and commit
argument-hint: "[slice id, e.g. S2] [extra instructions]"
---

Slice: $ARGUMENTS
(If no id is given, take the lowest id in `docs/features.json` with `"passes": false`.)

1. Say in 2–3 lines what you'll build: entities/fields, operations, rules + error codes, UI change.
   If the slice conflicts with SPEC.md or is ambiguous, ask me instead of guessing.
2. Build it with the `vertical-slice` skill (and `money-ledger` if money moves). Tests go in the same change,
   covering every acceptance criterion and its edge cases.
3. Verify: `make check` must be green (the Stop hook enforces it), then `make e2e` for the journey.
4. Close: set `"passes": true` for this slice, add 1–3 lines to `docs/PROGRESS.md` (decision and trade-off), then
   `git add -A && git commit -m "feat(<id>): <summary>"`.
5. Report in under 8 lines: what changed (files by layer), tests added, anything cut or deferred, and the next slice.
