# The shelf

What is ready, by subject. **First** is what to take; **Example** shows it working. Paths start at the top of this repository; `scripts/` alone means `.claude/skills/game-floor/scripts/`. How far each thing is proven: `library/README.md`. Anything missing: name the gap, look in [toolbox.md](toolbox.md), and only then search, for that one thing.

## To begin

| You need | First | Example |
|---|---|---|
| Blender, picture tools and the mesh packer on a wiped machine | `bash library/setup.sh WORK`, once | |
| Controls, camera, main loop, sharpness, sound, danger out of sight, saving, a test player | `library/parts/`, one line for each in its README | `by-heart/game.js` and `build.sh`: take the wiring, not the look |
| A 3D game's structure, shaders, worlds | `library/threejs-ops/SKILL.md` | `painting/game.js` |
| A 2D game | the `pixijs` skill, `input.js`, `sound.js`, `keep.js` | `earlier/city/` |
| Design, genre rules, pacing | `library/game-designer/` | |
| Starting numbers | [craft.md](craft.md), `library/gamedev-craft/` | `S` in `painting/shades.js` |
| The highest standard, and judging without fooling yourself | `library/highest-bar/` | |
| Phones, effects in layers, a test player with human mistakes | `library/code-only-games/` | |

## The look

| You need | First | Example |
|---|---|---|
| What a view is about, before building it | `library/aesthetic/` | |
| What looks machine-made, once it is built | `library/anti-slop/` | |
| A world that looks painted, in any colours, with still water, and a comic that spreads only where there is action | `library/parts/painted.js`, a sky from `library/painted/sky.py`. Turn the dials until it looks like nothing we made before | `library/parts/check/painted.html`, `painting/look.js` |
| A printed comic look | *The printed look* in [craft.md](craft.md), `library/comic-cover/` | `skyline/look.js` |
| Judging one picture, dressing an empty place | `library/picture-polish/SKILL.md`, part 10, then part 3 | |
| A still picture whose lights change live | One render for each lamp, added together on the page | `art/one-window/` |
| Water that shows the place as it used to be | `uMem` in `painting/look.js` | `art/what-the-water-kept/`, `painting/deep.js` |
| Wall paintings that look sprayed | `painting/making/graffiti.py` | `painting/murals.webp` |
| Wind that moves everything loose | `sway` in `library/parts/painted.js` | `AIR` in `skyline/look.js` |
| A world made by rules, the same place at the same address | `skyline/places.js` | |

## Bodies

| You need | First | Example |
|---|---|---|
| Anything about a body, a pose or a blow | [bodies-and-fights.md](bodies-and-fights.md) | |
| A hero: body, face, clothes | `hero/README.md`. Other clothes: `hero/evening.py`, then `painting/making/pack-hero.sh` | `painting/hero.js` |
| Other people, ready | `library/people/`: seven of them. One more: `bash hero/person.sh WORK NAME` | `library/parts/check/people.html` |
| One of them alive in one call | `library/parts/person.js`. It brings weight, eyes, face, touch and blows that land | `by-heart/game.js` |
| Any recorded move | `python3 library/motion/clips.py` lists them; `library/motion/look.py` shows thousands more as stick figures, `recordings.py` cuts them | `library/motion/` |
| Setting off, stopping and turning with weight | `library/parts/footwork.js` | `library/parts/check/body.html` |
| Own poses that read as a hero | `painting/making/poses.py`, judged with `painting/check/pose-sheet.cjs` and `touch.py` | |
| A cape | `library/parts/cape.js` | `library/parts/check/cape.html` |
| A shawl, on anybody | `b.shawl` in `hero/folk.py` | `noor` in the same file |
| Long hair that swings | `library/parts/braid.js` | `by-heart/game.js`, `library/parts/check/braid.mjs` |
| Who he is when nobody watches | `painting/alone.js` | |
| Muscles that work; the night sky inside a body; a villain made from the hero | `flesh`, `SPACE` and `DARK` in `painting/look.js`, `painting/making/umbra_face.py` | |
| A body that grows with the story, clothes and all; one part that never changes colour | `GROWN` and the last lines of `heroMaterial` in `painting/look.js`, `bulk` in `painting/game.js`. `SIZE=1.21` before `touch.py` tests the largest body | `painting/check/grow.cjs` |
| Many people without models | `painting/making/shadows.py`: outlines behind lit glass. `lamplit` in `painting/look.js` keeps twins apart | |
| A creature, a flock | | `painting/beasts.js`, `painting/swallows.js` |

## Movement and fights

