# By Heart

A small game of about five minutes. A grandmother sewed a whole valley, and every stitch is somebody she loves. Moths eat what nobody holds, and she forgets. Her granddaughter Noor takes the end of the thread and brings them back, one by one. What it is about: **somebody who forgets your name can still know your hand.**

Hold space to sink into the cloth and gather speed, let go to fly. J or click strikes. E gives the thread. It works with keys and with thumbs.

It was made on 27 December 2026 to find out **what the handbook lacks**: only from this repository, with nothing searched for, doing once everything Vesper does (a way of moving, fights, powers one at a time, people, a price, a takeover and a rescue, a boss, films, music in layers, a sky that changes, an ending, a page that remembers). What was missing is in [from-zero.md, part 3](../.claude/skills/game-floor/references/from-zero.md).

```bash
bash by-heart/build.sh OUT && (cd OUT && python3 -m http.server 8511)
node by-heart/check/whole.cjs 8511 OUT/pic 0 1        # places 0 to 1. Also 1 3 and 3 4, side by side, about a minute. Add: 390x844 poor
node by-heart/check/steady.cjs 8511 3                  # is the last fight calm? No jerk of the view, nobody jumps. Also 1 and 2, and 390x844
node by-heart/score.mjs MUSIC_FOLDER                   # writes the music again
```

| File | What is in it |
|---|---|
| `story.js` | Every line |
| `cloth.js` | The look: the ground and its embroidery, the hours, the wings, the shawl |
| `game.js` | Everything that happens. `pack` is the enemies and the Moth, on the rules of `library/parts/foes.js` |
| `score.mjs` | The music as notes |

**Not known:** whether it is fun, and how it runs on a real phone. Pretend players needed 3 minutes (never at a loss) to 4 (slow and clumsy), so about 5 for a person is a guess.

The people are `noor`, `moth`, `grandmother`, `child`, `heavy` and `elder` from `library/people/`, with their licences in `library/README.md` and `library/motion/LICENSE.txt`.
