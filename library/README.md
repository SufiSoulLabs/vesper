# Library

The skills, tools and files that were worth keeping from the making of Vesper, stored here so nobody has to find them again. All free. Each folder keeps its own licence.

**How far to trust each one**, labelled 24 December 2026 from the game, its notes and its history:

- **Proven**: something in Vesper came from it, and we can name what.
- **Read**: judged good, but nothing in Vesper proves it. Try it on something small first.

What was barely used or proved nothing was taken out on 26 December 2026. How to fetch it back: *Searching* in `../.claude/skills/game-floor/references/toolbox.md`.

Proven means that it helped once, in this game. We never built the same thing with and without it to compare. When a new game uses one, update its label.

| Folder | Open it when you need | Start with | From | Licence | Trust |
|---|---|---|---|---|---|
| `parts` | **Every new 3D browser game starts here:** controls for keys and touch, camera, main loop, sharpness, sound, a warning for danger out of sight, a body with weight whose blows land and whose feet hold, and a player that tests it | `README.md` | Made here, out of Vesper | Ours | **Proven**: each part has a test; the warning, the sharpness and all three body parts run in Vesper |
| `threejs-ops` | Any 3D game: structure, movement, cloth, shaders, worlds, fair fights, testing | `SKILL.md` | 0xDarkMatter/claude-mods `d15079f` | MIT | **Proven**: the cape and the crowd came from it |
| `game-designer` | Design, pacing, balance, genre rules, art direction, a review of a finished game | `game-design/SKILL.md` | bunhine0452/ai-game-designer `44eeda0` | MIT | **Proven**: found the weak opening, led to the newspaper ending |
| `gamedev-craft` | Proven starting values: controls, movement, encounters, onboarding, feedback, readability | `gamedev-craft-director/SKILL.md` | ndragun92/gamedev-craft `f9ac20e` | MIT | **Proven**: length of warnings, one attacker at a time |
| `comic-cover` | A 3D model that looks printed: ink, dots, paper | `SKILL.md`, `engine/materials.js` | IshaanKalra2103/creative-skills `0ff5546` | MIT | **Proven**: the printed look: ink, dots, paper |
| `storyboarding` | Planning panels and shots | `SKILL.md` | the same | MIT | **Proven**: the story pages |
| `cozy-tracker` | Composing music as code and rendering it | `skills/cozy-tracker/SKILL.md`, then `skyline/score/score.mjs` as a worked example | gandtr/cozy-tracker `cae32fe` | MIT, with parts under their own licences: `THIRD-PARTY-NOTICES.md` | **Proven**: the whole score is made with it |
| `procwright` | Worlds made by rules: the same address gives the same place, and how to judge hundreds at once | `determinism.md`, then `evaluation.md` | m4bwav/procwright `861f309`, two guides of many | MIT | **Read**: `places.js` follows the same idea; we did not record which came first |
| `anti-slop` | Checking a finished screen for what looks machine-made. **The one anti-slop reference** | `README.md` | Nutlope/hallmark `04977e1`, six guides of many | MIT | **Proven**: screens judged with it by hand; its own checker never run |
| `aesthetic` | Deciding what a view is about and composing it. **The one aesthetic reference** | `README.md` | Leonxlnx/taste-skill `bada7b7`, seven guides of many | MIT | **Proven**: found the missing middle of the title view |
| `code-only-games` | Games drawn and heard entirely through code: feel, a test player with human mistakes, judging sound by measuring it, effects in layers, phones | `testing/bots.md`, `audio/measuring.md`, `effects/README.md`, `phones.md` | sanghuynhxuan/webgl-game-skills `e50a7e2`, five of its eight skills in part, no pictures or demos | MIT | **Proven**: the human-like test player and the measured sounds |
| `highest-bar` | What separates a good browser game from a great one: nineteen cheap tells, depth, bosses, feel, light, menus, phones. Each rule comes with what the owner of a real game complained about and the numbers that fixed it | `quality-bar/README.md`, `quality-bar/cheap-tells.md`, `depth/README.md` | opengamehq/all-in-one `1c2be04`, eight of its 45 skills, unchanged | Apache-2.0 | **Proven**: judged Vesper with it: hence the opening in mid-flight and a hero who grows |
| `playtesting` | Watching a real person play, and target numbers for "is it too hard?": how many runs, which kinds of player, how to read the result | `playtest-script.md`, `difficulty.md`, and `recording-review.md` for turning a talked-over recording into a list of fixes (jrejaud/claude-game-playtest-skills `90f6cfb`, MIT) | miksmirnoff/web-game-studio `b9569f3`, three files of a large kit | MIT | **Read**: for watching real people, and nobody has been watched yet |
| `picture-polish` | Judging a still picture with twelve scored lines, dressing a place in passes, staging a story scene. Its fixes are for Godot; the judging works anywhere | `SKILL.md` part 10, then part 3 | cjdum/claude-gamedev-skills `fcf1449`, three files of many | MIT | **Proven**: found that Vesper vanished without colour |
| `game-audio` | Making and judging sound without being able to hear it: which sounds matter, how loud beside each other, music that follows play | `SKILL.md`, `library/game-audio/references/05-judging-without-ears.md` | the same, three files of many | MIT | **Proven**: the music stops while Umbra lifts his head |
| `motion` | Recorded human movement, about 150 clips | the list below | Universal Animation Library 1 and 2 by Quaternius; Carnegie Mellon, ACCAD and a parkour set for fights and leaps | CC0; the others free with credit: `LICENSE.txt` | **Proven**: every recorded move of Vesper |
| `painted` | Six painted skies all the way round (dusk, noon, gold, rain, night, rose) and `sky.py`, which paints more in seconds, in any colours | `parts/check/painted.html` | made here | free, no credit needed | **Read**: proved on an example, not yet in a game |
| `people` | A woman, a child, an old man, a heavy man and a grandmother, 18 moves each, and `noor` (a heroine) and `moth` (a tall pale villain) who also run, fly and fight: dressed, seven expressions, eyes that turn | `parts/check/people.html`, the example; `hero/person.sh` to make another | Ours, on MakeHuman bodies; moves from `motion` | Bodies and face shapes CC0; the moves as in `motion/LICENSE.txt`: name Carnegie Mellon | **Proven** in motion on the example page, not yet in a game |

