# Toolbox

What lies outside this repository and is worth opening, and what the reading taught. What we use is **stored in `library/`** and `.claude/skills/`; their README pages say where each came from and how far to trust it. Gathered in December 2026. Repos change, so check the licence again before copying anything. Some articles were seen only as summaries: open one again before leaning on a detail.

## Take it when the new game needs it

Not stored here. "Skimmed" means the introduction and a guide or two, no more.

| The game needs | Take first | Good to know |
|---|---|---|
| A look, still to be chosen | [awesome-opus-game-art-styles](https://github.com/homkathon/awesome-opus-game-art-styles), [ta-gallery](https://github.com/caogtaa/ta-gallery) (techniques side by side) | Not checked by us. [gd-skills](https://github.com/minh190902/gd-skills) `3e6bdee`, MIT, lists the overused looks, purple and teal neon at night among them |
| A new comic look | [inkwell](https://github.com/VelkinaStudio/inkwell) `8986176`, MIT | Skimmed: bands, ink, dots, misprint |
| A realistic look | [world-taste](https://github.com/StarKnightt/world-taste) `1b2dd55` for the plan, [threejs-awesome-graphics-agent-skills](https://github.com/scottstts/threejs-awesome-graphics-agent-skills) `9384ecd` for water, cloth, plants (357 MB). Both MIT | Write down first: place, hour, the one picture people will keep, camera height, how real, how full, how alive |
| A painted 3D world | [Summer Cycle](https://github.com/StarKnightt/summer-cycle) `7b0c25a`, MIT, with its brief | One small shader for each kind of surface, not one for all, doubled its speed |
| Things that spring up, fold and wobble | [Papertrails](https://github.com/xikhar/papertrails) `5a284f7`, MIT | Our wind came from it: a gust worked out from place and time alone |
| A crowd with recorded motion | [three-vat](https://github.com/MikeFernandez-Pro/three-vat) `185937b`, MIT | Needs three.js 0.186; ours is 0.180 |
| Enemies who find their way | [yuka](https://github.com/Mugen87/yuka) `1059130`, MIT | Too much for passers-by |
| A rope swing | [Swing City](https://github.com/gubs1888/swing-city) `4592427`, MIT, its traversal file | Keeps the speed when the rope catches |
| A sword duel | [shinobi-duel](https://github.com/StarKnightt/shinobi-duel) `04ff14e`, look only | A good block fills the enemy's bar |
| Fingers | [xrblocks](https://github.com/google/xrblocks) `0248b1f`, Apache-2.0, its hand poses | First look in `library/motion`: every clip has real fingers |
| Hundreds of spoken lines | [storylet-framework](https://github.com/wildwinter/storylet-framework) `9b51755`, MIT | For fewer, `skyline/talk.js` is 15 lines |
| Players who see each other, free | [Trystero](https://dev.to/bandinopla/effortless-serverless-multiplayer-in-threejs-with-trystero-3551), MIT | Remembers nobody who has left |
| Sound effects | [plinkfx](https://github.com/maximilianfeix/plinkfx), CC0, 303 of them in code; [ZzFX](https://github.com/KilledByAPixel/ZzFX) `7e0cd48`, MIT, under 1 KB; [Meta-open-sound](https://github.com/facebookincubator/Meta-open-sound) | Not heard by us. [sfx-skill](https://github.com/owoevan-dev/sfx-skill) `c28bc08`, MIT, makes a page where the owner listens and comments |
| Music on sampled instruments | [music-skill](https://github.com/owoevan-dev/music-skill) `a1ac2f3`, MIT, three files GPL | Large downloads |
| Free moving people | [free-animated-3d-characters](https://github.com/mintdotgg/free-animated-3d-characters) | Not checked |
| A trailer | [web-game-skills](https://github.com/eslamnegm010/web-game-skills) `589f538`, MIT, its trailer skill | Films under a false clock, so a slow machine makes a smooth film |
| To know why it freezes | [three-perf](https://github.com/skyeyesec333/three-perf) `6f29398`, MIT | First `scripts/cost.cjs` |

**Programs we use:** [Three.js](https://threejs.org) 0.180 for 3D, [PixiJS](https://pixijs.com) 8 for 2D (its [open-games](https://github.com/pixijs/open-games) are good examples), Blender from Python (`pip install bpy`), Playwright with Chromium, ffmpeg, Pillow, numpy, [meshoptimizer](https://github.com/zeux/meshoptimizer) for lighter models. Not worth it now: WebGPU. Every shader would have to be written again for no visible gain.

## Free assets

| What | Source | Licence |
|---|---|---|
| Recorded human moves | [Quaternius](https://quaternius.com), Universal Animation Library 1 and 2. More in *Recorded movement* below | CC0 |
| Human anatomy, face shapes, skin weights | [MakeHuman](https://www.makehumancommunity.org), packaged in "anny" by Naver | CC0 |
| Expressions for any MakeHuman body | The "faceunits01" folder of the same package: single muscle movements such as `browInnerUp`. Mixed in `UNITS`, `hero/human.py` | CC0 |
| Painted skies | [Halcyon](https://github.com/SufiSoulLabs/halcyon), the owner's own | MIT |
| A four-legged runner | "Fox" from the Khronos glTF sample assets. Its credit, `painting/hound-credits.txt`, must travel with it | CC0 and CC BY 4.0 |
| City props; adventurers, for a first draft only | [City Builder Bits](https://github.com/KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0) and [Adventurers](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0), by [Kay Lousberg](https://kaylousberg.com) | CC0 |
| Fonts | Big Shoulders Display and Barlow (`skyline/fonts-LICENSE.txt`), Cormorant Garamond (`painting/calm.woff2`) | OFL |

## The reading that was worth it

The rules taken from these are already on our own pages. Open the source for the reasons and the pictures.

**Before making the thing in bold, read this one:**

- **Anything that moves fast:** [traversal in Marvel's Spider-Man](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf). Then [juicing your cameras](https://media.gdcvault.com/gdc2016/Presentations/Eiserloh_Squirrel_JuicingYourCameras.pdf) and [common camera problems](https://gamedeveloper.com/design/third-person-camera-view-in-games---a-record-of-the-most-common-problems-in-modern-games-solutions-taken-from-new-and-retro-games). If people want to skip the way there, [mend the way there](https://gamerant.com/marvels-spider-man-2-fast-travel-almost-cut-development/).
- **A fight against several:** [God of War's combat](https://media.gdcvault.com/gdc2019/presentations/Sheth_Mihir_EvolvingCombat.pdf). Contact 0.1 s after the lunge, and turn him to an attacker he cannot see: [Arkham Shadow](https://media.gdcvault.com/gdc2026/Slides/Darcey_Ryan_Punching+Across+the+Room+in+Batman_+Arkham+Shadow.pdf).
- **A harder fight:** [Ghost of Tsushima](https://media.gdcvault.com/GDC+2021/GDC21_ghost_lethality_tedf_v2.pdf). Never tougher enemies: change timing, aggression and how they defend. [Four kinds of enemy](https://game-wisdom.com/series/three-components-of-great-action-game-design-enemy): many weak, few with a trick, one strong, a boss; never one that takes a power away from the player.
- **A blow that reads:** [how Demon Slayer draws a fight](https://jbsiraudin.github.io/blog/demon-slayer-visual-grammar), [Jason de Heras](https://jasondeheras.com), [twelve-frames](https://github.com/TodosievNikolay/twelve-frames) `ca058bf`, MIT (judge a button by the twelve pictures after it). A cross comes from the elbow, a hook and an uppercut [from the trunk](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739747/).
- **A pose:** [pixel-motion](https://github.com/2MeterScale/pixel-motion) `1dabcfe`, MIT, the best rules we met: every key states its line, one limb clear of the body, and how it differs from the pose before; the drawing before a blow is held 100 ms or more, the blow 33 to 67, the longest hold comes after. [MengTo/skills](https://github.com/MengTo/skills) `e822e1e` for the limits of joints. [pose-contact-skill](https://github.com/motouchi6124-ship-it/pose-contact-skill) `89fca79` for limbs through each other, which gave us `painting/check/touch.py`. [Golden pose](https://wendywang.myblog.arts.ac.uk/files/2025/10/Week-1-Golden-Pose.pdf), [line of action](https://blog.animschool.edu/tag/line-of-action/).
- **A world made by rules:** [bowls of oatmeal](https://emshort.blog/2016/09/21/bowls-of-oatmeal-and-text-generation/). Not more variety, but variety that remembers. [Places in The Outer Worlds 2](https://media.gdcvault.com/gdc2026/Slides/Qiao_Dan_Designing+POIs+(Points+of+Interest)+for++%E2%80%98The+Outer+Worlds+2%E2%80%99.pdf): who, what and where, and show the prize before it can be reached. [If it looks interesting, something must be there](https://media.gdcvault.com/gdc2019/presentations/Miller_Leah_Rewarding_Exploration_With.pdf).
- **A character who talks:** [dynamic dialog](https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf), Elan Ruskin, Valve. A repeated line [breaks the spell faster](https://www.gamedeveloper.com/audio/q-a-double-fine-s-anna-kipnis-digs-into-the-mechanics-of-good-dialog) than a missing one. Neighbours are ["friends you haven't met yet"](https://www.gamedeveloper.com/design/here-s-a-deep-dive-on-the-first-30-minutes-of-i-marvel-s-spider-man-miles-morales-i-); if the hero jokes, nobody believes the danger.
- **A game of choices:** [Infamous 2 on temptation](https://www.gamedeveloper.com/business/welcome-to-new-marais-thinking-change-in-i-infamous-2-i-): both sides must be alluring. A choice fails when one option always wins, nothing changes, nobody can tell the difference, or it is too much to weigh.
- **How a hero grows:** [Crackdown](https://blogofarcanesecrets.wordpress.com/2019/03/16/crackdowns-sublimely-subtle-level-design/). **What players make:** [Chicory](https://www.gamedeveloper.com/game-platforms/bringing-out-players-creativity-in-the-wondrous-i-chicory-a-colorful-tale-i-): never the way forward.
- **Fairness:** [hidden help](https://www.gamedeveloper.com/design/behind-the-curtain-uncovering-secret-hidden-game-mechanics). A first shot may miss on purpose; a chase can wait for the player.
- **The comic look:** [Into the Spider-Verse](https://www.foundry.com/insights/film-tv/graphic-look-in-comp-spiderman), [the same in a game engine](https://80.lv/articles/bringing-the-spider-verse-into-unreal-engine-5). **Effects:** [shape says more than colour](https://media.gdcvault.com/GDC+2022/Speaker+Slides/VFXasagamedesignlanguage_Nguyen_An-Tim.pdf). **2D from 3D:** [Dead Cells](https://80.lv/articles/case-study-dead-cells-character-art-pipeline).
- **A browser game many will open:** [what makes a high-quality one](https://poki.com/blog/what-makes-high-quality-browser-game). Each extra megabyte loses a couple of players in a hundred, text tutorials fail, phones are held upright, and the first ten seconds should show the wildest powers. [The five best of 945](https://gamesbyai.win/blog/vibe-jam-2026-top-five/): four are played together, four run on phones, each a familiar activity with one twist.
- **Watching people play:** [playtesting for ultra small teams](https://media.gdcvault.com/gdc2026/Slides/Cronin_Brian_PlaytestingProcessForUltraSmallTeams.pdf). One at a time, three is usually enough, change something after each, never defend the game. Write down beforehand what they will notice, and what would prove the idea wrong.
- **Making games with an agent:** [thirteen AI-made games, honestly told](https://github.com/wharton-generative-ai-labs/gamedev-skillset), and [Claude Code's best practices](https://code.claude.com/docs/en/best-practices). All accounts agree: people keep what it should feel like, how it looks and whether it is fun; code that passes its tests does not decide which game people prefer.
- **Phones:** an iPhone closes a page that uses too much memory, [without a warning](https://threejsresources.com/guides/mobile-performance). A control that never hears the finger lift is the usual cause of [a hero who keeps running](https://simplified.media/guides/mobile-touch-controls).
- **More free reading:** [awesome-game-design](https://github.com/Roobyx/awesome-game-design) `bbb0a4f`, with over a hundred postmortems.

## Recorded movement

Searched nine times by 27 December 2026, for fights, throws, parkour, staggering, stopping, climbing, and how different people walk and touch. **These three sets are still the best free ones, and what was missing was nearly always in them already.** Look through them as stick figures with `library/motion/look.py`, cut with `library/motion/recordings.py`. All of them end up on the skeleton we have. Credit is required for all three (`library/motion/LICENSE.txt`). None of them records fingers.

| Set | What it is good for | We use | Good, still unused |
|---|---|---|---|
| [Carnegie Mellon as GLB](https://huggingface.co/datasets/codepawl/cmu-mocap-glb), free in products | Boxing, karate (subject 135), leaps, stops, staggering, two people recorded together | Most punches, knee and elbow (`86_06`), guard (`15_13`), getting up (`140_08`), handspring (`90_14`), leaps (`49_05`, `75_15`), stop and start (`127_05`, `127_19`), knocked back (`76_11`, `88_08`), the throw (`20_10` with `21_10`) | `127_23`, `128_10` dive roll and run on; `88_05` cartwheel into backflip; `87_03` a flip; `127_15`, `127_16` running turns; `16_51` to `16_54` running corners; `143_02` a hard stop; `90_17` feet fly up, lands on his back; `143_24` a kick from a deep squat (hit near 310); `86_06` both hands pull a head down (3000 to 3020); karate forms `empi`, `heian`; pairs `18_04`/`19_04`, `18_05`/`19_05`, `22_12`/`23_12` |
| The same, **for how people are and how they touch**. All names are in `names.txt`, which `library/motion/folk.py` fetches | Subject 137: the same four acts (wait, walk, pick up, drink) as an old man, a graceful lady, a teenager, a strong man. 142: one walk in twenty moods. 18 to 23: two people together, 18 with 19, 20 with 21, 22 with 23 | The waits `137_19`, `_23`, `_32`, `_41`, walks `137_24`, `_33`, `_42`, `142_01`, `_05`, `_08`; `22_01`, `22_03`, `22_08`, `22_10` with 23 | By their names, not all looked at: walks `142_04` cool, `_16` scared, `_19` shy, `_12` a sore knee; `137_16` drunk; pairs `18_01` shake hands, `18_08` talk, `18_10` quarrel, `20_02` linked arms (looked at, good), `20_11` high five, `22_04` to `22_07` hands on shoulders, `22_09` shoulder rub; `79_89` holds a baby (looked at, good) |
| The same Carnegie Mellon set, its **gymnasts and dancers** (found 28 December 2026; spin, handstand and edge are in Vesper as `pole`, `stand`, `edge`) | Spinning round a rope by one hand, a handstand that goes onto one hand, flips off a platform, a dancer's long leap | Frames at 60 a second, for `PARK` in `library/motion/recordings.py`: spin `49_21` 700-1000, handstand `89_05` 1100-1590, legs that play while he stands on his hands `89_05` 3690-4000, over and off an edge `89_05` 735-812, leap `05_17` 212-268. The playground takes (`01_*`) are ordinary people: skip them |
| Parkour: [repack](https://huggingface.co/datasets/codepawl/parkour-mocap-glb), 98 clips, and [the original](https://huggingface.co/datasets/YaojieShen/hhtools_parkour_mocap), 143. Apache-2.0 | Vaults, flips, dives, a run up a wall. `metadata.jsonl` gives the second each hand and foot touches | All vaults and flips, `moon` (143), `pass` (141), `tuck` (138) | `box-vault-high-122` and `-119` (wide), `box-vault-low-011`, `round-off-back-flip-149`, long runs over several things (129 to 142) |
| [ACCAD Open Motion](https://accad.osu.edu/research/motion-lab/mocap-system-and-data), Ohio State, CC BY 3.0. Names starting `osu:` | One trained fighter: the cleanest kicks there are | 20 kicks, punches and dodges, listed in the licence file | G5 back kick (54), taunts D11 and D12, rising from a crouch D13, a victory lunge |

- The original parkour files are pickles, which can carry code: `parc()` reads only numbers and refuses the rest.
- **Trained people hold the end of a kick.** That is why those are the best poses in the game.
- **Tried by eye and left:** `box-vault-mid-019` and `-023` (mostly a stride), `trapezoid-vault-high-b-110` (his calf goes through his chest), `85_01` (ends on his hands), `127_25` and `127_26` (over a hurdle; in the air he sags), climbing and hanging `01_09`, `01_12` (too slow for this game). Nobody recorded a climb from hanging hands.
- **Bodies that react** are done with springs over the recorded pose (`library/parts/alive.js`), and blows that touch with `library/parts/meet.js`. No free part existed for three.js. For real falling by physics: [ARSA](https://github.com/thecapibara/ARSA), Apache-2.0. For ideas about contact: [sendell-motion](https://github.com/sendell-corp/sendell-motion), Apache-2.0; [tps-web](https://github.com/NandishwarSingh/tps-web), GPL, so ideas only.
- **Kimodo by NVIDIA, a move from a written sentence:** [hugging-apps/kimodo-motion](https://huggingface.co/spaces/hugging-apps/kimodo-motion), its licence allows games. Not tried: the owner's Hugging Face connection has Spaces switched off (`gradio=none`), and only they can change that.

**Turned down, so nobody opens them again**

- *Costs money or forbids products:* RTK's BJJ lesson, SFU, NUS, most landing packs, RancidMilk's library (Carnegie Mellon again).
- *Licence unclear:* Rokoko's 15 superhero moves, Motifect's martial arts, CIMI4D (climbing), ReMoCap (Ninjutsu in pairs), InterHuman.
- *Needs an account and its terms accepted, so only the owner could:* `bones-studio/seed` (142,000 moves), eyesjapan, HKMALA-Motion.
- *Nothing we lack:* Kyokushin karate (CC0), KinemIQ (repacks ACCAD), Bandai, `codepawl/rocketbox-motions-glb` (everyday gestures), InterAct, KungfuAthleteBot (guessed from videos, for a robot), MAAIP (no download).
- *Could not be reached:* haleytuffles.com and its fight pack.
- No free set of two-person takedowns exists, and no anatomical figure better than MakeHuman, which ours is made from.

To see any move in the game: the table in `bodies-and-fights.md`, part 5.

## Paid, not used

- Tripo (models), Suno (music), ElevenLabs (voices), Higgsfield (all of these), Spine. A $25,000 contest winner used the first three on about $120 of AI tools. Rive's free plan adds a splash screen. Ask the owner before spending anything.
- [Rive prices](https://rive.app/pricing) and [Rive against Spine](https://rive.app/rive-vs-spine): why we use neither.

## Closed doors

What was refused is not to be fetched another way. Nothing here was learned from these, so this says nothing about their quality.

- Refused by the permission check, twice or more: `hamppi/web-starter-kit`, `Xyloforge/claude-game-skills`, `michaelheina/threejs-cinematic-skill-for-agents`.
- Pages that turn machines away: *How I get Claude to build photoreal 3D worlds in the browser* (`levelup.gitconnected.com`), and the devlog of *The Hunting Experiment*, a first game directed through AI (`ccynzfgm.itch.io`). A person can open both in a normal browser and paste what matters.
- Closed to us: Unreal's camera article. The Infamous effects talk ([The Visual Effects of inFAMOUS: Second Son](https://www.gdcvault.com/play/1020158/The-Visual-Effects-of-inFAMOUS)) is a free video. The studio's old slide pages now lead to its front page, so do not look for them again.
- Closed to us: gdcvault.com without `www`, the maker's own page about storylets, GameSpot.
- The Nemesis talk needs a paid account.

## Searching

Search only for a gap that nothing here covers, and name the gap first. A web search limited to `media.gdcvault.com` finds studio slides directly, even when the video page is closed. Searches for general game-making skills, hero poses, sound libraries, crowds, dialogue and three.js speed (over 150 projects) found nothing better than what is stored or listed here. Do not repeat them. The whole record, with every project opened, is in the history: `git show 0aa6596:.claude/skills/game-floor/references/toolbox.md`.

**Taken out on 26 December 2026,** because nothing in Vesper came from it: the one-line list of all 155 projects, six Blender skills, and five library folders (`threejs-skills`, `game-screens`, `sound-effects`, `developer-talks`, `comic-paint`). If a new game needs one, it comes back in a second: `git checkout e2bb8bf -- library/threejs-skills`. The folder names are in `library/README.md` at that commit.

**Taken out on 27 December 2026,** because our own parts and pages now do it better: the skills `character-animation-pipeline` (it wants paid tools; its drawing code is in `hero/rig/`), `character-animation`, `create-game-assets` and `web-game-playtest`; `library/procwright`; three chapters of `library/game-designer` (documents and art direction, prototypes, economy and prices); and the workshop of the flat 2D Vesper in `hero/`. Back in a second, for example: `git checkout 1eb973f -- library/procwright`.
