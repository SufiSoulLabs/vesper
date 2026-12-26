# The fighter project: everything in one place

Read this first in any new chat about fighters or fight moves. It holds the mission, what was decided, where things stand, what is next and every useful link. **Keep it true: when something is done, decided or found, change it here the same day.** How the model works is in [README.md](README.md); fight moves are in [`moves/`](../moves/README.md).

Last changed: 26 December 2026.

## Mission

> A model that game makers can tell which fighter they want, and it fights that way, knowing hundreds of styles, using real recorded moves, and easy to plug into any indie game (API).

Agreed with the owner. For small game makers everywhere, not for one hero. Vesper is one person; this is for thousands of fighters.

1. **Moves:** real recorded fight moves, cut, cleaned, named, ready for any character, so that nobody has to dig through raw recordings.
2. **Fight cards:** one for each style.
3. **The model:** told who the fighter is, it fights that way.
4. **The API:** simple for a game to use.
5. **The player too:** pick a style, press buttons, and every button gives a move that belongs to that style. Asked for by the owner: "so that a gamer can just start fighting in the correct style."

**Not wanted:** newly invented moves; videos; something for one character only.

## Decided by the owner

- **Every style gets a fair chance.** Not rock, paper, scissors. Mixing styles is what changes the odds. "If we don't give every fighting style a fair chance then why even consider it."
- **Later, not now:** mix and match styles; let styles evolve; work out how two styles would fight each other, and why one wins.
- Search widely before building: repositories, best practices, materials.
- Free tools only, unless the owner agrees to a cost. Nothing private in this repository.
- The owner judges 20 finished sample moves before the rest are made.
- Explain in plain, short words, pictures first. Twice the owner could not tell what was being done.

## Where it stands

| Part | State |
|---|---|
| Moves | Begun. Tools find and fetch them; **no move is ready for a game yet** |
| Fight cards | 225 styles, written from general knowledge, not measured from real fighters |
| Model | Works. In three bouts it shows its style clearly: the right one of 217 came first 62% of the time, among the first five 91% |
| Fairness | Fair on average (93% of styles win 40 to 60%), **not pair by pair**: between 13 and 22% of pairs are hopeless for one side, depending on which styles are drawn. Being trained |
| Style's own moves | **Only partly.** Each style has three favourite blows out of 22 shared ones. A Muay Thai kick and a karate kick are the same recording. No stance, walk or guard of its own, and no elbows or knees |
| API | A first version works, in the page (`fighter.js`) and over the web (`serve.mjs`, no password yet) |
| Test page | "Tell me a fighter", private, among the owner's Claude pages |

## To do, in this order

1. [ ] **Unfair pairs.** Train with the edges on, against older selves, with rematches of lopsided fights (running). Good and bad days help too: with a strength that differs by a quarter from bout to bout, hopeless pairs fell from 22 to 10%.
2. [ ] **Hard test:** train a fresh attacker only to beat our model, and see how badly it loses.
3. [ ] Update the exam table and the test page with the new model.
4. [ ] **20 sample moves to judge.** Better names first (a roundhouse is called a front kick), then cleaning. The karate set is the cleanest.
5. [ ] **A move set for every style**, for the model and for a player: stance, step, guard, quick blow, heavy blow, low, high, special, answer to a miss, and later throws. Every recording says which style it was really recorded in, and the set says honestly whether a move is *from this style*, *borrowed from a close one* or *missing*. Then a player can choose a style and fight at once.
6. [ ] The rest of the moves, then files for Unity, Unreal, Godot and the web: one standard skeleton, and for each move when it starts, lands and ends.
7. [ ] **Throws and holds** from the two-person recordings, so that judo, sumo and wrestling are real. Then add the wrestling styles.
8. [ ] **Weapons.** The largest job: the sword recordings do not show the sword. Then add the weapon styles.
9. [ ] Check the cards against numbers from real matches, and with people who know the styles.
10. [ ] A person plays against it by hand, and people try the "Who is who?" test. Nobody has yet.
11. [ ] Try it inside a real Unity, Unreal or Godot game.
12. [ ] Password and limits before the web API is offered to anyone.
13. [ ] Later: mix, evolve, style against style. Perhaps learn a player's own style from a few matches, as Killer Instinct does.

**Waiting for others:** permission to use the 22 named Chinese styles (HKMALA-Motion). A letter is written; the owner sends it. Nothing may depend on it before a yes in writing.

