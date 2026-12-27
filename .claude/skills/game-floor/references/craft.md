# Craft, with numbers

These are examples from one game in two versions. Most of the page is the first, a fast superhero game in a comic style; *The numbers of the painting* is the second and better one. Use the reasons everywhere and the numbers only where the new game is similar.

The numbers are where Vesper ended up, tuned by tests and reading, not yet by many players. Treat them as starting points. Live values: `T` in `skyline/game.js`, `F` in `skyline/job.js`. When tuning, double or halve a value first; ten per cent teaches nothing.

## Look

Write the rules down and let them decide arguments. Vesper's:

1. Tones meet in printed dots or pen hatching. They never blend.
2. Far things misprint (their colours slip apart). They never blur.
3. Speed leaves crisp coloured copies, never motion blur.
4. Poses may be held at 14 drawings a second only on somebody who stands still. On anybody who moves, the feet slide and he seems to hang: we took it back, first for enemies and then for the hero.
5. Sounds are lettered into the city.

- **Few colours, with jobs.** Violet night, coral and gold sun, cyan for things you can use, hot pink for danger and for the hero's edge.
- **Separate the hero.** A rim colour found nowhere else, and a value contrast with the background. Colour alone is not enough: Vesper had both rules and still vanished in grey. What worked was taking the detail out of the city right behind him (full within 1.2 metres of him, gone by 3.3), and nowhere else.
- **Words live in the corners.** Captions bottom left, or top left on a phone held sideways, where thumbs are not. The middle belongs to the hero.
- **Big shapes before detail.** Stepped towers first, then fire escapes, then lit rooms behind the windows.
- **Glow is a signal.** Only things that matter shine. In Vesper the output's alpha channel holds the glow.
- **Avoid the generated look.** No tagline, no centred landing page, no lines of facts split by dots. An ending can be an object from the world, such as the evening paper.

## Hero

- Start from real anatomy (MakeHuman, CC0). Balls and tubes always look like balls and tubes.
- Brows, eyes and mouth decide who someone is. Mismatched eyes, low brows and a smirk made Vesper a villain; matching amber eyes, level brows and a real smile fixed it.
- One asymmetric thing people remember: one arm of light, one gold streak.
- Blink, strain, smile and awe as shape keys, driven by what is happening.
- Recorded human motion (Quaternius, CC0) beats hand-made poses for walking, running and fighting. The big held moments (landing, leap, flight, giving) were better made by us: recordings are natural, and a hero moment is a drawing.
- A hero pose: one long line from foot to hand, no two limbs doing the same, chest open, a camera low and in front. If it does not read as a small black shape, change it.
- Something must drag behind: cloth, hair or a tail. A cape is ready: `library/parts/cape.js`.
- Use a light copy of the model for outlines, trails and phones. Vesper's went from 101,000 to 28,000 triangles.

## Movement

- Fast to start, quick to stop, heavy to fall. Run 16 m/s, jump 17.5, gravity 44, dive 78.
- Forgive the player: a jump counts 0.12 s after leaving an edge, and a press is remembered for 0.3 s.
- Never lose speed at a wall. Turn it into a climb or a wall run.
- Turn falling into speed: opening the glide after a dive converts the drop.
- Chain moves: gold sparks refill the dash, and a roll on landing springs the next jump.
- Dash 52 m/s for 0.2 s. Freeze a hit very briefly. Shake the camera from one "trauma" value that fades, and switch it off for people who prefer less motion.

## Fights

- Each enemy asks one question. Lantern: can you aim? Shutter: can you get behind it? Moth: can you keep moving?
- At most 2 attackers at once, a visible warning of about 0.9 s, the aim locked for the last 0.28 s, and never a shot from outside the picture.
- Enemies lead their aim, so standing still or running straight is punished, and turning is rewarded.
- Attacking is movement: dashing *through* a drone is both the strike and the escape.
- The boss changes after every hit, using questions already taught.

## The numbers of the painting

From `S` in `painting/shades.js`, where every one is live. Pretend players finish with these; no stranger has tried yet.

- **The climb:** nine fights and a boss. 2 bats, 3 bats, a man with 2 bats; 2 hounds, 3 hounds, a man with 2 hounds; then 3, 4 and 4 men. New kinds, not more of the same. One strikes at a time until the eighth fight, then two, 0.55 s apart.
- **Warning before a blow:** about 1.05 s at first, 0.8 s at the end, the aim locked for the last 0.28 s. Rest between attacks: 2.5 s down to 1.3 s.
- **Mercy:** 1.4 s of safety after being hit. A hit costs a little of the gold, never the game.
- **Powers, one at a time:** dash after the first building, walls after the first fight, a second dash after two, glide after three, through the water after five, a landing that hits after seven. He begins at half his strength.
- **What he carries:** black climbs fast (a quarter after one building, all of him after eight), gold slowly (under half before the boss).
- **A blow of his:** contact 0.125 s after it starts, time stands still for 0.05 to 0.11 s, longer for heavier blows. Chains of two or three, built new each time from over thirty blows on the ground. 55 blows in five fights, none twice in one fight.
- **The boss:** nine blows. Starts sooner, hits 1.6 times further, up from the ground in 0.8 s, others 1.1. New powers after three and after six blows.
- **The film of the cape:** 96 beats a minute, so a bar is 2.5 s and every cut can fall on one.

