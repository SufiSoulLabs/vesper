# Parts

The pieces nearly every 3D browser game needs, taken out of Vesper and cleaned of him. No story, no hero, and a look only in `painted.js`, with dials so that no two games share it. They need only Three.js (a copy is in `skyline/vendor/`). Copy the ones you want into the new game's folder. How to use each is written at the top of its file.

| Part | What it saves you |
|---|---|
| `deed.js` | An act that is not fighting and grows: four stages, each asks something else of the hand. Only the rules. Example: `check/deed.html`, a frightened bird. Check, blind hands against a person: `node library/parts/check/deed.mjs` |
| `guide.js` | Somebody who knows the way: goes ahead, waits, comes back. Any shape, no arrow. Check, three hundred strange places: `node library/parts/check/guide.mjs` |
| `trial.cjs` | Plays any new game with careful, human, careless and blind hands, on a computer and a phone both ways up. Finds: nothing asked of the player, a finger that reaches nothing, a view that jumps, a hero out of the picture, a second game that does not begin. Example: `check/trial-deed.cjs` |
| `onefile.py` | A finished game as one file that opens with a double click, offline. Check: `check/onefile.cjs` |
| `input.js` | Keys, mouse, and a phone's stick and buttons with both thumbs at once. Early presses count, and nothing sticks when the window loses focus. `point`: one finger anywhere is the whole control |
| `camera.js` | Follows from behind, never looks through a wall, shakes when told to, swings in behind somebody fast and looks over hills (`trail`), fits several things in one picture on any screen (`fit`), respects people who turn movement off |
| `loop.js` | Equal steps for the rules, smooth pictures on any screen, freezing and slow motion. `turn` moves it on by hand, so a test need not wait for the clock |
| `sharp.js` | Keeps pictures coming evenly: a little softer when one in eight is late two seconds running, in steps too small to see, never under 1.2 on a phone that can hold 60, and a steady 30 before it goes softer than that. `loop.js` uses it. Ask `due(now)` before each picture. `painting/` uses this very file: `build.sh` copies it. Tried on seven pretend phones by `painting/check/sharp-check.mjs` |
| `sound.js` | Effects made by code, and music in layers that change on the bar. Works with no sound files |
| `warn.js` | Points at danger the player cannot see, and says when to move. The same file as `skyline/warn.js` |
| `alive.js` | Weight: his chest carries on when he brakes, a hit body shudders, and he looks at whoever matters. Lies over any move |
| `eyes.js` | Eyes that jump and rest, look at a hand or a person, and wander a little when nothing calls. Needs a bone for each eye |
| `mood.js` | A face that feels: warm, sorrow, a crooked smile, effort, awe, and blinks by itself. For any mesh whose face shapes have those names |
| `blend.js` | From one move into the next, always the short way: no leg that crosses two metres in one picture. Checked by `painting/check/snap.cjs` |
| `meet.js` | Blows that arrive: arm or leg is bent (or knee or elbow brought) in the last twelfth of a second so it lands on the head, chest, belly or shin it was meant for. `Plant` holds the foot he runs on, and stands each shoe on its own piece of a slope or stair |
| `touch.js` | Two people touch, whatever their size: a hand arrives on a hand, an arm or a back, the palm turns to it and the fingers close. Nobody goes through anybody: they step apart, and free hands go round. For people made by `hero/folk.py` |
| `foes.js` | Enemies who come together and strike in turns, always announced, never from outside the picture, and a boss in rounds who cannot be held still by hammering. Only the rules, you draw them. Example: `by-heart/game.js` |
| `fight.js` | The view stands beside the two of them and loses neither, also on an upright phone. Bodies never inside each other, a blow taken on the feet, and a light wall behind dark figures |
| `footwork.js` | Setting off, skidding to a stop and turning round, and never running backwards |
| `swing.js` | Holds on with one hand and flies round a post, a rope or a partner: the body thrown outwards in one long line, the fist exactly on the spot. Needs a move with one arm up: `pole` from `library/motion/clips.py`. Check, on three people: `node library/parts/check/swing.cjs` |
| `cape.js` | A cape that hangs, blows and stays on his back whichever way up he is, on slow phones too. A plain red to begin with |
| `braid.js` | Long hair that swings with every turn, hangs down the back and never goes through it or stands up over the head. Example: `by-heart/game.js`. Check, on sixty strange bodies: `node library/parts/check/braid.mjs` |
| `painted.js` | A world that looks painted: sky, light, mist, drawn shadows, people, cape, still water, and the comic that runs out from a blow. All colours come from one painting of the sky (`library/painted/`). Dials: outline, softness, brush, mist, grain, colour |
| `person.js` | Anybody from `library/people/`, ready: moves that flow, weight, eyes, a face, blows that land, a foot that holds, also on hills (`ground`). `pace` says how fast a move really goes. `hold` joins two people recorded together, `seen` leaves out whoever is behind the camera or far away. It brings `blend`, `alive`, `eyes`, `mood`, `meet` and `touch` in the right order. Example: `by-heart/game.js` |
| `film.js` | A scene as one table of shots with lines, which can be skipped and ends inside play. `between` films two people who touch |
| `song.mjs` | Music written as notes, made into layers that loop, for `sound.js`. Run once, on the computer. Example: `by-heart/score.mjs` |
| `keep.js` | Closing the page and coming back, and one new thing each real day (`today`, `ofDay`). Old or broken records are left alone |
| `play.cjs` | Plays the game with real keys and touches, on a computer screen and a phone, takes pictures, fails on any error |

