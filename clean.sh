#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

echo "Cleaning project cache files in: $ROOT_DIR"

# Python cache directories
find . -type d -name "__pycache__" -prune -exec rm -rf {} +

# Python bytecode files
find . -type f \( -name "*.pyc" -o -name "*.pyo" \) -delete

# Common tool caches
rm -rf .pytest_cache .mypy_cache .ruff_cache .cache

# Coverage artifacts
rm -f .coverage coverage.xml
rm -rf htmlcov

echo "Cache cleanup complete."
