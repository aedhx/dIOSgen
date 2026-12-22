#!/usr/bin/env bash
# Installs the pinned, patched engine into engine/.venv. Safe to run again.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
python_bin="${PYTHON_BIN:-/opt/homebrew/bin/python3.13}"
if [[ ! -x "$python_bin" ]]; then
    echo 'Python 3.13 is required: brew install python@3.13' >&2
    exit 1
fi
[[ -x "$here/.venv/bin/python3" ]] || "$python_bin" -m venv "$here/.venv"
python="$here/.venv/bin/python3"
"$python" -m pip install --require-hashes -r "$here/requirements.lock"
# Reinstall unpatched every time, so the patches always apply to clean files.
"$python" -m pip install --no-deps --force-reinstall -r "$here/requirements.txt"
site="$("$python" -c 'import pathlib, ios_homescreen; print(pathlib.Path(ios_homescreen.__file__).parent.parent)')"
for p in "$here"/patches/*.patch; do
    /usr/bin/patch --batch --forward --no-backup-if-mismatch -p1 -d "$site" < "$p"
done
echo "Engine ready: $python"
