#!/bin/bash
# His evening suit into hero.js and hero-lite.js: bash pack-hero.sh PYTHON_WITH_BPY WORK_FOLDER MESHOPTIMIZER_FOLDER (npm i meshoptimizer)
set -e; export SMOOTH=60 MUSCLE=.7 MOVES="walk:1:Walk_Loop:.62 point:1:Spell_Simple_Idle_Loop stagger:2:Idle_Shield_Break spent:2:Zombie_Idle_Loop thrown:2:Hit_Knockback:.3:.15"; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$2"
FINGERS=1 POSES_FILE="$here/poses.py" SUIT=evening "$1" "$here/../../hero/export3d.py" "$here/../../hero/body-heroic.npz" "$2/give.glb" "$here/../../library/motion/universal-1.glb" "$here/../../library/motion/universal-2.glb" > "$2/log.txt" 2>&1
python3 "$here/../../hero/head.py" "$2/give.glb" "${HEAD:-.91}"
python3 -c 'import base64,gzip,sys; open(sys.argv[2],"w").write("export const HERO = \""+base64.b64encode(gzip.compress(open(sys.argv[1],"rb").read(),9)).decode()+"\";\n")' "$2/give.glb" "$here/../hero.js"
node "$here/lite.mjs" "$2/give.glb" "$3" > "$here/../hero-lite.js"
