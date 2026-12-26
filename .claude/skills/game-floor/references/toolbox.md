# Toolbox

Everything opened or tried while making Vesper, and what came of it. Versions are the commits we read. Repos change, so check the licence again before copying anything.

The ones worth reusing are **stored in `library/`**, so there is no need to find or open them again. This page is the record of where they came from and why. For repos that are only linked here, the useful ideas are already in Vesper's code.

Grouped by what you need, not by when it was found. All of it was gathered in December 2026.

- **Read, skimmed, listed**: how far somebody got. Skimmed means the introduction and one or two guides. Listed means only the description.
- **Lead, not a source**: blocked, or no clear record that it was read.
- Some articles were read in full and some only as summaries, so open one again before leaning on a detail.

## Best starting points

| Need | Go to | Result |
|---|---|---|
| A comic look | [creative-skills](https://github.com/IshaanKalra2103/creative-skills) `0ff5546`, MIT: `spider-verse-look`, `sketch-storyboarding`, `comic-cover` | The biggest single jump in looks. Learned rules, copied no art |
| Comic shading in the browser | [spiderverse-3d](https://github.com/ishuagrawal/spiderverse-3d) `d3ef5d6`, MIT | Ideas for reflections and billboards |
| Three.js and action game craft | [claude-mods](https://github.com/0xDarkMatter/claude-mods) `d15079f`, MIT: `threejs-ops` | Cloth, fairness rules, short freezes on a hit |
| Three.js reference | [three.js-skills](https://github.com/wolffe/three.js-skills) `b4ad4ad`, MIT | Reference while building |
| Design, pacing, not looking generated | [ai-game-designer](https://github.com/bunhine0452/ai-game-designer) `44eeda0`, MIT | Found the weak opening; led to the newspaper ending |
| Music as code | [cozy-tracker](https://github.com/gandtr/cozy-tracker) `cae32fe`, MIT | Rendered the whole score to MP3. Needs ffmpeg |
| Starting values for feel and fights | [gamedev-craft](https://github.com/ndragun92/gamedev-craft) `f9ac20e`, MIT | Warning lengths, acceleration, one attacker at a time |
| Enemies in a hero city | [shade-verse](https://github.com/shifatmasud/shade-verse) `7a221b3`, MIT | Turn-taking, punchy hits |
| Lightning | [Lightning-VFX](https://github.com/SahilK-027/Lightning-VFX) `13156e2`, MIT | The idea of bolts that grow and split |
| Lighter models | [meshoptimizer](https://github.com/zeux/meshoptimizer), MIT, on npm | 101,000 triangles down to 28,000 |

## Installed in this repository

Listed with sources and licences in `../../README.md`. How much each helped:

- **character-animation-pipeline**: the most useful for a character sheet and drawn faces. It recommends paid services; we used free models instead.
- **web-game-playtest**: shaped how every scene is tested.
- **game-feel**: camera shake, freezes, squash.
- **create-game-assets**: "approve one hero at real size first" came from here.
- **character-animation**: timing and weight.
- **pixijs**: use it for a 2D game (`earlier/city/` is one).
- **blender-…** (six): mostly unused, because we drove Blender from Python directly.

## Engines and programs

- [Three.js](https://threejs.org) 0.180, MIT: our choice for 3D. In 2026 four of the top five in a 945-game AI contest used it.
- [PixiJS](https://pixijs.com) 8, MIT: our choice for 2D. Its [open-games](https://github.com/pixijs/open-games) show what a readable cartoon character looks like.
- Blender as a Python package (`pip install bpy`): modelling, rigging and export without a window.
- Playwright with Chromium: plays and photographs the game. ffmpeg: sound. Pillow, numpy, opencv-python-headless and cairosvg: pictures. esbuild was installed once along the way.
- [pixijs-skills](https://github.com/pixijs/pixijs-skills): Pixi's official guides. The copy here came from the npm package.

## Free assets

| What | Source | Licence |
|---|---|---|
| Recorded human moves | [Quaternius](https://quaternius.com), Universal Animation Library 1 and 2 | CC0 |
| Human anatomy, face shapes, skin weights | [MakeHuman](https://www.makehumancommunity.org), packaged in "anny" by Naver | CC0 |
| Painted skies | [Halcyon](https://github.com/SufiSoulLabs/halcyon), the owner's own; two of them are `painting/calm.jpg` and `heat.jpg` | MIT |
| A four-legged runner | "Fox" from the Khronos glTF sample assets, with walk and run. Made into the shadow hounds. Its credit line is `painting/hound-credits.txt` and must travel with it | CC0 and CC BY 4.0 |
| City props; adventurers | [City Builder Bits](https://github.com/KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0) `6397691` and [Adventurers](https://github.com/KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0) `672074b`, by [Kay Lousberg](https://kaylousberg.com). Good for a first draft; Vesper outgrew the city set and draws its own street now | CC0 |
| Fonts | Big Shoulders Display and Barlow, `@fontsource` on npm | see `skyline/fonts-LICENSE.txt` |
| A font for a quieter page | Cormorant Garamond (`painting/calm.woff2`) | OFL |

## How things look

The two references for every screen come first.

- **Anti-slop: [Hallmark](https://github.com/Nutlope/hallmark)** `04977e1`, MIT. Numbered checks with the fix beside each. Chosen because its rules can be answered yes or no. In `library/anti-slop/`.
- **Aesthetic: [taste-skill](https://github.com/Leonxlnx/taste-skill)** `bada7b7`, MIT. Chosen for its guides to drawing, depth and light, which work for any picture. In `library/aesthetic/`. Not installed as a skill, because it runs a command whenever Claude stops.
- [anime-game-builder](https://github.com/amirmushichge/anime-game-builder) `d3e30c9`: no licence, so only ideas in our own words. When a place feels empty, show one interrupted everyday scene before adding a crowd. Change something on the way back.
- Seen in search, not opened: `madebymustafa/design-taste` (MIT), `pbakaus/impeccable`, `bitjaru/styleseed`, `agiwhitelist/auteur`.
- **[Papertrails](https://github.com/xikhar/papertrails)** `5a284f7`, MIT. A walk through a paper pop-up world, and one of the best looking browser games we have seen. Its folding, wind, music and day-and-night files were read in part, and one picture looked at. It gave us the wind: a gust is worked out from place and time alone, so neighbours meet the same front one after another and nothing has to be stored. Also worth opening for things that spring up and wobble (`src/world/fold.js`), and for one settings file per system with the reason beside each number. An earlier note here said it was a swinging game with its own skill. Both were wrong: it had been listed without being opened.
- [Summer Cycle](https://github.com/StarKnightt/summer-cycle) `7b0c25a`, MIT: a finished painted 3D game made with Claude, with its brief. Worth knowing: one small shader for each kind of surface instead of one for all doubled its speed, and it checks the screen's own refresh rate before lowering quality.
- [inkwell](https://github.com/VelkinaStudio/inkwell) `8986176`, MIT. A ready comic finish: bands, ink, dots, misprint. Skimmed. Vesper already has these. **Take it first for a new comic game.**
- [reference-to-game](https://github.com/gokayfem/reference-to-game) `6a00e49`, MIT. Skimmed. Start from a picture; build one small polished scene and fix its largest mismatch before making more. Some of its tools cost money.
- [threejs-awesome-graphics-agent-skills](https://github.com/scottstts/threejs-awesome-graphics-agent-skills) `9384ecd`, MIT, 357 MB. Skimmed. Finished examples of water, cloth, plants and buildings. **Take it for a realistic look.** Not for a comic one.
- [gd-skills](https://github.com/minh190902/gd-skills) `3e6bdee`, MIT. Its list of overused ideas includes purple and teal neon at night. Read `skills/gd-originality/references/game-defaults.md` before choosing a new game's look.
- [00GameDevs VFX library](https://github.com/00vchannel/00GameDevs-VFX-Library) `d52b8c1`, MIT: effects. Not needed yet.
- [Why AI-built games look generic](https://gameskit.ai/blog/ai-built-game-looks-generic): written rules for shape, material, colour and one signature moment. The site sells a kit.
- [The look of Into the Spider-Verse](https://www.foundry.com/insights/film-tv/graphic-look-in-comp-spiderman): dots, misprints, no blur.
- [Bringing the Spider-Verse into Unreal](https://80.lv/articles/bringing-the-spider-verse-into-unreal-engine-5): cyan and magenta edge light, ink lines from depth and surface direction. Read.
- [Dead Cells' 3D to 2D characters](https://80.lv/articles/case-study-dead-cells-character-art-pipeline), read, and [a longer account](https://www.jikguard.com/news/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-dead-cells), seen only in search results.
- **Lead, not a source.** Look and character: [rewriting the visual rule book](https://www.awn.com/print/animationworld/rewriting-visual-rule-book-spider-man-spider-verse), [a pencil effect in Three.js](https://tympanus.net/codrops/2022/11/29/sketchy-pencil-effect-with-three-js-post-processing/), [how Gris evolves](https://www.mcvuk.com/development/50-shades-of-gris-how-nomada-studio-created-a-game-that-evolves-visually-not-only-mechanically), [2D animation tips](https://gamedeveloper.com/art/5-tips-for-making-great-animations-for-2d-games), [relating to the heroine of Night in the Woods](https://www.gamedeveloper.com/design/helping-players-relate-to-the-heroine-of-i-night-in-the-woods-i-), [free 2D characters](https://rgsdev.itch.io/free-cc0-modular-animated-vector-characters-2d)
- [Effects as a design language](https://media.gdcvault.com/GDC+2022/Speaker+Slides/VFXasagamedesignlanguage_Nguyen_An-Tim.pdf), An-Tim Nguyen. Shape says more than colour.
- [The art director of Infamous: Second Son](https://www.vibe.com/news/movies-tv/interview-horia-dociu-talks-about-infamous-second-son-graffiti-games-art-and-attitude-213888/). Stencils, so that players know their own marks across the city.
- **Lead, not a source.** [How Hi-Fi Rush draws in cartoon](https://80.lv/articles/the-making-of-hi-fi-rush-s-3d-toon-rendering-style), [the look of Orbitals](https://www.unrealengine.com/tech-blog/stepping-inside-a-retro-anime-inspired-game-a-look-into-the-rendering-of-orbitals), [six ingredients of a third-person camera](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera), [enemy design](https://gamedesignskills.com/game-design/enemy-design/).

## Bodies, poses and hands

No ready skill for hero poses was found, in nine searches. `bodies-and-fights.md` says how to use all this.

- **Our own:** `painting/pose-wall.cjs` (every pose from every side in one picture, seconds), `painting/hits.cjs` (blows in the real game), `FINGERS=1`.
- **[MengTo/skills](https://github.com/MengTo/skills)** `e822e1e`, MIT. The combat-animation skill has the limits we use: elbow 10 to 152 degrees and never locked in a blow, wrist under 50, hips lead, then chest, then arm.
- **Copied but not yet read:** [claude-animation-skill](https://github.com/buildwithhanif/claude-animation-skill), licence not checked.
- **Opened last, and the most useful of all:** [pose-contact-skill](https://github.com/motouchi6124-ship-it/pose-contact-skill) `89fca79`, MIT, for limbs that go through each other. Its order is the lesson: check that the pose is possible, measure the overlap in millimetres, repair the pose, and only then look. We wrote our own small version, `painting/touch.py`: every limb is a capsule as thick as the hero's own mesh, and all 35 moves are checked in under a second. Its soft-body baking (Blender, VRM) is not used.
- **Opened later, with the owner's permission:** [pixel-motion](https://github.com/2MeterScale/pixel-motion) `1dabcfe`, MIT. Nine short skills for pixel art, and the best rules on posing we have met. What we use: every key states its line, one limb clear of the body, and how it differs from the pose before; no two sides alike; the drawing before a blow is held 100 ms or more, the blow 33 to 67, and the longest hold comes after; hips move first, the head last; four different hold lengths at least.
- **Used:** `character-animation/references/principles.md`, already here: a readable outline, one line through the body, no twinning. [Three-Point Landing](https://tvtropes.org/pmwiki/pmwiki.php/Main/ThreePointLanding) on TV Tropes, seen only as a search summary: one hand down, feet wide, the other arm out and up.
- **Read later:** a teaching sheet on the [golden pose](https://wendywang.myblog.arts.ac.uk/files/2025/10/Week-1-Golden-Pose.pdf) (clear as an outline; an S or C through the body; beware of twins, both arms or legs doing the same; the last test is a pose that works from all sides) and AnimSchool on the [line of action](https://blog.animschool.edu/tag/line-of-action/) (find the force and its direction first, then the pose; energy is a change of shape; push past the reference).
- [Twelve principles of animation in games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) and [idle animation](https://www.gamesradar.com/deceptively-complex-art-doing-nothing-standing-around/): drag, and rare habits.
- [claude-3d-character-skill](https://github.com/droppedoutofcontext/claude-3d-character-skill) `0de56d1`, MIT, in Russian. Skimmed. One maker, one reviewer who sees only pictures and answers in numbers.
- [Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html), CC0: bodies that fit the movement library. Looked at, not used.
- **Pages that turn machines away,** even when allowed: Animation Mentor, Adobe on dynamic poses. The University of Washington page on posing no longer gives the document.
- **Turned us away:** gamedesignskills.com, dglatour.blogspot, the Lancashire university library.

### Hands

- **What solved it: our own `library/motion`** (Universal Animation Library by Quaternius, CC0). Real finger poses in every clip. See `hero/hands.json`.
- **[google/xrblocks](https://github.com/google/xrblocks)** `0248b1f`, Apache-2.0. Open `src/simulator/handPoses/`: joint angles for a relaxed hand, a fist, pinching and more, and the limits of every finger joint. We compared our angles with it and copied no code. Needed again for any hero with fingers.
- Seen in searches, not opened: [handy.js](https://github.com/stewdio/handy.js) (over 100 hand poses, no longer looked after) and [handy-work](https://www.npmjs.com/package/handy-work) (relax, fist, flat, point). They recognise real hands in a headset.
- Could not be reached: Neff and Seidel on the relaxed hand in animation (cs.ucdavis.edu).
- Found in the second search, not opened: [hand-posing](https://github.com/SanjoSolutions/hand-posing) (GPL, lays a hand on a surface, needs Blender's Rigify), [fp_hand_studio](https://github.com/VioleGracex/fp_hand_studio) (20 poses, first-person hands), [WebXR input profiles](https://github.com/immersive-web/webxr-input-profiles) (MIT hand models). GripKit costs money.

## Recorded movement

Everything used here fits the skeleton we already have.

- **Used: [Carnegie Mellon recordings as GLB](https://huggingface.co/datasets/codepawl/cmu-mocap-glb)**, free also in products, credit required. The skeleton is the one we already use. `library/motion/recordings.py` cuts blows out of it. It has boxing, kicks, flips, a running leap (`49_05`, now his jump at speed).
- **Used: [parkour recordings](https://huggingface.co/datasets/codepawl/parkour-mocap-glb)**, Apache-2.0, credit required, the same skeleton again. 98 clips: vaults over low, high and wide boxes, dives, flips, a run up a wall into a backflip. We cut its best (`PARK` in `library/motion/recordings.py`, written to `parkour.json`). Its `metadata.jsonl` gives the second each hand and foot touches something, which is what you line up with the edge. Fingers are not recorded.
- **Used: [the original of those](https://huggingface.co/datasets/YaojieShen/hhtools_parkour_mocap)**, Apache-2.0: 143 clips, 45 of them not in the repack: a kick at the moon (143), a kip-up into a back flip (149), ten long runs over several things (129 to 142), slopes. The files are pickles, which can carry code: `parc()` in `recordings.py` reads only numbers and refuses the rest. Names starting `parc:`. Used: `moon`, `pass`. Tried by eye and left: the running vaults `box-vault-mid-019` and `-023`, mostly a stride. Nobody recorded a climb from hanging hands.
- **Also used from there:** karate forms and kicks (subject 135: `bassai`, `mawashigeri`, `yokogeri`), boxing (`15_13`) for the guard, and getting up (`140_08`). Trained people hold a pose at the end of a kick, which is why these are the best poses in the game. `90_14` is his handspring over boxes. Still unused and good: `empi`, `heian`, a flip (`87_03`).
- **Good and still unused:** `box-vault-high-122` and `-119` (wide boxes), `round-off-back-flip-149`, `box-vault-mid-023` and `box-vault-low-011` (running strides); from Carnegie Mellon `88_05` cartwheel into backflip, `127_23` and `128_10` dive roll and run on. Climbing and hanging (`01_09`, `01_12`) are too slow for this game. Tried and left: `trapezoid-vault-high-b-110`, a roll across a box (his calf goes through his chest), and `85_01`, a twisting leap (ends on his hands).
- **Used:** the Carnegie Mellon set holds pairs recorded together. `20_10` and `21_10` are the throw (`PAIR` in `library/motion/recordings.py`). Not used yet: `18_04`/`19_04` one pulls the other, `18_05`/`19_05` by the elbow, `22_12`/`23_12` a stumble.

**To see it in the game**

- **`painting/hits.cjs`** films a blow picture by picture. `COUNTER=1` meets them in their attack, `PARRY=1` lets Umbra block, `WALL=1` puts a wall behind them.
- **`painting/moves.cjs PORT PREFIX vault|top|off|run|dive|dash|roof|spring`** films him getting over things from the side. **`painting/roam.cjs PORT`** lets somebody run about at random without pictures, counts the moves and finds walls he ends up inside.
- **`painting/scene-cost.cjs PORT`** says how much heavier the takeover is than normal play.
- **`painting/moments.cjs PORT PREFIX surge|end|leave|cape`** takes pictures of the big moments from close by and from the game's own camera, in under a minute. `THROW=1` before `painting/hits.cjs` makes the first chain end in a throw.

**Not used**

- **Looked at for fights, not used:** [Kyokushin karate recordings](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7813879/) (the page is blocked in this environment). Searching GitHub for fighting in the browser gave nothing useful.
- **Looked at, not used:** [RTK's BJJ lesson](https://huggingface.co/datasets/rtk-training/bjj-delariva-lesson006-commercial) costs money; [Motifect's martial arts pack](https://motifect.itch.io/motifect-martial-arts-motion-pack) is single people, licence unclear; [InterAct](https://arxiv.org/pdf/2509.05747) is daily life, not fighting; [MAAIP](https://arxiv.org/pdf/2311.02502) has no public download of its boxing.
- **Used: [ACCAD Open Motion Project](https://accad.osu.edu/research/motion-lab/mocap-system-and-data)** (Ohio State University), CC BY 3.0, credit required. One trained fighter, cleaner kicks than anything else free. `recordings.py` fetches it (names starting `osu:`) and `fit()` puts it on our skeleton. Used: push kick, axe kick, spinning back kick, wheel kick, round kick, double kick, reverse crescent, backfist, uppercut, duck. Not used yet: reverse crescent (G19), double kick, backfist, duck and dodge, taunts (D11, D12), rising from a crouch (D13), a victory lunge.
- **Searched for a better body and more movement (26 December 2026), nothing to add:** no free anatomical figure better than MakeHuman, which ours is made from. Tuffles' free fight pack sits on mediafire, which we cannot reach. Hugging Face has no other climbing or fight sets.
- **Searched again for fights, throws and parkour (December 2026): the two sets above and ACCAD are still the best free ones.** Browse them as pictures with `library/motion/look.py`. New from them: straight, body, sweep, whirl, being felled, a dash vault, a cartwheel. Seen and left: [codepawl/rocketbox-motions-glb](https://huggingface.co/datasets/codepawl/rocketbox-motions-glb) (MIT, everyday gestures, no fights), YaojieShen/hhtools_parkour_mocap (not checked), SFU and Bandai (nothing we lack). Not reachable from the cloud session: ACCAD Open Motion at accad.osu.edu (CC BY 3.0, martial arts), haleytuffles.com (has a two-person throw). No free set of two-person takedowns was found; ours is two separate recordings timed together.
- **Recordings, not used:** [Rokoko's 15 free superhero moves](https://rokoko.com/resources/rokoko-mocap-15-free-superhero-animations), licence not clear; [RancidMilk's library](https://rancidmilk.itch.io/free-character-animations) from the CMU recordings, free to use and change but not to sell as animations; other landings cost money.
- **Not tried: [Kimodo](https://huggingface.co/spaces/hugging-apps/kimodo-motion)** by NVIDIA, a move from a written sentence. The owner's Hugging Face connection has Spaces switched off (`gradio=none`). Only they can change that.
- **Searched a fifth time the same day, for two people fighting and for bodies that react:** none was found then; **that was wrong, Harmony4D has it, see "Many fighters with styles of their own"**. The Kyokushin set is free (CC0) but has only kicks and punches we already have. Reactions are done with springs over the recorded pose, as in the Unreal kits; no free part for three.js, so ours is `painting/alive.js`.
- **Searched a fourth time (26 December 2026), nothing better and free:** [KinemIQ](https://kinemiq.app/free-motion-capture-data/) only repacks ACCAD and 100STYLE. The SFU and NUS sets have parkour but forbid commercial use. `bones-studio/seed` on Hugging Face (142,000 moves) and the eyesjapan set need an account to accept terms: the owner would have to do that. No ready part for better joints in three.js.
- **Do not use, wrong licence:** Bandai Namco and LAFAN1 (not for products), SFU (research only), HY-Motion (excludes the EU, UK and Korea). Bones SEED asks for contact details.
- [three-procedural-locomotion](https://github.com/PabloMesquida/three-procedural-locomotion) (MIT): a person who walks, runs, turns, climbs stairs and balances on ledges with no recorded animation. For a hero on foot. Young and still changing, so pin a version. Only its description was read.
- [nara-motion](https://github.com/Mateus-Az/nara-motion) (Apache-2.0): a character who picks from 314 recorded takes by where you want to go, with feet that stay planted. Flat ground only, so not for Vesper's roofs. Strong for a new game on foot. Check its notice about the recordings first. Description read.

## Many fighters with styles of their own (searched 26 December 2026, for `fighters/`)

- **[Pro-level AI for Blade & Soul](https://arxiv.org/pdf/1904.03821)**, NCSOFT, parts read. The nearest to what we make: a commercial fighting game, three styles by paying for different behaviour, trained against each other, 62% of matches won against professionals. **Take from it:** opponents come from a shared pool of recent and *older* selves of every style, not only the newest. Ours plays only its newest self.
- **[Regret matching over match-ups](https://arxiv.org/pdf/2401.12557)**, parts read: one brain for 13 characters. An average can look good while single pairs stay hopeless, so practise the bad pairs more. **Take from it:** choose training pairs by how uneven they are.
- **[pyribs](https://github.com/icaros-usc/pyribs)**, MIT, top of its page only: breeds many different good answers and not one best. For evolving styles without all of them turning into the same fighter. [Generational Adversarial MAP-Elites](https://arxiv.org/pdf/2505.06617) does it for two sides; summary only.
- [Sirlin on Fantasy Strike](https://sirlin.net/posts/game-balance-and-fantasy-strike), summary only: uneven pairs, 7 to 3 or 8 to 2, are normal in finished fighting games.
- **Recordings, licences seen at the source, not used yet:** [Kyokushin karate](https://springernature.figshare.com/collections/Optical_motion_captured_dataset_of_selected_techniques_in_beginner_and_advanced_Kyokushin_karate_athletes/4981073), **CC0**, 37 people from beginner to master, punch, front kick, round kick and spinning kick, into the air, a shield and an opponent; 9.9 GB, or 140 MB for one athlete. [UMONS-TAICHI](https://zenodo.org/records/2784581), **not for products**: its page says CC BY 4.0, the licence inside its files and on GitHub says non-commercial (open the files before trusting a page), about 2200 tai chi recordings of 12 people in 13 techniques; 2.7 GB for the cut ones. Both come as C3D files. One karate athlete's file was opened: 200 pictures a second, and beside the dots it holds the bones already worked out (Vicon names such as `LFEP`, `LFEA`), so it should fit our skeleton without solving. Tai chi not opened. zenodo.org and figshare are open since 26 December 2026.
- **Two people at once: [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D)**, marked **MIT** on its page and in its repository; 24 people wrestling, sword fighting, in MMA and karate, 208 takes in the paper. Opened, drawn and looked right: grabs, ducking under, holds; the shin keeps its length within 1.5 to 2.5%. It is 350 GB of photos with a few MB of movement inside, so take only that: `moves/two.py`, 12 seconds for 741 pictures. Weak: 17 points per body, no hands or feet, no sword; the picture rate is not stated in what we read. Use its 3D points, not its SMPL files: that body model has terms of its own.
- **More that is free in products (CC BY 4.0, credit), not opened:** [Kinder-Gator 2.0](https://zenodo.org/records/4079507), adults *and children* doing the same moves, punches and kicks among them, ready as BVH and FBX. [Environment-aware Motion Matching](https://zenodo.org/records/17220516), 53 MB, one person moving, with some boxing and weapon stances.
- **Worth asking for:** [HKMALA-Motion](https://huggingface.co/datasets/aLongZJU/HKMALA-Motion), real recordings of 22 Chinese styles by name (Hung Kuen, Ving Tsun, Pakmei, Praying Mantis, Eagle Claw, Bagua...). The best match to our idea anywhere, but for research only; its page says selling needs separate permission. The recordings come from the International Guoshu Association. Do not use it before a yes in writing.
- **Look here first for any movement:** [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets), 45 sets measured, with licence, faults and moving previews. It shows the hole we fill: fights are 0.6% of all of it. Not for products, by its table: InterHuman, LAFAN1, AMASS, Bandai Namco, PerMo, BONES-SEED, MotionMillion. AnimationGPT's fight moves: jittery and the source is unclear.
- **Recordings, careful:** [KungfuAthlete](https://github.com/NPCLEI/KungFuAthleteBot), 848 kung fu clips worked out from athletes' training videos. Its own pages disagree (MIT on GitHub, Apache-2.0 on Hugging Face), and it was made with GVHMR and a body model that have terms of their own. Not for products until that is settled.
- **Numbers for the cards:** studies count what fighters do in real matches. Women's world boxing finals 2023 ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197034)): exchanges of punches last about 1 to 2.6 seconds on average, with pauses of about 2 to 7 between. So real boxing comes in short bursts. [88 studies of kicks](https://pmc.ncbi.nlm.nih.gov/articles/PMC10974023): summary and one table read. Not used in the cards yet. Read such papers through eutils.ncbi.nlm.nih.gov, which works here.
- **[oice](https://github.com/thehon/oice-public)**, MIT, read with its [diary](https://github.com/thehon/oice-public/blob/HEAD/JOURNEY.md): one person's small network, trained like ours, that beats the 2021 fighting-AI champion in 87 to 91% of games. **Take from it:** (1) who it practises on matters most: a quarter itself, 37% its own past selves, more often those it loses to, 37% fixed opponents of other styles; (2) keep play random enough (entropy 0.02), lower froze it into one habit; (3) it sees late, but its *judge* in training sees the truth; (4) **the hard test: train a fresh attacker only to beat it.** Theirs won 400 of 400 against an agent that had passed everything; (5) good results did not repeat with another seed, so train more than one; (6) their agent could never hold its guard, because of how the buttons worked, not the training: check that every move can really be done.
- **How finished games do it.** [Killer Instinct](https://www.gamedeveloper.com/programming/the-killer-groove-the-shadow-ai-of-killer-instinct): learns *your* style from three matches by finding the most alike moment, and sometimes picks a worse move on purpose so it stays hard to read. Street Fighter 6, summary only: its fighters get worse under pressure, like people. [Style numbers per player](https://arxiv.org/pdf/2502.14998), parts read: 47,864 chess players in one model, each a short row of numbers that can be mixed and pushed. Our card is the same idea, so mixing styles later is a known road.
- **Where it plugs in, tops of pages only:** Unreal [NightSkyEngine](https://github.com/WistfulHopes/NightSkyEngine) (MIT), Godot [Sakuga](https://github.com/NoisyChain/Sakuga-Engine) (MIT) and [Castagne](https://github.com/panthavma/castagne) (own licence). To put moves on other skeletons: [BVH Motion Retargeter](https://github.com/BacteriaJun/BVH-Motion-Retargeter) (MIT, Blender, to Mixamo, UE5). Godot 4 has it built in.
- 48 GitHub searches gave 611 projects; about 30 were opened, the rest judged by their description. No other project offers many fighting styles from one model.

## Fights and enemies

- [Evolving God of War's combat](https://media.gdcvault.com/gdc2019/presentations/Sheth_Mihir_EvolvingCombat.pdf), Mihir Sheth, Santa Monica Studio. Read before making a fight against several enemies with a close camera.
- **[Lethality in Ghost of Tsushima](https://media.gdcvault.com/GDC+2021/GDC21_ghost_lethality_tedf_v2.pdf)**, Ted Fishman, Sucker Punch, the studio behind Infamous. All of its slides read. Never make enemies tougher to make a game harder. Keep the number of blows the same at every difficulty, and change timing, aggression and damage. Variety comes from how enemies defend, and from a move that answers each defence. A duel may break the rule, because it is one.
- [How Demon Slayer draws a fight](https://jbsiraudin.github.io/blog/demon-slayer-visual-grammar). The blow is one frame; what comes before and after is held long. Used in `skyline/finale.js`.
- **[Jason de Heras on combat animation](https://jasondeheras.com)**: readable poses first, the wind-up stores the energy, the victim changes shape at once.
- **[Batman: Arkham Shadow, GDC 2026 slides](https://media.gdcvault.com/gdc2026/Slides/Darcey_Ryan_Punching+Across+the+Room+in+Batman_+Arkham+Shadow.pdf)**: contact about 0.1 s after the lunge begins. He does not walk across the room, he punches across it.
- [Batman: Arkham Shadow](https://media.gdcvault.com/gdc2026/Slides/Darcey_Ryan_Punching+Across+the+Room+in+Batman_+Arkham+Shadow.pdf), GDC 2026, first part read. Turn the player to an attacker they cannot see.
- **[A study of punches](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739747/)**: a cross comes mostly from the elbow, a hook and an uppercut from the turn of the trunk.
- [Three parts of action games: the enemy](https://game-wisdom.com/series/three-components-of-great-action-game-design-enemy), Josh Bycer. Four kinds: many weak, few with a trick, one strong, a boss. Never an enemy that can be beaten in only one way, or one that takes a power away from the player. Harder means new behaviour, not more health.
- [Platinum's guide to action games](https://www.gamedeveloper.com/design/platinum-games-guide-to-action-game-design): constant excitement goes numb.
- [Enemy design in Death of a Wish](https://www.gamedeveloper.com/design/enemy-design-in-death-of-a-wish): enemies as questions.
- [An ex-God of War developer](https://www.4gamer.net/games/991/G999104/20260314002/): try double or triple, not ten per cent.
- [Enemy attacks and telegraphing](https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing), [consequences in Unsighted](https://www.gamedeveloper.com/design/exploring-meaningful-consequences-unsighted).
- **Lead, not a source.** Fights and movement: [enemies with distinct functions](https://gamasutra.com/design/designing-enemies-with-distinct-functions), [making combat suck less](https://gamedeveloper.com/design/making-combat-suck-less), [the art of the platformer](https://www.gamedeveloper.com/design/the-art-of-the-platformer), [why Spider-Man's swing works](https://www.theringer.com/2018/09/24/video-games/marvels-spider-man-swing-success)
- **[Swing City](https://github.com/gubs1888/swing-city)** `4592427`, MIT. Its swing and lens files read. Open `src/traversal.js` if a game ever needs a rope swing: it keeps the speed when the rope catches, and prefers anchors ahead that do not drag the player into the ground. Vesper glides, so nothing was taken.

## Moving fast, and the camera

- [Building traversal in Marvel's Spider-Man](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf), Doug Sheahan, Insomniac. The best single thing to read before making anything that moves fast. Used in `skyline/game.js`, `clears`.
- [Juicing your cameras](https://media.gdcvault.com/gdc2016/Presentations/Eiserloh_Squirrel_JuicingYourCameras.pdf), Squirrel Eiserloh.
- [Common third-person camera problems](https://gamedeveloper.com/design/third-person-camera-view-in-games---a-record-of-the-most-common-problems-in-modern-games-solutions-taken-from-new-and-retro-games).
- [Marvel's Spider-Man design analysis](https://gamedeveloper.com/design/marvel-s-spider-man-design-analysis) and [its director on the movement](https://gamedeveloper.com/design/making-insomniac-s-i-spider-man-i-do-what-a-spider-can): hitting a wall becomes a wall run, and good timing is rewarded. Both read.
- [Spider-Man 2 and fast travel](https://gamerant.com/marvels-spider-man-2-fast-travel-almost-cut-development/). They nearly cut it because players might skip the city. If people want to skip the way there, mend the way there.
- [Insomniac's talk on rebuilding the Spider-Man 2 loop](https://www.gdcvault.com/play/1034218/): only its summary is open. They guide players by controlling and holding back information.
- [Cities for high speed, Sunset Overdrive](https://gamedeveloper.com/design/video-designing-cities-for-high-speed-traversal-in-i-sunset-overdrive-i-), [how Infamous tricks an open world](https://www.gamedeveloper.com/game-platforms/gdc-i-infamous-i-open-world-trickery), [the particles of Second Son](https://www.gamedeveloper.com/programming/-i-infamous-second-son-i-particle-system-explained-at-gdc-2014).
- [TPP-Orbit-Camera-Controller](https://github.com/SahilK-027/TPP-Orbit-Camera-Controller) `182094f`, MIT: a clean basic camera behind a hero. Vesper's already does more.
- [godot-3d-player-controller-v2](https://github.com/kirbycope/godot-3d-player-controller-v2) `1339336`: its own author has retired it for a newer one. For Godot only. It carries Mixamo recordings, which may not be passed on as files. Nothing taken.

## Worlds, cities and crowds

- [three-vat](https://github.com/MikeFernandez-Pro/three-vat) `185937b`, MIT: bakes recorded moves into a texture so hundreds of people cost a handful of drawing calls. Needs three.js 0.186 or newer, and ours is 0.180. We used the idea in `walkers.js`. **Take the library itself when a new game needs a crowd with recorded motion.**
- [yuka](https://github.com/Mugen87/yuka) `1059130`, MIT: chasing, fleeing, dodging and path-finding. Too much for passers-by. **Take it when enemies have to find their way.**
- `library/threejs-ops/references/actors-and-steering.md` was here all along and was enough for the crowd. Read the library before searching.
- [Hidden design decisions behind believable open-world cities](https://80.lv/articles/hidden-design-decisions-behind-believable-open-world-cities) and [the history and theory of sandbox play](https://gamedeveloper.com/design/the-history-and-theory-of-sandbox-gameplay): distinct places, and a world that answers whatever you try.
- [On the oatmeal problem](https://ar5iv.labs.arxiv.org/html/2305.02131): a generator can make endless differences that nobody notices.
- [city-tour](https://github.com/jstrait/city-tour) (MIT): a generated city in Three.js. Read, not used.
- [Storylets](https://emshort.blog/2019/11/29/storylets-you-want-them/): small pieces of story unlocked by what has happened. Seen only as a search summary. The arrival lines in `skyline/places.js` follow the idea.
- [open-world-car-game](https://github.com/blessedwanderrer-pixel/open-world-car-game) (MIT): only its description was read.
- [Prototype's open world](https://gamedeveloper.com/game-platforms/q-a-creating-intrigue-in-i-prototype-i-s-open-worlds), [how Sunset Overdrive was built](https://gamedeveloper.com/design/how-insomniac-squeezed-last-gen-tech-to-build-the-open-world-i-sunset-overdrive-i-) and [Dying Light 2's navigation](https://www.gamedeveloper.com/design/here-s-why-dying-light-2-s-open-world-is-hypnotic-to-navigate). All read: events the player may ignore, simple jobs in open places, and hand-made spots inside a generated city.
- [Building Watch Dogs 2's places](https://80.lv/articles/building-urban-playgrounds-for-video-games). Every prop must have a use in play or in the picture.
- [Places in The Outer Worlds 2](https://media.gdcvault.com/gdc2026/Slides/Qiao_Dan_Designing+POIs+(Points+of+Interest)+for++%E2%80%98The+Outer+Worlds+2%E2%80%99.pdf), Dan Qiao, GDC 2026. Plan each place by who, what and where; show the prize before it can be reached.
- [Rewarding exploration](https://media.gdcvault.com/gdc2019/presentations/Miller_Leah_Rewarding_Exploration_With.pdf), Leah Miller. If it looks interesting, something must be there.
- [Bowls of oatmeal](https://emshort.blog/2016/09/21/bowls-of-oatmeal-and-text-generation/), Emily Short. Ten thousand bowls can all be different and nobody cares. A generated thing matters only when it is tied to what the player does or did. So: not more variety, but variety that remembers.
- [SynthCity](https://discourse.threejs.org/t/synthcity-an-infinite-procedural-cyberpunk-city/59887), an endless city in Three.js; the thread leads to its code. Only the thread was read.

## Story, and people who talk

- [AI-driven dynamic dialog](https://cdn.fastly.steamstatic.com/apps/valve/2012/GDC2012_Ruskin_Elan_DynamicDialog.pdf), Elan Ruskin, Valve, 2012. The best find of this round. Read it before writing a single line for a character. Used in `skyline/talk.js`.
- [Emily Short's notes on that talk](https://emshort.blog/2012/03/16/gdc-2012-talk-on-dynamic-dialogue/) and [Anna Kipnis of Double Fine](https://www.gamedeveloper.com/audio/q-a-double-fine-s-anna-kipnis-digs-into-the-mechanics-of-good-dialog): a repeated line breaks the spell faster than a missing one.
- [storylet-framework](https://github.com/wildwinter/storylet-framework) `9b51755` and [Storylet Studio](https://github.com/storylet-studio/storylets), both MIT. The same idea as a full library with an editor. Not stored: our version is about 15 lines. Take one of these if a game has many hundreds of lines or a second writer.
- **[The first thirty minutes of Miles Morales](https://www.gamedeveloper.com/design/here-s-a-deep-dive-on-the-first-30-minutes-of-i-marvel-s-spider-man-miles-morales-i-)**, most of it read. Neighbours are "friends you haven't met yet", not people who complain. When testers liked a side toy more than the main move, they cut the toy down. If the hero jokes, nobody believes the danger.
- [Infamous 2's director on temptation](https://www.gamedeveloper.com/business/welcome-to-new-marais-thinking-change-in-i-infamous-2-i-): good and bad must both be alluring. This exposed Vesper's biggest flaw.
- [Night in the Woods](https://www.gamedeveloper.com/business/road-to-the-igf-infinite-fall-s-i-night-in-the-woods-i-): characters with lives that have nothing to do with the player.
- Read: [the shadow self in games](https://gamedeveloper.com/design/the-role-of-the-shadow-self-in-games) and [Apple on the first minutes](https://developer.apple.com/app-store/onboarding-for-games/). Search summaries only at the time, opened later and listed on this page: [3D GameDev Arena](https://arxiv.org/html/2611.24073), [eleven games built with agents](https://nativefirst.ai/blog/agent-built-games-2026/), [the Nemesis talk](https://www.gdcvault.com/play/1025150/Helping-Players-Hate-(or-Love)).

## Design, and what makes a game stand out

- [opengamehq/all-in-one](https://github.com/opengamehq/all-in-one) (Apache-2.0): 45 skills written while making real browser games. The best find of every search so far. Eight are stored in `library/highest-bar/`. Quality bar and depth were mostly read, the rest by their rules only.
- [Crackdown's level design](https://blogofarcanesecrets.wordpress.com/2019/03/16/crackdowns-sublimely-subtle-level-design/). Read before deciding how a hero grows.
- **[Hidden help](https://www.gamedeveloper.com/design/behind-the-curtain-uncovering-secret-hidden-game-mechanics)**, half read. In BioShock and Assassin's Creed an enemy's first shot can miss on purpose. In others the last bit of health is worth more than it looks. A chase can wait for the player.
- [Chicory](https://www.gamedeveloper.com/game-platforms/bringing-out-players-creativity-in-the-wondrous-i-chicory-a-colorful-tale-i-): "If the player has to be creative to make progress in the game, then the creativity is no fun anymore."
- [the five best of 945 AI-made browser games](https://gamesbyai.win/blog/vibe-jam-2026-top-five/) and [what two years of such contests show](https://vbgnt.com/blog/can-you-vibe-code-a-game/), both read through a helper that reports on pages. Four of the five are played together online, four run on phones, and each is a familiar activity with one twist. The winner makes speed itself risky. [How Spider-Man paces its city](https://gamedeveloper.com/design/caught-in-a-web-the-sticky-progression-design-of-marvel-s-spider-man), one blogger's reading: districts turn a big goal into small ones, and progress gathers before you choose to chase it.
- [Two years of games made with AI](https://vbgnt.com/blog/can-you-vibe-code-a-game/), read. 945 games entered the 2026 contest. The winners are "mostly one idea done well". The page also sells a tool.
- [The top five of Vibe Jam 2026](https://gamesbyai.win/blog/vibe-jam-2026-top-five/): one idea, done well.
- [What makes a high-quality browser game](https://poki.com/blog/what-makes-high-quality-browser-game) and [building web games in 2026](https://poki.com/blog/building-web-browser-games-2026), by a site with a very large audience. Read through their main points: each extra megabyte loses a couple of players in a hundred, text tutorials fail, phones are held upright, and the first ten seconds should show the wildest powers. One game went from 40 MB to 6 MB, and loading from 29.5 to 3.7 seconds.
- [Rebuilding NieR's systems in a browser](https://github.com/iniGlowee/rebuilding-nier-browser) (MIT): an account, not code. Half read. A weapon that aims itself while you move is worth remembering.
- [Trystero](https://dev.to/bandinopla/effortless-serverless-multiplayer-in-threejs-with-trystero-3551) (MIT): players see each other without a server of our own, free. It cannot remember anyone who has left.
- [game-design-agent-skills](https://github.com/qiuaoru-coder/game-design-agent-skills) `29e8c75`, MIT: write down beforehand what result would prove the idea wrong.
- [game-design-skills](https://github.com/Wilson520403/game-design-skills) `f7dfc00`, MIT, partly in Chinese: arenas with a safe lookout first and two or three ways in; guiding the eye with light.
- [experience-engine-skill](https://github.com/Justin-sky/experience-engine-skill) `9bf1a6a`, MIT: checklists drawn from the book *Designing Games*. Linked, not copied, because the book belongs to its author.
- [awesome-game-design](https://github.com/Roobyx/awesome-game-design) `bbb0a4f`, CC BY 4.0: the best list of free reading, with over a hundred postmortems.
- [systemic-game-design-skill](https://github.com/pauloperrotta/systemic-game-design-skill) (MIT): long notes on one textbook. For games built from systems, such as an economy or an ecology. Two chapters read. Not stored, because it follows the book closely.
- [indie-game-design](https://github.com/rhino-ty/indie-game-design) (MIT): short presets by genre. Only listed. [fourgames/resources](https://github.com/fourgames/resources) (MIT): a list of free tools for pictures and sound. Skimmed.
- [game-design-skills-bundle](https://github.com/Stanestane/game-design-skills-bundle): about a hundred design checks, **non-commercial licence**, so nothing was taken. Only listed.
- [GameDesignOS](https://github.com/DY-2026/gamedesignos) `ada4bf9` (MIT): mostly paperwork for teams, much of it in Chinese. Not stored. Its useful rule: when a game feels flat, change one thing at a time, and first make it easier to understand before adding more.
- [indie-game-outcomes](https://github.com/theronjames-dev/indie-game-outcomes) `1917a7b` (MIT): how to judge a prototype. Not stored. Its useful rule: write down what you expect the owner to notice, in a separate file, before they play. Then compare.
- [The Gamer's Brain](https://media.gdcvault.com/gdc2016/Presentations/Hodent_Celia_TheGamersBrain.pdf), Celia Hodent, Epic. Skimmed. The slides say little without the talk.
- Looked for a project like ours on 24 December 2026: a handbook, a finished comic hero game and its parts together. Not found. [SpiderVerse](https://github.com/kutluhangil/SpiderVerse) is listed and not opened.

## Making games with AI

- [How one designer builds games with Claude Code](https://froessell.substack.com/p/how-i-build-games-with-claude-code): show a clip of what feels great, ask what is missing, add one thing, play.
- [AI was my engineering team, not my designer](https://aigamechangers.substack.com/p/ai-was-my-engineering-team-not-my): a person tunes the feel.
- [The $25,000 winner](https://leocoout.medium.com/how-i-made-25k-in-15-days-with-a-game-built-entirely-by-claude-code-94b3b817f0ce): have Claude build editors for you.
- [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices): let it see its own work.
- [A failed 40-hour metroidvania](https://forum.godotengine.org/t/post-mortem-of-my-failed-attempt-to-vibe-code-a-metroidvania-game/137567): stay small.
- [Claude Code's current best practices](https://code.claude.com/docs/en/best-practices): give it a check that passes or fails, and ask for evidence. Mostly read.
- [Tools behind the contest winner](https://gamedevaihub.com/claude-code-game-development/) and [their cost](https://gamesbuiltwithai.com/blog/how-to-make-a-game-with-ai).
- **Lead, not a source.** Making games with AI: [lessons from four shipped browser games](https://community.deeplearning.ai/t/lessons-from-shipping-4-production-webgl2-html5-browser-games-with-heavy-claude-ai-assistance/896779), [five things](https://ashexplained.com/claude-code-game-5-things/), [can you vibe code a game?](https://vbgnt.com/blog/can-you-vibe-code-a-game/)
- [Eleven games built with agents](https://nativefirst.ai/blog/agent-built-games-2026/). Where the makers published how they worked, people kept three jobs: what the player should feel, how it looks, whether it is fun.
- [3D GameDev Arena](https://arxiv.org/html/2611.24073), opening read. 108 games built from nothing; code that passes its tests does not decide which game people prefer.
- [Recursive Game Creator](https://arxiv.org/abs/2610.08621), only the summary. A designer, a builder, a player and a reviewer take turns, and a new version is kept only when it is better than the last. "Program correctness does not ensure an enjoyable experience." That is our own way of working, measured.
- [gamedev-skillset](https://github.com/wharton-generative-ai-labs/gamedev-skillset) (MIT): its `docs/GAME-LESSONS.md` is an honest account of thirteen AI-made games. Read in full.

## Sound and music

- [plinkfx](https://github.com/maximilianfeix/plinkfx): 303 sound effects written as code, CC0, with a player of about 3 kB. `npm i plinkfx`. It also stops thirty coins from sounding at once. The quickest free start for sound in a new game. Not used yet, and not heard.
- [ZzFX](https://github.com/KilledByAPixel/ZzFX) `7e0cd48`, MIT: a whole sound maker in under 1 KB. Vesper's sounds are already made in code, so it was not added. **Take it first for a new small game.**
- [sfx-skill](https://github.com/owoevan-dev/sfx-skill) `c28bc08` (MIT): stored in `library/sound-effects/`. Builds each effect from parts, checks loudness, and makes one page where the owner listens and comments. Its commands have not been run here yet.
- [music-skill](https://github.com/owoevan-dev/music-skill) `a1ac2f3` (MIT, three files GPL): writes and plays whole pieces on sampled instruments. Its introduction was read. Large downloads, so fetch it only when a game needs new music.
- [la-sfx-skill](https://github.com/latentastronaut/la-sfx-skill) `e62c3e9`, MIT. Its `mistakes.md` comes from a person hearing 715 made sounds and keeping 392. No echo outdoors; never make human voices.
- [Music in changeable sections](https://www.gamedeveloper.com/audio/horizontal-resequencing-and-dynamic-transitions-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-), Winifred Phillips: music for exploring should ebb, even into silence.
- [bytecode-soundtrack](https://github.com/Bytecode-Studio/bytecode-soundtrack) `3254bad`, MIT: its advice shaped the music of `earlier/city/`. A request to use its code was refused, so we took none.
- [claude-gamedev-skills](https://github.com/cjdum/claude-gamedev-skills) `fcf1449`, MIT. The best project of this round: named tests and numbers from shipped games. Read: the picture and sound manuals, most of each, and the chapters on exploring, pacing and camera. In `library/picture-polish/` and `library/game-audio/`.

## Testing and judging

- [Playtesting for ultra small teams](https://media.gdcvault.com/gdc2026/Slides/Cronin_Brian_PlaytestingProcessForUltraSmallTeams.pdf), Brian Cronin, GDC 2026. One person at a time, three is usually enough, change something after each. Ask "What are you feeling now?" Do not defend the game.
- [claude-game-playtest-skills](https://github.com/jrejaud/claude-game-playtest-skills) `90f6cfb`, MIT. The owner plays and talks, and the recording becomes a table: time, how bad, what, proposed fix. It has a KEEP row, so praise protects a thing from being changed. In `library/playtesting/recording-review.md`.
- [novel-to-game](https://github.com/zenstory-ai/novel-to-game) `b5e05dd`, MIT, in Chinese: a blind playtest. Someone who has seen no code or plan plays from the title and scores every hesitation from 0 to 4. Its own tests had passed while new players still got stuck.
- [gstack-game](https://github.com/fagemx/gstack-game) (MIT): `player-experience` walks through a game as one kind of player, second by second. That one was read.
- [web-game-skills](https://github.com/eslamnegm010/web-game-skills) `589f538`, MIT. Its checks for browser games are good. `web-game-trailer` films a game one frame at a time under a false clock, so a slow machine still makes a smooth film. **Take it when a trailer is wanted.**

## Speed, phones and the screen

- **[three-perf](https://github.com/skyeyesec333/three-perf)** `6f29398`, MIT. Both main guides skimmed, its programs not run. How to measure speed honestly, and why something prepared in the middle of play freezes the picture. `skyline/late.mjs` is our own small version of that check.
- [Performance guide from NotBlox](https://github.com/iErcann/NotBlox/blob/main/PERFORMANCE.md): under 200 draw calls, instancing, one light with shadows. Read. Our own trap was different: few calls, far too many triangles.
- [Phones and three.js](https://threejsresources.com/guides/mobile-performance): an iPhone closes a page that uses too much memory, without a warning. Change quality steps rarely.
- [Touch controls](https://simplified.media/guides/mobile-touch-controls), first half read: a control that never hears the finger lift is the usual cause of a hero who keeps running. Vesper already handles this.
- [Three.js advice, a hundred tips](https://www.utsubo.com/blog/threejs-best-practices-100-tips), the phone parts: about 100 drawing calls a frame, and low-precision numbers where they will do. [Browser graphics advice from Mozilla](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices), skimmed.
- [game-ux-ui-skill](https://github.com/SillyToolValley/game-ux-ui-skill) `b13b9cb`, MIT: study one real game's screen closely instead of averaging twelve. In `game-screens/`.
- **Lead, not a source.** Engines: [Pixi performance tips](https://pixijs.com/8.x/guides/concepts/performance-tips), [Phaser](https://docs.phaser.io/)
- Not worth it now: moving to WebGPU. Every hand-written shader in Vesper would have to be written again for no visible gain.
- [openclothsim](https://github.com/ig-shadow-walker/openclothsim) `543e9c4`, Apache 2.0. Cloth for three.js. Listed, not read.

## Large collections of skills

Mostly read in part. The library already covers what they are good at.

- [webgl-game-skills](https://github.com/sanghuynhxuan/webgl-game-skills) `e50a7e2`, MIT, 2 stars: the best find. Makes games from pure code, as we do, and its numbers come with reasons. In `code-only-games/`.
- [web-game-studio](https://github.com/miksmirnoff/web-game-studio) (MIT): eighteen skills for browser games from idea to release, written after a real project. Goals, testing, story, sound, speed and places were read in part. Good rules, heavy process.
- [mixel-desktop](https://github.com/mixel-games/mixel-desktop) `2c2207e`, MIT: read four of its own guides (quality, depth, sound, feel). Used the ninety-second test. Its advice on feel, warnings and music matches what Vesper already does. Many of its other skills are for Godot and other engines.
- [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) `2edd54a`, Apache-2.0: 82 skills, three installed. Worth another look for a different kind of game.
- [claude-code-game-studios](https://github.com/Donchitos/claude-code-game-studios) `abc0de7`, MIT: 49 agents. Too much for one small game.
- Looked at and not stored, because the library already covers them: [open-game-skills](https://github.com/jammyfu/open-game-skills) `cdd133e` (about 170 short rule sheets, few numbers) and [game-dev-craft-skill](https://github.com/07shb7/game-dev-craft-skill) `117c3b5` (a good glossary). Both MIT.
- [godogen](https://github.com/htdt/godogen) `07eaa1d`, [threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) `def2d5b`, [self-learning-skills](https://github.com/kulaxyz/self-learning-skills) `1304fce`, all MIT: skimmed, and the library covers them. [game-forge](https://github.com/efeislekel/game-forge-claude-skill) `881af0b` is partly MIT, partly Apache 2.0, and says it takes its three.js parts from the second. [compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) `6119faf`, MIT, and [guizang-game-skill](https://github.com/op7418/guizang-game-skill) `6001e56`, AGPL: downloaded, not read.
- [agentic-gamedev-toolkit](https://github.com/tchrlton/agentic-gamedev-toolkit) `a95e1fc` and [game-playtesting-skill](https://github.com/DynamicDevices/game-playtesting-skill) `974854c`, both MIT: sound, small, nothing new to us.
- [game-superpowers](https://github.com/mike007jd/game-superpowers) `a1796f6`, MIT, two guides read. Sound and short, nothing new to us. Not stored.
- Seen in search only: `bullish0x/GameStudio`, `AlterLab-IEU/AlterLab_GameForge`. Large sets of agents, like the studio pack we already found too much for one small game.
- **Seen in search, not opened:** `CloudAI-X/threejs-skills`, `linegel/threejs-complete-set-of-skill`, `hsiang086/loopgent`, `SahilK-027/threejs-gamedev-template`, `aldegad/sprite-gen`, `mankidev/codixel`. Plugins: GameGene, MakeGames Studio (needs a Mac), Mojulo 3D Studio, Game UI Design.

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

155 more projects have their own page: [hunt.md](hunt.md). Look there before searching.

Search only for a gap the library does not cover: "three.js Spider-Verse shader comic halftone hatching open source MIT", "Claude Code skill three.js game development SKILL.md github", "free CC0 humanoid animation library GLB parkour", "adaptive game music Web Audio vertical layering stems MIT", "action game enemy variety each enemy asks a different question", "AI coded game looks generic distinctive art style".

A web search limited to `media.gdcvault.com` finds studio slides directly. That is where the studios publish their slides, even when the video page is closed.

Searches for sound libraries, crowds, dialogue and three.js speed found nothing better than what is stored here.