`input.js` and `sound.js` also suit a 2D game. The numbers in `camera.js` suit a runner on foot: change them.

`check/` is a bare yard with a ball. It proves the parts work together. It is not a starting point for a game: that is the new idea's job. After changing a part, from the top of the repository:

```bash
python3 -m http.server 8125 &       # stop it when finished
node library/parts/play.cjs library/parts/check/plan.cjs OUT
```

`alive.js`, `meet.js` and `footwork.js` have their own test, on the free dummy from `library/motion` whose bones have other names. `check/body.html` is also the example of how to put them on any body:

```bash
node library/parts/check/body.cjs 8125 picture.png
```

It should say: the foot slides 0 instead of 1.1 m/s, he never runs backwards, and six blows from six distances end within 6 cm.

`fight.js` has its own, a hundred fights thrown about at random on a computer screen and on an upright phone:

```bash
node library/parts/check/fight.cjs 8125 picture.png
```

It should say: nobody outside the picture, nobody inside anybody, the camera never behind a wall. The last two numbers are how far the wall stands out from the bodies in grey.

`foes.js` has its own, a thousand fights with other numbers each time, in a second and without a browser: `node library/parts/check/foes.mjs`. It should end with: ok.

`painted.js` has its own, under a minute: a village on a lake that is not Vesper's, under six skies. `node library/parts/check/painted.cjs 8125 picture`. It should end with: ok. Open `check/painted.html` in a browser to play with it: click for the comic, keys 1 and 2 for another sky.

The cape has its own, a minute of running, gliding and diving at three speeds of screen:

```bash
node library/parts/check/cape.cjs 8125 picture
```

It should say: in front in 0% of the pictures at 60, 30 and 15 a second.

Tested in Chromium without a graphics card, on 25 and 26 December 2026. Not yet on a real phone. Vesper has his own `fight.js` ideas inside `painting/game.js`, and still uses older versions of the rest, apart from `warn.js`, and in the painting `sharp.js`, `alive.js`, `meet.js`, `footwork.js` and `cape.js`, which are these files.

**Shoes on hills and stairs:** `node library/parts/check/slope.cjs picture.png`, three people, 25 walks. Ends with: ok. **Several things in one picture:** `node library/parts/check/fit.mjs`. **A face in plain light:** `node library/parts/check/face.cjs PERSON.glb picture.png`, a look and no verdict.

**Music that repeats without a stumble:** `python3 library/parts/check/loop.py SECS music/*.mp3`, with the `secs` you gave `sound.js`.

**People, faces and touches:** `check/people.html` is the short example: four people from `library/people` walk, wait, feel, look at each other and touch. `node library/parts/check/people.cjs OUT.png` runs all of it at 30 pictures a second and measures hands, arms, feet, eyes and faces.
