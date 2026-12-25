# Vesper: the rooftop level

One short level, about a minute for a script that knows the way. You drink the city's light and turn it into power. Somebody was using that light.

**Done means:** a stranger can start it, understand it, finish it and tell you what they chose, without help.

## Play

Serve this folder and open `index.html`. Arrows or WASD to run, Space to jump (hold to glide), J to blast, E to take light. On a phone, use the buttons on the screen.

## Files

- `game.js` rules, camera, Wardens, endings. `town.js` the level and the city art. `sound.js` music and sound, all generated. `moves.js` and the `.webp` files are Vesper, rendered by `../../hero/frames.py`.

## Checks

Each uses real key presses or touches, except `jumps.js`, which is arithmetic. `URL` is where the folder is served.

- `node jumps.js` every gap can be crossed.
- `node playtest.js URL OUT take|leave hospital|homes|keep [phone|side]` plays start to finish and takes screenshots.
- `node edges.js URL OUT` falling, running out of light, a phone held sideways.
- `node feel.js URL OUT` run speed, jump height and time to the top. Run it alone: a busy machine spoils the numbers.

They show that it works. They cannot show that it is fun: that takes a person.

## Credits

PixiJS (MIT). Fonts: see `fonts-LICENSE.txt`. The music follows advice from Bytecode Studio's `bytecode-soundtrack` (MIT). The warning lengths, aim lock, one-attacker rule and acceleration follow starting values in Nemanja Dragun's `gamedev-craft` (MIT). No code was copied from either.
