#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

[ -d "$HERE/.venv" ] || python3 -m venv "$HERE/.venv"
source "$HERE/.venv/bin/activate"

pip install -q -r "$HERE/requirements.txt"

pip install -q ipykernel
python -m ipykernel install --user --name nlp_exam --display-name "Python (nlp_exam)"