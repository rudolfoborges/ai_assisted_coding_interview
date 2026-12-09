#!/usr/bin/env bash
# SessionStart: hand a fresh context window the current state in ~15 lines (stdout -> context).
# Tickets come from the local tracker in .scratch/ (see docs/agents/issue-tracker.md). bash 3.2 compatible.
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
cd "$ROOT" || exit 0
shopt -s nullglob

echo "## Harness state (from .claude/hooks/session-context.sh)"

specs=(.scratch/*/spec.md)
tickets=(.scratch/*/issues/*.md)
if [[ ${#specs[@]} -eq 0 && ${#tickets[@]} -eq 0 ]]; then
  echo "No spec yet. Flow: /grill-with-docs <problem> -> /to-spec -> /to-tickets -> /implement <ticket>."
else
  for spec in "${specs[@]}"; do echo "Spec: $spec"; done
  next=""
  for ticket in "${tickets[@]}"; do
    title=$(sed -n 's/^# //p' "$ticket" | head -1)
    status=$(grep -m1 -iE '^[*]*status' "$ticket" | sed -E 's/^[*]*[Ss]tatus[*:]*[[:space:]]*//; s/[*]//g')
    case "$(echo "$status" | tr '[:upper:]' '[:lower:]')" in
      done | resolved | closed) mark="x" ;;
      *)
        mark=" "
        [[ -z "$next" ]] && next="$ticket"
        ;;
    esac
    echo "- [$mark] ${title:-$ticket} (${status:-no status})"
  done
  if [[ ${#tickets[@]} -eq 0 ]]; then
    echo "No tickets yet: run /to-tickets."
  elif [[ -n "$next" ]]; then
    echo "Next ticket: /implement $next"
  else
    echo "All tickets done."
  fi
fi

if git rev-parse --git-dir >/dev/null 2>&1; then
  echo "Recent commits:"
  git log --oneline -5 2>/dev/null | sed 's/^/  /'
  echo "Uncommitted files: $(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')"
fi

up() { [[ "$(curl -s -o /dev/null -w '%{http_code}' --max-time 1 "$1")" == "200" ]] && echo up || echo down; }
echo "Servers: backend $(up http://localhost:8080/api/health), frontend $(up http://localhost:3000)"
echo "Rules and commands: AGENTS.md. Skills and tracker: CLAUDE.md (Agent skills)."
exit 0
