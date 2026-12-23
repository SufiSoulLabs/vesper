#!/bin/bash
# Rebuilds hero.js: bash pack.sh PYTHON_WITH_BPY LIBRARY1.glb LIBRARY2.glb WORK_FOLDER
set -e; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$4"
"$1" "$here/../hero/export3d.py" give "$4/give.glb" "$2" "$3" > "$4/give.log" 2>&1
"$1" -c 'import base64,sys; open(sys.argv[2],"w").write("export const HERO = \""+base64.b64encode(open(sys.argv[1],"rb").read()).decode()+"\";\n")' "$4/give.glb" "$here/hero.js"
