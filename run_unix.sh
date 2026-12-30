#!/usr/bin/env sh
set -e
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
PYTHON_BIN=python3
if [ -n "$PYTHON" ]; then PYTHON_BIN="$PYTHON"; fi
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    echo "Python 3.9 or newer was not found. Set the PYTHON environment variable." >&2
    exit 127
fi
exec "$PYTHON_BIN" "$SCRIPT_DIR/umber_finch_check.py" "$@"
