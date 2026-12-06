#!/usr/bin/env bash
# paxel.sh — Cross-platform POSIX launcher for YC Paxel (macOS, Linux, Git Bash)
set -euo pipefail

# Discover Python 3
PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
elif command -v py >/dev/null 2>&1; then
    PYTHON_BIN="py"
else
    echo "ERROR: Python 3 standard library is required but was not found on PATH." >&2
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RUNNER="$SCRIPT_DIR/scripts/paxel_runner.py"

# Default to --preflight if no arguments provided
if [ "$#" -eq 0 ]; then
    exec "$PYTHON_BIN" "$RUNNER" --preflight
else
    exec "$PYTHON_BIN" "$RUNNER" "$@"
fi
