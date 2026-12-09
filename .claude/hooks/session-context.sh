#!/usr/bin/env bash
# SessionStart: hand a fresh context window the current state in ~15 lines (stdout -> context).
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$ROOT" || exit 0

echo "## Harness state (from .claude/hooks/session-context.sh)"

if [[ -f docs/features.json ]] && command -v jq >/dev/null; then
  jq -r '"Product: \(.product)",
         (.slices[] | "- [\(if .passes then "x" else " " end)] \(.id) \(.title)"),
         "Next slice: \(([.slices[] | select(.passes | not)][0]) as $n
                        | if $n then "\($n.id) \($n.title)" else "none (all slices pass)" end)"' \
    docs/features.json 2>/dev/null
fi

if git rev-parse --git-dir >/dev/null 2>&1; then
  echo "Recent commits:"
  git log --oneline -5 2>/dev/null | sed 's/^/  /'
  echo "Uncommitted files: $(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')"
fi

up() { [[ "$(curl -s -o /dev/null -w '%{http_code}' --max-time 1 "$1")" == "200" ]] && echo up || echo down; }
echo "Servers: backend $(up http://localhost:8080/api/health), frontend $(up http://localhost:3000)"
echo "Rules and commands: AGENTS.md. Decisions so far: docs/PROGRESS.md."
exit 0