Missing styles by name: [README.md, *Not there yet*](README.md#not-there-yet).

## Recordings

| Set | What | In a product? |
|---|---|---|
| [Carnegie Mellon](http://mocap.cs.cmu.edu) | 60 fight recordings, in use | Yes. The raw recordings may not be resold |
| [ACCAD, Open Motion Project](https://accad.osu.edu/research/motion-lab/mocap-system-and-data) | Martial arts, in use | Yes, CC BY 3.0, credit |
| [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D) ([code](https://github.com/jyuntins/harmony4d), [paper](https://arxiv.org/pdf/2410.20294)) | **Two people:** wrestling, swords, MMA, karate | Marked MIT. Take the 3D points, not the SMPL files. No hands, feet or swords |
| [Kyokushin karate](https://springernature.figshare.com/collections/Optical_motion_captured_dataset_of_selected_techniques_in_beginner_and_advanced_Kyokushin_karate_athletes/4981073) ([paper](https://www.nature.com/articles/s41597-021-00801-5)) | 37 people, 3,229 kicks and punches, four techniques | Yes, CC0 |
| [UMONS-TAICHI](https://zenodo.org/records/2784581) | 2,200 tai chi recordings, 12 people | Yes, CC BY 4.0, credit |
| [Kinder-Gator 2.0](https://zenodo.org/records/4079507) | Adults and children, same moves, some punches and kicks | Yes, CC BY 4.0, credit |
| [Environment-aware Motion Matching](https://zenodo.org/records/17220516) | One person moving, some boxing and weapon stances | Yes, CC BY 4.0, credit |
| [HKMALA-Motion](https://huggingface.co/datasets/aLongZJU/HKMALA-Motion) ([code](https://github.com/wanglongzju/DirtyMoCap), [paper](https://arxiv.org/pdf/2609.19927)) | 22 named Chinese styles, the best match anywhere | **No**, not without written permission |
| [KungfuAthlete](https://github.com/NPCLEI/KungFuAthleteBot) ([paper](https://arxiv.org/pdf/2602.13656)) | 848 kung fu clips from videos | **No**, its licence is unclear |
| [AnimationGPT](https://github.com/fyyakaxyy/AnimationGPT) | 14,883 game fight moves | **No**, jittery, source unclear |
| InterHuman, Inter-X, LAFAN1, AMASS, Bandai Namco, BONES-SEED, MotionMillion, SFU, NUS, ReMoCap | | **No**: research only, or terms not found |

Look here first for any other movement: [awesome-animation-datasets](https://github.com/Shimingyi/awesome-animation-datasets), 45 sets measured, with licences and moving previews.

## What others already learned

| Source | What we take |
|---|---|
| [oice](https://github.com/thehon/oice-public), MIT, and its [diary](https://github.com/thehon/oice-public/blob/HEAD/JOURNEY.md) | Practise against older selves and other styles; keep play random enough; the judge may see the truth while the fighter sees late; test with a fresh attacker; train more than once, a good result may be luck |
| [Blade & Soul](https://arxiv.org/pdf/1904.03821) | Styles made by paying for different behaviour, trained against each other |
| [Regret over match-ups](https://arxiv.org/pdf/2401.12557) | Averages hide hopeless pairs; practise those more |
| [Killer Instinct's shadows](https://www.gamedeveloper.com/programming/the-killer-groove-the-shadow-ai-of-killer-instinct) | Learning a player's style; a worse move now and then, on purpose |
| [Style numbers for 47,864 chess players](https://arxiv.org/pdf/2502.14998) | A style as a row of numbers can be pushed and mixed |
| [Street Fighter 6](https://automaton-media.com/en/news/street-fighter-6s-cpu-is-designed-to-feel-pressured-just-like-a-human-and-make-input-mistakes/), summary only | Fighters who make mistakes under pressure feel human |
| [Sirlin on balance](https://sirlin.net/posts/game-balance-and-fantasy-strike), summary only | 7 to 3 pairs are normal in finished games |
| [FightLadder](https://arxiv.org/abs/2406.02081), summary only | A benchmark; a fresh attacker beats every method |
| [pyribs](https://github.com/icaros-usc/pyribs), MIT; [GAME](https://arxiv.org/pdf/2505.06617), summary only | Evolving many different good styles, not one winner |
| [GA Character Balancer](https://github.com/M-Gimenes/Simulation), MIT; [game-balance-audit](https://github.com/chugligames/game-balance-audit), MIT; [Game Designer Studio](https://github.com/qiankuanggg-eng/game-designer-studio), MIT | Balancing by simulation; pages read, nothing taken yet |
| [Martial arts for VR sparring](https://arxiv.org/pdf/2611.23825) | Close to our idea in one style, with physics |
| [Boxing finals measured](https://pmc.ncbi.nlm.nih.gov/articles/PMC12197034); [88 studies of kicks](https://pmc.ncbi.nlm.nih.gov/articles/PMC10974023) | Real numbers for the cards |

## Tools for getting it into games

| For | Tool |
|---|---|
| Other skeletons, in Blender | [BVH Motion Retargeter](https://github.com/BacteriaJun/BVH-Motion-Retargeter), MIT, to Mixamo and Unreal 5 |
| Reading BVH in Python | [bvh-python](https://github.com/20tab/bvh-python), MIT |
| Unreal | [NightSkyEngine](https://github.com/WistfulHopes/NightSkyEngine), MIT |
| Godot | [Sakuga Engine](https://github.com/NoisyChain/Sakuga-Engine), MIT; [Castagne](https://github.com/panthavma/castagne), own licence; [animation libraries](https://github.com/catprisbrey/Godot4-OpenAnimationLibraries), no licence; retargeting is built into Godot 4 |
| Choosing the best next pose | Motion matching: [Unity](https://github.com/JLPM22/MotionMatching), [Godot](https://github.com/GuilhermeGSousa/godot-motion-matching), [the original](https://github.com/orangeduck/Motion-Matching), all MIT |

All other projects that came up and touch this work, by name: [repos.md](repos.md). The longer notes: `toolbox.md` in the game-floor handbook, *Many fighters with styles of their own*.

## Mistakes already made

- "Kicks are too strong", said after one pair. Measuring all styles showed the opposite problem: patience and trickery did not pay. **Measure all before explaining.**
- "93% fair", an average that hid the hopeless pairs. **Always check pair by pair too.**
- "No free recordings of two people exist." They do. **Open the good finds, not only the search results.**
- The fighters floated: feet have to be put on the floor for each move.
- The model was balanced with edges it had never practised with.
- One test run said the game and the training agree. Five runs, with the edges on, found a rounding slip at exactly 0.6 seconds. **Test with several seeds, and with everything switched on.**
