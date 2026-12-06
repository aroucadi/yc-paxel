#!/usr/bin/env bash
# yc-paxel — 60-second setup script for macOS, Linux, and Git Bash
set -euo pipefail

echo "========================================================================"
echo " yc-paxel — Universal Open Agent Skill Installer"
echo "========================================================================"

# Find Python 3
PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
elif command -v py >/dev/null 2>&1; then
    PYTHON_BIN="py"
else
    echo "ERROR: Python 3 standard library is required but not found on PATH." >&2
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Ensure scripts are executable on POSIX systems
if [ -f "$SCRIPT_DIR/paxel.sh" ]; then
    chmod +x "$SCRIPT_DIR/paxel.sh" || true
fi

# Run python installer
"$PYTHON_BIN" "$SCRIPT_DIR/scripts/install.py" --harness all --verify "$@"
