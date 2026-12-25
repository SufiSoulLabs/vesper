#!/bin/bash
# The painting is Vesper with a few files changed. This lays them over a copy of the rest: bash build.sh OUT_FOLDER, then serve OUT_FOLDER
set -e; here="$(cd "$(dirname "$0")" && pwd)"; sky="$here/../skyline"; mkdir -p "$1/vendor" "$1/score"
for f in hero.js hero-lite.js face.webp cape.js sharp.js warn.js street.js people.js places.js sound.js display.woff2 fonts-LICENSE.txt vendor/three.module.min.js vendor/three.core.min.js vendor/GLTFLoader.js vendor/BufferGeometryUtils.js vendor/three-LICENSE.txt vendor/credits.txt score/calm.mp3 score/fight.mp3 score/boss.mp3 score/give.mp3 score/keep.mp3; do cp "$sky/$f" "$1/$f"; done
cp "$here"/*.{js,jpg,png,webp,html,woff2,txt,glb} "$1/"
sed -i "s/of Object.keys(LEN)) fetch/of ['calm', 'fight', 'boss', 'give', 'keep']) fetch/; s/return { note, start,/return { wire: () => [ac, sfx, noise], note, start,/" "$1/sound.js"   # the only music it plays, and a way in for the crowd
