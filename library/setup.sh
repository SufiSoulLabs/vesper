#!/bin/bash
# Everything the workshop needs on a freshly wiped machine: bash library/setup.sh WORK_FOLDER (outside the repository; about 1.5 GB and a few minutes)
# Gives WORK/py/bin/python (Blender 5.3 without a window, numpy, pillow, cairosvg, opencv) and WORK/node_modules/meshoptimizer. All free.
# Not needed for a game that borrows a finished hero or has none: then only Node and Playwright, which the machine already has.
set -e; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; W="$(cd "$1" && pwd)"
py=$(command -v python3.13 || true); [ -n "$py" ] || { command -v uv >/dev/null && uv python install 3.13 && py=$(uv python find 3.13); } || true
[ -n "$py" ] || { echo "Blender from pip needs exactly Python 3.13. Install it, then run this again."; exit 1; }
[ -x "$W/py/bin/python" ] || "$py" -m venv "$W/py"; "$W/py/bin/python" -m pip install -q -r "$here/requirements.txt"
[ -d "$W/node_modules/meshoptimizer" ] || npm install --silent --no-audit --no-fund --prefix "$W" meshoptimizer@1.3.0
"$W/py/bin/python" -c "import bpy, numpy, PIL; print('Blender', bpy.app.version_string, 'ready')"; node -e "require('$W/node_modules/meshoptimizer'); console.log('mesh packer ready')"; node -e "require('playwright'); console.log('browser ready')"
echo "Hero again from nothing: bash painting/making/pack-hero.sh $W/py/bin/python $W/suit $W/node_modules/meshoptimizer"
