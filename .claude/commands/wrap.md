---
description: Pre-demo pass - parallel review + QA, fix what matters, update README and the demo notes
argument-hint: "[minutes left]"
---

Time left: $ARGUMENTS minutes. We are wrapping up for the demo.

1. In parallel, run the `reviewer` subagent on everything since the harness commit (`git log` to find it) and the
   `qa` subagent on the journeys in `docs/SPEC.md`.
2. Merge their findings into one list ordered by severity. Fix only high-severity issues that fit the time left,
   each with a test. List the rest as known issues. Don't start new features.
3. `make verify` must be green.
4. Update the root `README.md` "Run it" section if commands changed, and add to `docs/PROGRESS.md`:
   - **Demo script:** the journey steps to click through
   - **Decisions and trade-offs:** 3 bullets
   - **Production next steps:** auth, Postgres + migrations, observability, plus domain-specific items
5. Commit `chore: wrap-up review fixes and demo notes`, then print the demo script and a 3-sentence summary
   I can say out loud.
