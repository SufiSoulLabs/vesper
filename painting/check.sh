#!/bin/bash
# Everything to run before a change goes out, in about three minutes: bash check.sh OUT_FOLDER. Builds the game there, plays it with three browsers at a time, and says OK or NOT OK.
# It finds errors, enemies that hang, a cape on the wrong side, words that do not fit, a yes that costs too much or nothing, uneven pictures and fights nobody can win. It cannot see whether the picture is beautiful: look at OUT_FOLDER/check*.png yourself.
[ -n "$1" ] || { echo 'bash check.sh OUT_FOLDER'; exit 2; }; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; out="$(cd "$1" && pwd)"; bash "$here/build.sh" "$out/game" || exit 1
export NODE_PATH="${NODE_PATH:-$(npm root -g)}"; port=${PORT:-8171}; if curl -s -o /dev/null "http://127.0.0.1:$port/"; then echo "Port $port is taken: PORT=8172 bash check.sh $1"; exit 2; fi
python3 -m http.server "$port" -d "$out/game" >/dev/null 2>&1 & server=$!; trap 'kill $server' EXIT; sleep 1; cd "$here/check"; bad=0
run() { local name=$1; shift; timeout 150 "$@" > "$out/$name.txt" 2>&1; echo $? > "$out/$name.code"; }
(run shadows node shades-check.cjs "$port" 3,7,10 20; run sharpness node sharp-check.mjs; run words node words.cjs "$port"; run second node second.cjs "$port" "$out/check-second"; run calls node calls.cjs "$port") & a=$!
(run duel node duel.cjs "$port" .26 .5; run leaving node smooth.cjs "$port" 60; run contact node contact.cjs "$port" ground 11; run feet node slide.cjs "$port"; run will node will-check.cjs "$port"; run nine node calls.cjs "$port" 24 9; run tower node tower.cjs "$port") & b=$!
(run phone node phone.cjs "$port" "$out/check"; run cape node cape-check.cjs "$port"; run capeair node cape-air.cjs "$port" 30; run cleanse node cleanse.cjs "$port" "$out/check-cleanse"; run hurt node hurt.cjs "$port" 7 6; run home node home.cjs "$port" "$out/check-home") & c=$!
wait $a $b $c; run rhythm node even.cjs "$port"; [ "$(cat "$out/rhythm.code")" = 0 ] || run rhythm node even.cjs "$port"   # alone, because it measures time; a second chance, because this machine is uneven itself
for n in shadows sharpness words duel contact hurt feet leaving will cape capeair cleanse phone home second calls nine tower rhythm; do ok=OK; { [ "$(cat "$out/$n.code")" != 0 ] || grep -qE '^ERR|errors [1-9]' "$out/$n.txt"; } && { ok='NOT OK'; bad=1; }; echo "$ok  $n: $(grep . "$out/$n.txt" | tail -1 | cut -c1-200)"; done; exit $bad
