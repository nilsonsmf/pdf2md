#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -x "venv/bin/python" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

PYTHON="$SCRIPT_DIR/venv/bin/python"

echo "Installing dependencies..."
"$PYTHON" -m pip install -r requirements.txt -q

echo "Starting PDF to Markdown Converter..."
exec "$PYTHON" app.py