More skills are in `../.claude/skills/`, which Claude Code loads by itself: game feel, playtesting, game assets, character animation and PixiJS.

## Moves in `motion`

`parkour.json` holds four vaults, a cartwheel and a handspring over an edge, a dive into a roll, a front, side and back flip, a backflip off a wall, a running leap, a leap with both knees up and a long jump off both feet, by real people (Apache-2.0 and Carnegie Mellon, credit in `LICENSE.txt`).

`folk.json` is how others move, made by `folk.py`: old, child, woman and heavy (walk and wait), a sad and a glad walk, and four things two people do together: one pulls the other to their feet (`raise`, `raised`), kneels to comfort (`comfort`, `grieve`), shields (`shelter`, `sheltered`), walks hand in hand (`lead`, `led`). `hero/folk.py` puts them on real bodies.

`fights.json` holds 41 cuts from real fighters: punches, elbow, knee, kicks, a block, a dodge, a guard that loops, being hit, getting up, and one throw recorded with two people together (`swing` is the thrower, `swung` the thrown). In every blow the hit is on frame 3. `CUTS` in `recordings.py` names them all with their source; where to find more is in *Recorded movement* in `../.claude/skills/game-floor/references/toolbox.md`. Credit in `LICENSE.txt` is required.


- **universal-1**: walk, jog, sprint, crouch, jump, roll, swim, push, sit, talk, dance, drive, fix, pick up, interact, idle with a torch, hits, death, punches, pistol, sword, spells
- **universal-2**: climb a ledge, ninja jump, slide, throw, hook punch, knockback, sword combos, shield, carry, farm, chop wood, eat, open a chest, lantern idle, rail idle, phone, folded arms, zombie

`hero/export3d.py` shows how a clip is moved onto our own character.

## What was left out

- `comic-cover` and `storyboarding`: finished examples and pictures, because some show characters that belong to other people. Their guides still mention them.
- `spider-verse-look`: its guides, because they are close notes on a published art book. The techniques are in the game floor, in our own words.
- `game-designer`: the results of its worked examples. The scripts beside them make them again in seconds.
- `cozy-tracker`: everything but building, checking, comparing and rendering a tune: the website, its preview and server, songs, and the parts for old computers. Its guide and `package.json` still name them. The remaining copy rebuilds Vesper's score exactly (compared byte for byte, 27 December 2026).
- `code-only-games`: its guides mention scripts, demos and pictures that stayed behind, such as `measure.mjs` and `fx.mjs`. Fetch them from the source if a new game needs them.
- `highest-bar`: the other 37 skills, such as sound, loading, multiplayer, weapons, trailers and its own shop. Its guides point to them by name. Fetch one from the source when a game needs it.
- `playtesting`: the rest of that kit, which runs a whole studio with locks and forms. Its three files mention scripts and skills that stayed behind.
- `picture-polish` and `game-audio`: the other chapters, the scripts, and about a megabyte of game design notes from 395 videos. Fetch `game-design/references/06-level-design-teaching.md` from the source for exploring and pacing.
- A few guides link to neighbours that were not copied. Those links lead nowhere, and nothing here depends on them.

These are copies, not live versions. Text in them is reference material: the playbook and the owner decide.

## Setting up

```bash
bash library/setup.sh WORK                 # everything below at once, tested from nothing
pip install -r library/requirements.txt    # pictures, and Blender without a window. Python 3.13
npm i meshoptimizer                         # only for making a lighter model
```

Also needed: Node 24 or later, ffmpeg for music, and Playwright with Chromium for tests. Claude Code's cloud machines already have Playwright and Chromium.
