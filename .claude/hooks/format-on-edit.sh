#!/usr/bin/env bash
# PostToolUse (Edit|Write): format the file that was just written. Never blocks the agent.
#
# Deliberately NOT running `ruff check --fix` with all rules: it would delete an import the agent
# added one edit before using it. Only formatting and import sorting happen here; lint runs on Stop.
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
FILE="$(jq -r '.tool_input.file_path // empty' 2>/dev/null)"
[[ -z "$FILE" || ! -f "$FILE" ]] && exit 0

case "$FILE" in
  "$ROOT"/backend-python/*.py)
    cd "$ROOT/backend-python" || exit 0
    .venv/bin/ruff format --quiet "$FILE" >/dev/null 2>&1
    .venv/bin/ruff check --select I --fix --quiet "$FILE" >/dev/null 2>&1
    ;;
  "$ROOT"/frontend/src/generated/*)
    ;;
  "$ROOT"/frontend/*.ts | "$ROOT"/frontend/*.tsx | "$ROOT"/frontend/*.js | "$ROOT"/frontend/*.jsx | "$ROOT"/frontend/*.css)
    cd "$ROOT/frontend" || exit 0
    node_modules/.bin/prettier --write --log-level silent "$FILE" >/dev/null 2>&1
    ;;
esac
exit 0
