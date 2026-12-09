---
name: verify-ui
description: How to verify a frontend change the way a user would, with Playwright journeys in frontend/e2e and a quick visual check. Use after any UI change and before marking a slice as passing. Unit tests and curl are not enough to call a UI done.
---

# Verify the UI like a user

## 1. Write or extend the journey spec
`frontend/e2e/<feature>.spec.ts`, modeled on `e2e/messages.spec.ts`:
- One `test()` per journey from `docs/SPEC.md`: start at `page.goto("/")`, act through visible controls, assert visible outcomes.
- Selectors: `getByRole(role, { name })` first, then `getByText`. Avoid CSS selectors and test ids.
  Careful: `getByLabel("Message")` also matches `aria-label="Messages"`. Use `getByRole("textbox", { name: "Message" })`.
- Make data unique per run (`` `Coffee ${Date.now()}` ``); the e2e DB is reset on server start, not between tests.
- Assert the key rejection too (e.g. an overdraft shows the error message, and the balance is unchanged).

## 2. Run it
```bash
make e2e                                              # all journeys; starts servers if needed
cd frontend && npx playwright test e2e/x.spec.ts      # one file
```
On failure, read `frontend/test-results/<test>/error-context.md` (page snapshot at the failure) before changing code.

## 3. Look at it
If a browser tool is available (Playwright MCP, Claude in Chrome or the built-in browser), open
http://localhost:3000, take a screenshot, and check:
- loading, empty and error states look intentional; no layout jump
- amounts are right-aligned and formatted with `formatMoney`; dates are readable
- the primary action is obvious; errors appear next to what caused them
- keyboard: Tab reaches every control; Enter submits forms

## 4. Report
Say what you verified (journeys, states) and what you could not (e.g. "no browser tool, verified via Playwright only").
