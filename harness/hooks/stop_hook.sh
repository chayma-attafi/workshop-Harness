#!/bin/bash
# ─────────────────────────────────────────────────────────────
# stop_hook.sh — example "Stop" hook (back-pressure / verification).
#
# Runs when the agent thinks it's finished. If verification fails, it prints
# errors to stderr and exits 2, which tells the harness to RE-ENGAGE the agent
# so it fixes the problem before actually stopping.
#
# On success it is SILENT — nothing enters the agent's context window.
# ─────────────────────────────────────────────────────────────
set -o pipefail

# Pretend project dir (in a real repo this is $CLAUDE_PROJECT_DIR)
PROJECT_DIR="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$PROJECT_DIR" || exit 1

# Run a fast check. Here we lint all python files with py_compile as a stand-in
# for a real typecheck/build. Swap in `tsc`, `cargo check`, `pytest -q`, etc.
OUTPUT=$(python3 -m py_compile ./*.py 2>&1)
STATUS=$?

if [ $STATUS -ne 0 ]; then
  echo "verification failed — fix these before stopping:" >&2
  echo "$OUTPUT" >&2
  exit 2          # exit 2 => harness re-engages the agent
fi

# success: stay silent so nothing bloats the context window
exit 0
