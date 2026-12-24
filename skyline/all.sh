#!/bin/bash
# bash all.sh OUT_FOLDER : every scene, four at a time, about nine minutes without a graphics card. Needs the server on 8124. Says which scenes failed, and which missed a step
cd "$(dirname "$0")"; o=${1:?where should the pictures go?}; mkdir -p "$o"
run(){ for s in "$@"; do timeout 110 node playtest.js "$s" "$o" > "$o/$s.log" 2>&1; e=$?; if [ $e = 0 ] && grep -q "errors 0" "$o/$s.log"; then echo "ok $s$(grep -c NEVER "$o/$s.log" | sed 's/^0$//;s/^[1-9].*/ (missed a step)/')"; else echo "FAILED $s"; fi; done; }
run phonelast flight climb drain wall rail roll along smash give keep talk talkagain &
run lastboss lastcage story shutter moth burn folk phonejob ship shipdown slips garden &
run stacks soar lastrival talkdark phonetalk blackout edge neighbours helpcat helplend helpparcel hurt &
run truck truckgone phonetruck umbra umbrawins phoneumbra reach phonesoar glide dash phone phoneside behind phonebehind paint phonepaint wind skim learns owe oweend &
wait
