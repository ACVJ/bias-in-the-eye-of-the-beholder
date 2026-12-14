#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

[ -d "$HERE/.venv" ] || python3 -m venv "$HERE/.venv"
source "$HERE/.venv/bin/activate"

pip install -q -r "$HERE/requirements.txt"