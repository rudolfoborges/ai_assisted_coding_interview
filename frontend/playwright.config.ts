import { defineConfig, devices } from "@playwright/test";

/**
 * E2E tests drive the real app in a browser, like a user would.
 * Servers already running on :8080 / :3000 (e.g. `make dev`) are reused; otherwise both are
 * started here, the backend on a throwaway e2e.db.
 */
export default defineConfig({
  testDir: "./e2e",
  timeout: 30_000,
  expect: { timeout: 10_000 },
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [["list"]],
  use: {
    baseURL: "http://localhost:3000",
    trace: "retain-on-failure",
    screenshot: "only-on-failure",
  },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
  webServer: [
    {
      command: ".venv/bin/uvicorn app.main:app --app-dir src --port 8080",
      cwd: "../backend-python",
      url: "http://localhost:8080/api/health",
      reuseExistingServer: true,
      timeout: 60_000,
      env: { DATABASE_URL: "sqlite:///./e2e.db", RESET_DB_ON_STARTUP: "true" },
    },
    {
      command: "npm run dev",
      url: "http://localhost:3000",
      reuseExistingServer: true,
      timeout: 120_000,
    },
  ],
});
