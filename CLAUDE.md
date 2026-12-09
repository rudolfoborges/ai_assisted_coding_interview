@AGENTS.md

## Claude Code specifics

- **Hooks** (`.claude/settings.json`): every Edit/Write is auto-formatted. When you stop, `make check`
  runs for the app(s) you touched and sends you the failures. Fix the cause; never weaken a test or a check to get green.
- A **SessionStart** hook prints the tickets with their status, the next ticket and recent commits. Start from there.
- **Flow** (skills vendored unchanged from mattpocock/skills, see `.claude/skills/THIRD_PARTY_NOTICES.md`):
  `/grill-with-docs <problem>` → `/to-spec` → `/to-tickets` → `/implement <ticket>` per ticket, which drives
  `/tdd` and closes with `/code-review`. Keep grilling, spec and tickets in one context window; `/clear` between tickets.
  `/diagnosing-bugs` when something breaks; `/retro` after a rehearsal to improve this harness.
- Keep the human in the loop: before a big change, say the plan in 2–3 lines. After it, summarize the diff in 2–3 lines.

## Agent skills

### Issue tracker

Local markdown: specs and tickets live in `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context: `GLOSSARY.md` and `docs/adr/` at the repo root, created lazily. See `docs/agents/domain.md`.
