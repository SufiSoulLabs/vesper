#!/bin/bash
# Lays the game out as one folder that needs nothing else: bash by-heart/build.sh OUT, then serve OUT
set -e; here="$(cd "$(dirname "$0")" && pwd)"; top="$here/.."; mkdir -p "$1/vendor" "$1/people" "$1/music"
for f in "$here"/*.js; do node --check --input-type=module < "$f"; done   # a slip of the pen stops here and not in the browser
cp "$here"/*.js "$here"/index.html "$1/"; for p in input camera loop sharp sound keep foes alive blend meet mood eyes touch person cape braid fight footwork film; do cp "$top/library/parts/$p.js" "$1/"; done
cp "$top"/skyline/vendor/{three.module.min.js,three.core.min.js,GLTFLoader.js,BufferGeometryUtils.js,credits.txt,three-LICENSE.txt} "$1/vendor/"; for p in noor moth grandmother child woman heavy elder; do cp "$top/library/people/$p.glb" "$1/people/"; done; cp "$here"/music/*.mp3 "$1/music/" 2>/dev/null || true
