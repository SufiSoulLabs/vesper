# Parts

The pieces nearly every 3D browser game needs, taken out of Vesper and cleaned of him. No look, no story, no hero. They need only Three.js (a copy is in `skyline/vendor/`). Copy the ones you want into the new game's folder. How to use each is written at the top of its file.

| Part | What it saves you |
|---|---|
| `input.js` | Keys, mouse, and a phone's stick and buttons with both thumbs at once. Early presses count, and nothing sticks when the window loses focus |
| `camera.js` | Follows from behind, never looks through a wall, shakes when told to, respects people who turn movement off |
| `loop.js` | Equal steps for the rules, smooth pictures on any screen, freezing and slow motion |
| `sharp.js` | Keeps pictures coming evenly: a little softer when one in eight is late two seconds running, in steps too small to see, never under 1.2 on a phone that can hold 60, and a steady 30 before it goes softer than that. `loop.js` uses it. Ask `due(now)` before each picture. `painting/` uses this very file: `build.sh` copies it. Tried on seven pretend phones by `painting/sharp-check.mjs` |
| `sound.js` | Effects made by code, and music in layers that change on the bar. Works with no sound files |
| `painting/taint.js` (not here, copy it from there) | Bends any music live from fine to wrong with one number, 0 to 1. Needs the sound context, the music's own volume, one gain after it, and the way out |
| `warn.js` | Points at danger the player cannot see, and says when to move. The same file as `skyline/warn.js` |
| `keep.js` | Closing the page and coming back. Old or broken records are left alone |
| `play.cjs` | Plays the game with real keys and touches, on a computer screen and a phone, takes pictures, fails on any error |

`input.js` and `sound.js` also suit a 2D game. The numbers in `camera.js` suit a runner on foot: change them.

`check/` is a bare yard with a ball. It proves the parts work together. It is not a starting point for a game: that is the new idea's job. After changing a part, from the top of the repository:

```bash
python3 -m http.server 8125 &       # stop it when finished
node library/parts/play.cjs library/parts/check/plan.cjs OUT
```

Tested in Chromium without a graphics card, on 25 December 2026. Not yet on a real phone. Vesper still uses his own older versions of these, apart from `warn.js`, and `sharp.js` in the painting, which are these files.
