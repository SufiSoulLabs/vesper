# Vesper, the 3D test

Meridian Power took the light out of Ninth Street. Run, climb, glide and ride cables, break nine lantern drones, beat the Collector, bring down the airship that eats the lights, then choose: give the light back or keep it. Then walk off the edge of the map: the city goes on without end, and it remembers what you did.

- `game.js` movement, camera, input and effects. Every number that decides the feel is in `T`, at the top.
- Skimming, also in `game.js`: glide within about three metres of a street or a roof and the air carries him, faster and faster, up to `T.skim`. Tap jump to spring away. To see it: `playtest.js` scene `skim`.
- `job.js` the mission: three drones (Lantern shoots, Shutter is armoured in front, Moth dives), the Collector, being hit, the choice and both endings. Every number that decides whether a fight is fair is in `F`, at the top.
- `places.js` the endless city: five kinds of district, each made from its address, plus names, arrival lines, the map and what is remembered (in the player's own browser). `ship.js` the airship: numbers in `S`, at the top.
- `flight.js` the first ten seconds: he flies at full power, the player steers, then Ninth Street goes dark and he falls. The path is `LINE`, the feel is `G`. Escape skips it.
- `comic.js` the story pages: opening, the Collector, both endings. Each panel is a live shot of the game, and its shots and words are in `pages`.
- `bolt.js` Vesper's lightning, redrawn fourteen times a second. `people.js` the neighbours on the lamp roof.
- `hands.js` every light draws: each home's light draws the street around it in the hand of whoever lives there (comic, engraving, crayon, print, plan, stitch, brush), and where there is no light nothing has been drawn yet. It is one layer over the finished picture, so no model or wall had to change
- `debt.js` the rule in the middle of the game: a home he drinks stays dark, by candlelight, tonight and after, until he brings it one of the lights he carries. Hold E on it to pay. Giving throws him as high as taking
- `life.js` life on the other roofs: homes, neighbours, pigeons, and three small troubles in every district (a kite, a cat, a parcel, moths, a dark house, a race). Nobody has to help. Whoever does gets a lantern line to ride, and it is still there next time. Numbers in `L`, words in `SAY`.
- `AIR` in `look.js`: one wind for washing, plants, parasols and trees, stronger in the Slips and nearly still in the blackout. What Vesper flies past whips after him. A thing joins by giving its shape `loosen(shape, how far each point may move)`. To see it: `node playtest.js wind OUT`.
- `paint.js` roofs he can paint: up to five in every district, his own first. He runs to paint, jumps for the next colour, and every stroke is repeated round the middle, so any run becomes a pattern. It is still there next time. Nothing is counted or paid. Numbers in `A`, colours in `SETS`. To see it: `playtest.js` scenes `paint` and `phonepaint`.
- `score/` the music: `score.mjs` holds every note, the MP3 files are what the game plays. Rebuild with `node score.mjs ../../library/cozy-tracker OUT_FOLDER`, then copy the MP3 files here. The loop lengths it prints go in `LEN` in `sound.js`.
- `hero-lite.js` a lighter index list for Vesper's outline, dash copies and phones, made by `lite.mjs`.
- `world.js` the city and the sparks. `look.js` the light, shadows, rooms behind windows and under skylights, painted roofs and the printed-comic finish. `cape.js` the cloth. `sound.js` plays the score in layers and makes every other sound as it happens.
- `hero.js` Vesper as a skinned 3D model with eighteen moves, from `../hero/export3d.py`. Rebuild with `pack.sh`. The person is built in `../hero`: `human.py` shapes the body, `vesper3.py` cuts the costume, hair and eyes, `face3.py` draws the face. `studio.html` shows Vesper on a turntable, up close (`#close`), in four moods (`#moods`), or any moves as a strip (`#moves=sprint,roll`).
- `street.js` everything in the street, drawn in code: taxis, cars, vans, lit buses, lamps, traffic lights, trees and water towers, the light they lay on the road, and traffic that stops at red. `face.webp` is the face, `thief.webp` the wanted poster.
- `walkers.js` the people on the pavements: routes, queues at the kerb, traffic lights, and what they do when he lands. `crowd.mjs` runs five minutes of them without a picture.
- `umbra.js` what the rival looks like, and `rival.js` what he does. Hit him twice with a dash (three times until he has been beaten once) and he learns it: he slips the next one and lands off balance, which is the moment to strike. A dive, a launch or a burned light makes him forget. To see it: `playtest.js` scene `learns`. `duel.mjs` runs him in several districts without a picture.
- `chase.js` the Meridian truck: where it drives, how it is stopped, and what happens if it is not. `chase.mjs` runs five minutes of it without a picture.
- `tour.js` takes the same photographs of every kind of district: `node tour.js FOLDER`. They are judged with the game floor's `critic.md`.
- `playtest.js` plays it with real keys and touches: `node playtest.js SCENE FOLDER`, with the folder served on port 8124. Scenes: flight, glide, climb, drain, wall, rail, dash, roll, along, smash, hurt, give, keep, story, shutter, moth, burn, folk, phone, phoneside, phonejob, ship, shipdown, slips, garden, stacks, blackout, edge, neighbours, helpcat, helplend, helpparcel.
- `PLAYTEST.md` is the sheet for watching a real person play.
- `talk.js` what neighbours say. Every line names the facts it needs and is said once. To add a line, add a row.
- `warn.js` the pink spike that points at danger you cannot see, and turns white when it is time to move.
- `late.mjs` counts what the graphics chip has to prepare in the middle of play. Each one can be a freeze. After loading it should stay near none.
- `sharp.js` how sharp the picture is, and when to change it. `node sharp.mjs` tries it on ten pretend phones.
- `finale.js` the last blow on a cage, the Collector, Umbra or the ship: a frame in ink, a comic panel, then the burst. Times in `T`, at the top.
- `star.js` the caged star over every district, the stars he freed in the sky, and why flight matters. How much a relit street lends is `flight`, `reach` and `thirst` in `places.js`.
- `reach.mjs` checks the growth: who can reach the star, and from where. Run it after any change to flight, launch or the star.
- `courier.mjs` sends 120 couriers across the city and counts snags, roofs flown past and landings. Run it after any change to movement.
- `bot.js` finishes the whole mission by itself: `node bot.js [SECONDS_BETWEEN_DASHES] [give|keep] [burn] [at=X,Z]`, where `at` is a district. `soundcheck.js` measures the music in every state, `soundlevels.mjs` every effect. `fair.mjs` plays many missions with human reactions and mistakes to see how hard the game is.

The look has rules: tones meet in printed dots and never blend, far things misprint and never blur, speed leaves crisp copies, poses are held between drawings (`T.twos`), and sounds are lettered into the city.

Made with [three.js](https://threejs.org) (MIT) and recorded moves from the [Universal Animation Library 1 and 2](https://quaternius.com) by Quaternius (CC0). Vesper's anatomy starts from [MakeHuman](https://www.makehumancommunity.org) data (CC0). The comic rules were learned from [creative-skills](https://github.com/IshaanKalra2103/creative-skills) and [spiderverse-3d](https://github.com/ishuagrawal/spiderverse-3d) (both MIT). The cape follows the cloth method written up in [claude-mods](https://github.com/0xDarkMatter/claude-mods) `threejs-ops` (MIT). Licences are in `vendor/` and `fonts-LICENSE.txt`.
