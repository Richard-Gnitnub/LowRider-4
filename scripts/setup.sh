#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
if ! command -v uv >/dev/null; then
    printf '%s\n' 'Install uv from https://docs.astral.sh/uv/getting-started/installation/.' >&2
    exit 1
fi
export UV_PROJECT_ENVIRONMENT="$PWD/.venv"
uv sync --locked --python "${LOWRIDER_PYTHON:-3.12.3}"
exec .venv/bin/python -m lowrider4 doctor
