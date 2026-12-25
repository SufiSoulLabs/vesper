#!/bin/bash
# This piece is Vesper with twelve files changed. This lays them over a copy of the rest: bash build.sh OUT_FOLDER, then serve OUT_FOLDER
set -e; here="$(cd "$(dirname "$0")" && pwd)"; sky="$here/../../skyline"; mkdir -p "$1/vendor" "$1/score"
for f in hero.js hero-lite.js face.webp thief.webp cape.js bolt.js chase.js finale.js flight.js people.js rival.js sharp.js sound.js star.js street.js umbra.js walkers.js warn.js display.woff2 text.woff2 fonts-LICENSE.txt; do cp "$sky/$f" "$1/$f"; done
cp "$sky"/vendor/* "$1/vendor/"; cp "$sky"/score/*.mp3 "$1/score/"; cp "$here"/*.js "$here/index.html" "$1/"
