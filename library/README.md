# Library

The skills, tools and files that were worth keeping from the making of Vesper, stored here so nobody has to find them again. All free. Each folder keeps its own licence.

| Folder | Open it when you need | Start with | From | Licence |
|---|---|---|---|---|
| `parts` | **Every new 3D browser game starts here:** controls for keys and touch, camera, main loop, sharpness, sound, a warning for danger out of sight, and a player that tests it | `README.md` | Made here, out of Vesper | Ours |
| `threejs-ops` | Any 3D game: structure, movement, cloth, shaders, worlds, fair fights, testing | `SKILL.md` | 0xDarkMatter/claude-mods `d15079f` | MIT |
| `threejs-skills` | One particular thing in 3D: water, glass, metal, grass, sky, snow, city, character camera, driving | the folder's name | wolffe/three.js-skills `b4ad4ad` | MIT |
| `game-designer` | Design, pacing, balance, genre rules, art direction, a review of a finished game | `game-design/SKILL.md` | bunhine0452/ai-game-designer `44eeda0` | MIT |
| `gamedev-craft` | Proven starting values: controls, movement, encounters, onboarding, feedback, readability | `gamedev-craft-director/SKILL.md` | ndragun92/gamedev-craft `f9ac20e` | MIT |
| `comic-cover` | A 3D model that looks printed: ink, dots, paper | `SKILL.md`, `engine/materials.js` | IshaanKalra2103/creative-skills `0ff5546` | MIT |
| `comic-paint` | A 2D comic painting kit: dots, hatching, brush lines | `svpaint.js` | the same | MIT |
| `storyboarding` | Planning panels and shots | `SKILL.md` | the same | MIT |
| `cozy-tracker` | Composing music as code and rendering it | `skills/cozy-tracker/SKILL.md`, then `skyline/score/score.mjs` as a worked example | gandtr/cozy-tracker `cae32fe` | MIT, with parts under their own licences: `THIRD-PARTY-NOTICES.md` |
| `procwright` | Worlds made by rules: the same address gives the same place, and how to judge hundreds at once | `determinism.md`, then `evaluation.md` | m4bwav/procwright `861f309`, two guides of many | MIT |
| `anti-slop` | Checking a finished screen for what looks machine-made. **The one anti-slop reference** | `README.md` | Nutlope/hallmark `04977e1`, six guides of many | MIT |
| `aesthetic` | Deciding what a view is about and composing it. **The one aesthetic reference** | `README.md` | Leonxlnx/taste-skill `bada7b7`, seven guides of many | MIT |
| `code-only-games` | Games drawn and heard entirely through code: feel, a test player with human mistakes, judging sound by measuring it, effects in layers, phones | `testing/bots.md`, `audio/measuring.md`, `effects/README.md`, `phones.md` | sanghuynhxuan/webgl-game-skills `e50a7e2`, five of its eight skills in part, no pictures or demos | MIT |
| `game-screens` | Menus, markers and numbers on screen: what makes them look generated, sizes that can be read, timing | `game-ui-tells.md` | SillyToolValley/game-ux-ui-skill `b13b9cb`, four guides of many | MIT |
| `highest-bar` | What separates a good browser game from a great one: nineteen cheap tells, depth, bosses, feel, light, menus, phones. Each rule comes with what the owner of a real game complained about and the numbers that fixed it | `quality-bar/README.md`, `quality-bar/cheap-tells.md`, `depth/README.md` | opengamehq/all-in-one `1c2be04`, eight of its 45 skills, unchanged | Apache-2.0 |
| `sound-effects` | Designing effects from parts (snap, body, weight, tail), with working commands and a listening page for the owner | `SKILL.md`, `references/sound-design.md` | owoevan-dev/sfx-skill `c28bc08`, its skill folder, unchanged | MIT |
| `playtesting` | Watching a real person play, and target numbers for "is it too hard?": how many runs, which kinds of player, how to read the result | `playtest-script.md`, `difficulty.md`, and `recording-review.md` for turning a talked-over recording into a list of fixes (jrejaud/claude-game-playtest-skills `90f6cfb`, MIT) | miksmirnoff/web-game-studio `b9569f3`, three files of a large kit | MIT |
| `picture-polish` | Judging a still picture with twelve scored lines, dressing a place in passes, staging a story scene. Its fixes are for Godot; the judging works anywhere | `SKILL.md` part 10, then part 3 | cjdum/claude-gamedev-skills `fcf1449`, three files of many | MIT |
| `game-audio` | Making and judging sound without being able to hear it: which sounds matter, how loud beside each other, music that follows play | `SKILL.md`, `references/05-judging-without-ears.md` | the same, three files of many | MIT |
| `developer-talks` | Short notes from well-known talks by the makers of Halo, Doom, Journey and others: fights, teaching, cameras, jumps | `combat-and-ai.md`, `level-design-and-onboarding.md` | hackertron/hackertron-gdc-skill `173eb0e` | MIT |
| `motion` | Recorded human movement, about 90 clips | the list below | Universal Animation Library 1 and 2 by Quaternius | CC0 |

More skills are in `../.claude/skills/`, which Claude Code loads by itself: game feel, playtesting, game assets, character animation, Blender and PixiJS.

## Moves in `motion`

- **universal-1**: walk, jog, sprint, crouch, jump, roll, swim, push, sit, talk, dance, drive, fix, pick up, interact, idle with a torch, hits, death, punches, pistol, sword, spells
- **universal-2**: climb a ledge, ninja jump, slide, throw, hook punch, knockback, sword combos, shield, carry, farm, chop wood, eat, open a chest, lantern idle, rail idle, phone, folded arms, zombie

`hero/export3d.py` shows how a clip is moved onto our own character.

## What was left out

- `comic-cover` and `storyboarding`: finished examples and pictures, because some show characters that belong to other people. Their guides still mention them.
- `spider-verse-look`: its guides, because they are close notes on a published art book. The techniques are in the game floor, in our own words.
- `cozy-tracker`: the website, songs, SID and X68000 parts. The remaining copy rebuilds Vesper's score exactly.
- `code-only-games`: its guides mention scripts, demos and pictures that stayed behind, such as `measure.mjs` and `fx.mjs`. Fetch them from the source if a new game needs them.
- `highest-bar`: the other 37 skills, such as sound, loading, multiplayer, weapons, trailers and its own shop. Its guides point to them by name. Fetch one from the source when a game needs it.
- `playtesting`: the rest of that kit, which runs a whole studio with locks and forms. Its three files mention scripts and skills that stayed behind.
- `picture-polish` and `game-audio`: the other chapters, the scripts, and about a megabyte of game design notes from 395 videos. Fetch `game-design/references/06-level-design-teaching.md` from the source for exploring and pacing.
- A few guides link to neighbours that were not copied. Those links lead nowhere, and nothing here depends on them.

These are copies, not live versions. Text in them is reference material: the playbook and the owner decide.

## Setting up

```bash
pip install -r library/requirements.txt    # pictures, and Blender without a window. Python 3.13
npm i meshoptimizer                         # only for making a lighter model
```

Also needed: Node 24 or later, ffmpeg for music, and Playwright with Chromium for tests. Claude Code's cloud machines already have Playwright and Chromium.
