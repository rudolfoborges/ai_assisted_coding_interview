@AGENTS.md

## Claude Code specifics

- **Hooks** (`.claude/settings.json`): every Edit/Write is auto-formatted. When you stop, `make check`
  runs for the app(s) you touched and sends you the failures. Fix the cause; never weaken a test or a check to get green.
- A **SessionStart** hook prints the slice status and recent commits. Start from there.
- **Commands:** `/grill-with-docs <problem>` interviews the human in rounds and writes `GLOSSARY.md` / ADRs,
  `/spec <problem>` writes SPEC.md and features.json, `/slice [id]` builds the next slice,
  `/wrap` runs review + QA and prepares the demo notes.
- **Skills:** `vertical-slice`, `money-ledger`, `verify-ui`. **Subagents:** `reviewer` (read-only), `qa` (browser + edge cases).
- Implement slices in the main thread, one at a time. Use subagents in parallel only for independent,
  read-heavy work (review, QA, exploring).
- Keep the human in the loop: before a big change, say the plan in 2–3 lines. After it, summarize the diff in 2–3 lines.
