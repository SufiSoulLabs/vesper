#!/bin/bash
# One person, from nothing to a picture beside Vesper: bash hero/person.sh WORK_FOLDER NAME [NAME ...]      (WORK_FOLDER outside the repository)
# NAME is an entry in folk.py: WHO (body, face, skin), STAND (how they stand) and a function of the same name (clothes and hair). Change it, run this, look at WORK/full.png and WORK/face.png, change it again. Seconds, not minutes, after the first time.
# The first time it fetches the free body data (MakeHuman, CC0, 107 MB) and builds the painting for its light. When the person is right: copy WORK/people/NAME.glb to library/people/.
set -eo pipefail; here="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$1/people"; W="$(cd "$1" && pwd)"; shift; [ -n "$1" ] || { echo "Which person?"; exit 1; }
py="$W/py/bin/python"; [ -x "$py" ] || { python3 -m venv "$W/py"; "$py" -m pip install -q numpy pillow; }
D="$W/body/anny/data"; [ -d "$D/mpfb2" ] || { mkdir -p "$W/get" "$W/body"; "$py" -m pip download -q --no-deps anny==0.6.2 -d "$W/get"; "$py" -I -m zipfile -e "$W"/get/anny-*.whl "$W/body"; }
"$py" "$here/hero/folk.py" "$D/mpfb2" "$D/faceunits01/targets/faceunits" "$W/people" "$(IFS=,; echo "$*")" | grep -v "^empty\|^POINTS"
[ -f "$W/game/index.html" ] || bash "$here/painting/build.sh" "$W/game" > "$W/build.txt"; cp "$here/painting/look.js" "$W/game/look.js"
port=${PORT:-8391}; (cd "$W/game" && exec python3 -m http.server "$port" > /dev/null 2>&1) & server=$!; trap 'kill $server' EXIT; sleep 1; names="$(IFS=,; echo "$*")"; bad=0; jobs=()
for m in full face; do timeout 110 node "$here/painting/check/lineup.cjs" "$port" "$W/people" "$W/$m.png" $m "$names" & jobs+=($!); done; for j in "${jobs[@]}"; do wait $j || bad=1; done; [ $bad = 0 ] && echo "Look: $W/full.png (front, then behind) and $W/face.png"; exit $bad
