#!/bin/bash
# The painting is Vesper with a few files changed. This lays them over a copy of the rest: bash build.sh OUT_FOLDER, then serve OUT_FOLDER
set -e; here="$(cd "$(dirname "$0")" && pwd)"; sky="$here/../skyline"; mkdir -p "$1/vendor" "$1/score"
for f in hero.js hero-lite.js face.webp sharp.js warn.js street.js people.js places.js sound.js display.woff2 fonts-LICENSE.txt vendor/three.module.min.js vendor/three.core.min.js vendor/GLTFLoader.js vendor/BufferGeometryUtils.js vendor/three-LICENSE.txt vendor/credits.txt score/calm.mp3 score/fight.mp3 score/boss.mp3 score/give.mp3 score/keep.mp3; do cp "$sky/$f" "$1/$f"; done
cp "$here/../library/parts/sharp.js" "$1/"   # one copy for every game, kept in the library
cp "$here/cape.mp3" "$1/score/"
cp "$here"/*.{js,jpg,png,webp,html,woff2,txt,glb} "$1/"
sed -i "s/of Object.keys(LEN)) fetch/of ['calm', 'fight', 'boss', 'give', 'keep', 'cape']) fetch/; s/keep: 15.48 }/keep: 15.48, cape: 30 }/; s/keep: 2.1 }/keep: 2.1, cape: .85 }/; s/\['boss', 'ship', 'give', 'keep'\]) if/['boss', 'ship', 'give', 'keep', 'cape']) if/; s/s.start(at, .25)/s.start(at, .25 + (n === 'cape' ? skip : 0))/; s/let t0 = 0, scoreOut/let skip = 0, t0 = 0, turn, scoreOut/; s/scoreOut.connect(master)/turn = ac.createGain(); scoreOut.connect(turn); turn.connect(master)/; s/mood: v => { mood = v;/mood: (v, from = 0) => { skip = from; if (v \&\& v === playing) playing = ''; mood = v;/; s/return { note, start,/return { wire: () => [ac, sfx, noise, scoreOut, turn, master], note, start,/" "$1/sound.js"   # the only music it plays, and a way in for the crowd
