#!/bin/bash
# Rebuilds hero.js: bash pack.sh PYTHON_WITH_BPY LIBRARY1.glb LIBRARY2.glb WORK_FOLDER BODY.npz (from hero/human.py) MESHOPTIMIZER_FOLDER (npm i meshoptimizer)
set -e; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$4"
"$1" "$here/../hero/export3d.py" "$5" "$4/give.glb" "$2" "$3" > "$4/give.log" 2>&1
"$1" -c 'import base64,gzip,sys; open(sys.argv[2],"w").write("export const HERO = \""+base64.b64encode(gzip.compress(open(sys.argv[1],"rb").read(),9)).decode()+"\";\n")' "$4/give.glb" "$here/hero.js"
"$1" -c 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=90)' "$4/face.png" "$here/face.webp"
node "$here/lite.mjs" "$4/give.glb" "$6" > "$here/hero-lite.js"
