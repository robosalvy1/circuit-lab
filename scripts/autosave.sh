#!/usr/bin/env bash
# autosave.sh — commit every change in this repository and push it to GitHub.
#
# Usage: scripts/autosave.sh [source-label]
#   source-label  who triggered the save; shows up in the commit message.
#                 "claude-agent" (Stop hook), "timer" (systemd backstop), "manual" (default).
#
# Safe to run at any time, from any agent, as often as you like:
#   * one save at a time (flock), so parallel agents never fight over the index
#   * skips while a merge/rebase/cherry-pick is in progress or HEAD is detached
#   * never commits files over 45 MB (GitHub rejects >100 MB, warns >50 MB);
#     such files are unstaged and listed in the log so a human can add them to .gitignore
#   * never force-pushes; if the remote moved ahead it rebases once, and on conflict it
#     aborts the rebase and leaves everything committed locally for a human to resolve
#
# Log: <git-common-dir>/autosave.log (i.e. .git/autosave.log)

set -uo pipefail

SOURCE="${1:-manual}"
MAX_BYTES=$((45 * 1024 * 1024))

REPO_ROOT="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel 2>/dev/null)" || exit 0
cd "$REPO_ROOT" || exit 0

COMMON_DIR="$(git rev-parse --path-format=absolute --git-common-dir)"
GIT_DIR="$(git rev-parse --path-format=absolute --git-dir)"
LOG="$COMMON_DIR/autosave.log"

log() { printf '%s [%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$SOURCE" "$*" >>"$LOG"; }

exec 9>"$COMMON_DIR/autosave.lock"
if ! flock -w 60 9; then
  log "lock busy for 60s; skipping this save"
  exit 0
fi

for marker in MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD rebase-merge rebase-apply; do
  if [ -e "$GIT_DIR/$marker" ]; then
    log "skip: $marker in progress"
    exit 0
  fi
done

BRANCH="$(git symbolic-ref --short -q HEAD)" || { log "skip: detached HEAD"; exit 0; }

git add -A

# Unstage anything too large for GitHub.
while IFS= read -r -d '' path; do
  [ -f "$path" ] || continue
  size=$(stat -c %s -- "$path" 2>/dev/null || echo 0)
  if [ "$size" -gt "$MAX_BYTES" ]; then
    git restore --staged -- "$path"
    log "NOT SAVED (too large: $((size / 1024 / 1024)) MB): $path — add it to .gitignore"
  fi
done < <(git diff --cached --name-only -z --diff-filter=AM)

if ! git diff --cached --quiet; then
  count=$(git diff --cached --name-only | wc -l | tr -d ' ')
  msg="autosave: ${count} file(s) from ${SOURCE}, $(date '+%Y-%m-%d %H:%M')"
  if [ "$SOURCE" = "claude-agent" ]; then
    msg="$msg"$'\n\n'"Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
  fi
  if git commit -q -m "$msg"; then
    log "committed ${count} file(s) on ${BRANCH}"
  else
    log "commit failed"
    exit 0
  fi
fi

git remote get-url origin >/dev/null 2>&1 || { log "no 'origin' remote; committed locally only"; exit 0; }

if git rev-parse -q --verify "@{u}" >/dev/null 2>&1; then
  ahead=$(git rev-list --count "@{u}..HEAD")
else
  ahead=1
fi
[ "$ahead" -gt 0 ] || exit 0

if git push -q -u origin "$BRANCH" >>"$LOG" 2>&1; then
  log "pushed ${BRANCH}"
  exit 0
fi

log "push rejected; trying one rebase onto origin/${BRANCH}"
if git pull -q --rebase origin "$BRANCH" >>"$LOG" 2>&1 && git push -q -u origin "$BRANCH" >>"$LOG" 2>&1; then
  log "pushed ${BRANCH} after rebase"
else
  git rebase --abort >/dev/null 2>&1 || true
  log "PUSH FAILED — work is committed locally on ${BRANCH}; a human must resolve the divergence"
fi
exit 0
