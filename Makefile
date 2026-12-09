# One entry point for humans and agents. `make help` lists everything.
SHELL := /bin/bash
.DEFAULT_GOAL := help

BE := backend-python
FE := frontend
VENV := .venv/bin

.PHONY: help setup dev dev-backend dev-frontend check check-backend check-frontend test e2e \
        verify codegen fmt reset-db clean

help: ## List the available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

setup: ## Install backend (.venv) and frontend (node_modules) dependencies
	cd $(BE) && poetry install
	cd $(FE) && npm install

dev: ## Run backend :8080 and frontend :3000 together (Ctrl+C stops both)
	@trap 'kill 0' INT TERM EXIT; \
	$(MAKE) --no-print-directory dev-backend & \
	$(MAKE) --no-print-directory dev-frontend & \
	wait

dev-backend: ## Run only the API (REST /api, GraphQL /graphql) with auto-reload
	cd $(BE) && $(VENV)/uvicorn app.main:app --app-dir src --reload --port 8080

dev-frontend: ## Run only the Next.js app
	cd $(FE) && npm run dev

check: check-backend check-frontend ## Fast gate: format, lint, types, unit tests (the Stop hook runs this)

check-backend: ## ruff format + ruff lint + mypy + pytest
	@cd $(BE) && $(VENV)/ruff format --check --quiet . \
		|| { echo "Formatting drift. Fix: make fmt"; exit 1; }
	cd $(BE) && $(VENV)/ruff check --output-format=concise .
	cd $(BE) && $(VENV)/mypy --no-error-summary
	cd $(BE) && $(VENV)/pytest -q -p no:cacheprovider

check-frontend: ## prettier + eslint + tsc
	@cd $(FE) && npx prettier --check "**/*.{ts,tsx,js,jsx}" --log-level warn \
		|| { echo "Formatting drift. Fix: make fmt"; exit 1; }
	cd $(FE) && npx eslint . --max-warnings=0
	cd $(FE) && npx tsc --noEmit

test: ## Backend tests with coverage report
	cd $(BE) && $(VENV)/pytest --cov --cov-report=term-missing:skip-covered

e2e: ## Browser tests of the user journeys (starts servers if they are not running)
	cd $(FE) && npx playwright test

verify: check e2e ## Full definition of done: check + e2e

codegen: ## Export the GraphQL SDL and regenerate the frontend's typed hooks
	cd $(BE) && PYTHONPATH=src $(VENV)/python scripts/export_schema.py
	cd $(FE) && npm run codegen --silent

fmt: ## Auto-fix formatting and safe lint issues in both apps
	cd $(BE) && $(VENV)/ruff format --quiet . && $(VENV)/ruff check --fix --quiet . || true
	cd $(FE) && npx prettier --write "**/*.{ts,tsx,js,jsx}" --log-level warn

reset-db: ## Delete the local SQLite databases (recreated and seeded on next start)
	rm -f $(BE)/app.db $(BE)/e2e.db

clean: ## Remove caches and test artifacts
	rm -rf $(BE)/.mypy_cache $(BE)/.ruff_cache $(BE)/.pytest_cache $(BE)/.coverage \
		$(FE)/test-results $(FE)/playwright-report