| You need | First | Example |
|---|---|---|
| A main act that is not fighting, and grows | `library/parts/deed.js`. Take how it is built, not its four stages | `library/parts/check/deed.html` |
| Somebody who shows the way, without an arrow | `library/parts/guide.js` | `library/parts/check/guide.mjs` |
| Shoes that stand on hills and stairs, and how fast a recorded walk really goes | `ground` and `pace` in `library/parts/person.js` | `library/parts/check/slope.html` |
| One finger as the whole control | `point` in `library/parts/input.js` | `library/parts/check/deed.html` |
| Two or more things in one picture, on any screen | `fit` in `library/parts/camera.js` | `library/parts/check/deed.html` |
| Somebody who holds on with one hand and flies round it: a post, a rope, a partner | `library/parts/swing.js`, over `pole` and `poleR` in `library/motion/parkour.json` | `painting/game.js` (`seize`, `round`, `hang`), `library/parts/check/swing.cjs` |
| Is anything asked of the player? Does a finger reach the picture? Is the view calm? | `library/parts/trial.cjs`, for any game, from the first week | `library/parts/check/trial-deed.cjs` |
| Is it ready to show? | `.claude/skills/game-floor/scripts/ready.py` | |
| A face in plain light, before it goes in | `library/parts/check/face.cjs` | |
| The whole game as one file to send | `library/parts/onefile.py` | |
| Enemies who take turns, and a boss in rounds | `library/parts/foes.js` | `by-heart/game.js`, `painting/shades.js` |
| Blows that arrive, a view that loses nobody | `library/parts/meet.js`, `library/parts/fight.js` | `library/parts/check/fight.html` |
| A throw, or two who hold each other | `hold` in `library/parts/person.js` | `swing` in `painting/game.js` |
| Somebody kicked into a wall | *The place fights too* in `lessons/fights.md` | `wallBy` in `painting/game.js` |
| Freezes, shakes, impact | the `game-feel` skill | |
| Vaults, flips, a dash with copies, falling through water | | `TRICKS`, `dash` in `painting/game.js`, `painting/deep.js` |
| A power that fights its owner, powers that come one at a time | *The best idea must be in the hands* in `lessons/idea.md` | `painting/will.js`, `S.has` in `painting/shades.js` |
| Traffic, crowds, a rival, a chase, an opening he steers but cannot fail | | `street.js`, `walkers.js`, `rival.js`, `chase.js`, `flight.js` in `skyline/` |

## Story and sound

| You need | First | Example |
|---|---|---|
| A film inside the game | `library/parts/film.js`: one table of times | `painting/cape-scene.js`, `painting/why.js` |
| Story pages | `library/storyboarding/` | `skyline/comic.js` |
| A great moment | *A second of power* in `lessons/bodies.md` | `painting/surge.js` |
| The way shown without arrows, progress without a counter | *Let the city guide the player* and *Progress belongs in the world* in `lessons/` | `painting/calls.js`, `painting/hours.js` |
| After the ending: the page remembers, something new each day | `library/parts/keep.js`, *After the end* in `lessons/idea.md` | `painting/home.js` |
| Music | `library/parts/song.mjs`; for a whole score `library/cozy-tracker/` | `by-heart/score.mjs`, `painting/making/cape-music.mjs` (cut to a film) |
| Judging sound without hearing it | `library/game-audio/SKILL.md` | |
| Neighbours, small jobs, a crowd that cheers | | `skyline/life.js`, `skyline/talk.js`, `painting/crowd.js` |

## Testing and showing

| You need | First | Example |
|---|---|---|
| Pictures of any page, on one sheet, in grey | `scripts/look.cjs`, `scripts/sheet.py`, `scripts/value.py` | |
| A player with real keys and touches | `library/parts/play.cjs` | `painting/check/play.cjs`, which knows the story |
| A whole game played in a minute | `loop.turn` in `library/parts/loop.js` | `by-heart/check/whole.cjs` |
| Is the view calm, does anybody jump | copy `by-heart/check/steady.cjs` and change the names | |
| Why it lags or stutters | `scripts/cost.cjs`, then `lessons/speed.md` | `even.cjs`, `smooth.cjs`, `waste.cjs` in `painting/check/` |
| A real person playing | `library/playtesting/` | `skyline/PLAYTEST.md` |
| A game on the website | *Putting it on the owner's website* in [from-zero.md](from-zero.md) | `.github/workflows/play.yml` |
| A website or an app screen | `library/aesthetic/` before, `library/anti-slop/` after. Nothing of this kind has been built here yet | |