## Temptation and choice

For a game that is about choosing, as `skyline/` is. `painting/` is not: there the power fights him for control, and nobody is tested. Decide which of the two the new game is before writing a line (*The struggle is not a test of character*, `lessons/idea.md`).

- Put the cost inside the verb. Vesper's power is light from people's homes.
- Offer an easy way that spends the thing you are protecting. BURN breaks every drone in 44 m and costs a light for good.
- Reward both endings: gratitude on one side, a third dash on the other.
- Let people watch. Sixteen neighbours made the last choice matter more than any text.
- Remember numbers and say them back in the world's voice, with no zeros and no table.

## Pacing

Vesper's curve: a hook, a leap, a small fight, travel, a bigger fight, a quiet climb, the boss, a slow walk home, the choice, the ending. Write the beats as a list with an intensity from 1 to 10 and look for three faults: no hook in the first tenth, a long stretch with nothing new, a peak with no rest after it. `ai-game-designer` has a script that does this. It scored Vesper 69 out of 100 before the blackout opening was added, and the scores for each beat were our own guesses.

## Story

- Panels are live shots of the real game, 12 drawings a second, frozen when the next one opens.
- Two to four panels a page: one wide for place, one close for feeling. Under ten words each. Any key skips.
- Place the camera by trying many spots and scoring them for a clear view. Fixed offsets end up inside walls.
- The words do one job and the picture does another. "Mrs. Okafor from 4B says he is too thin" beats "The people were grateful".

## Sound

- One short theme used everywhere: it climbs in the city, sours for the boss, resolves in major for giving and slips a half step for keeping.
- Write calm and fight as layers over the same bars. Change on the next bar; use two thresholds (on above 0.62, off below 0.34) and a 4 s rest so it never flutters.
- Drop the music for a moment under big hits.
- Render to MP3 with a little lead-in and loop past it, because MP3 adds silence at the start.
- Keep a simple code-made tune as a fallback while files load.

## Size and speed

- The Vesper page is about 6 MB in all, of which the hero is 2.8 and the music 2.0.
- Merge static things, share materials, draw crowds and drones as instances, lower the resolution when frames run late.
- Phones get a pixel ratio of at most 1.5, smaller shadows and the light hero.

## The printed look

Only if the new game wants one. General techniques: never use another studio's characters, names or art.

| Where 3D would normally have | Use instead | In Vesper |
|---|---|---|
| A smooth gradient | Two or three flat tones, meeting in dots or hatching. Skin too | `look.js` |
| Blur in the distance | The colour plates slip apart, more with distance | `look.js`, the final pass |
| Motion blur | Two or three crisp copies, plus straight speed lines | dash copies in `game.js` |
| Soft shadows | Hard shapes filled with dots or hatching | `look.js` |
| A soft glow | A flat bright disc whose dots shrink outward | sun, lamp |
| A fading rim light | A hard band in one hot colour | Vesper's pink edge |
| Smooth motion | Poses held for two frames, camera left smooth. Only for the hero while he runs: enemies done this way looked as if they hang (`lessons/fights.md`) | `T.twos` |
| Straight, aligned edges | Lines that overshoot, tilt and miss the fill a little | ink pass |
| Realistic sparks | Jagged shapes, redrawn, with a dark edge and a pale core | `bolt.js` |

**Colour.** Each scene gets one ruling hue, near-black, and one light. Give places and feelings their own colour and keep to it. Shadows change hue as well as getting darker. The hero is the most saturated thing in the picture, or the clearest jump from light to dark.

**Shape.** Choose each character's simple shape first: a wedge, a block, a reed. Put opposites side by side. Remove detail until something is lost, then put one thing back.

**Camera.** Go very low or very high, and tilt for danger. Leave big empty areas. Use dark foreground shapes as frames.

**Lettering.** Sounds sit in the world, tilted, with a dark outline and an offset second colour. Captions are flat boxes, a few words, at the edge.

**Check before showing anyone:** Any smooth gradient left? Any blur left? Does the hero stand out when the picture is thumbnail size? Are the darks clean shapes, not murk? Does something line up too perfectly? Would you know it was a comic with the captions removed?
