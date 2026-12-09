#!/usr/bin/env bash
# Stop: run the fast quality gate for each app whose files changed since its last green run.
#   exit 0 -> the agent may stop
#   exit 2 -> stderr goes back to the agent, which keeps working on the failure
# After 3 failed rounds in a row it lets the agent stop and tells the human, so it never loops forever.
# Set HARNESS_SKIP_CHECK=1 to disable it (e.g. while pairing on something exploratory).
#
# "Changed" = a content hash of the app's tracked + untracked, non-ignored files (git), so edits,
# new files and deletions all count, commits don't, and caches/build output never do.
set -uo pipefail

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
STATE="$ROOT/.claude/.state"
FAILS="$STATE/consecutive-failures"
MAX_ROUNDS=3
mkdir -p "$STATE"
cat >/dev/null # consume the hook input
cd "$ROOT" || exit 0

[[ "${HARNESS_SKIP_CHECK:-}" == "1" ]] && exit 0

tree_hash() {
  if ! git rev-parse --git-dir >/dev/null 2>&1; then
    echo "no-git-$RANDOM$RANDOM" # not a git repo: always "changed"
    return
  fi
  git ls-files -c -o --exclude-standard -- "$1" |
    while IFS= read -r f; do [[ -f "$f" ]] && printf '%s\n' "$f"; done >"$STATE/paths-$1"
  { cat "$STATE/paths-$1"; git hash-object --stdin-paths <"$STATE/paths-$1"; } | shasum | cut -d' ' -f1
}

# Plain variables, no associative arrays: macOS ships bash 3.2.
be_hash="$(tree_hash backend-python)"
fe_hash="$(tree_hash frontend)"
targets=()
[[ "$be_hash" != "$(cat "$STATE/green-backend-python" 2>/dev/null)" ]] && targets+=(check-backend)
[[ "$fe_hash" != "$(cat "$STATE/green-frontend" 2>/dev/null)" ]] && targets+=(check-frontend)
[[ ${#targets[@]} -eq 0 ]] && exit 0

output="$(make --no-print-directory "${targets[@]}" 2>&1)"
status=$?

if [[ $status -eq 0 ]]; then
  echo "$be_hash" >"$STATE/green-backend-python"
  echo "$fe_hash" >"$STATE/green-frontend"
  rm -f "$FAILS"
  exit 0
fi

rounds=$(($(cat "$FAILS" 2>/dev/null || echo 0) + 1))
if ((rounds > MAX_ROUNDS)); then
  rm -f "$FAILS"
  printf '{"systemMessage": "Quality gate (make %s) still failing after %d fix rounds. Over to you."}\n' \
    "${targets[*]}" "$MAX_ROUNDS"
  exit 0
fi
echo "$rounds" >"$FAILS"

{
  echo "Quality gate failed: make ${targets[*]} (round $rounds/$MAX_ROUNDS)."
  echo "Fix the root cause and stop again. Never weaken, skip or delete a test or check to get green."
  echo "If formatting is the only issue, run: make fmt"
  echo "----- last 60 lines -----"
  echo "$output" | tail -n 60
} >&2
exit 2
