# The fighter project: everything in one place

> **Moved on 26 December 2026 to [SufiSoulLabs/fighter-model](https://github.com/SufiSoulLabs/fighter-model).** Work there. This copy is old.

Read this first in any new chat about fighters or fight moves. It holds the mission, what was decided, where things stand, what is next and every useful link. **Keep it true: when something is done, decided or found, change it here the same day.** How the model works is in [README.md](README.md); fight moves are in [`moves/`](../moves/README.md).

Last changed: 26 December 2026.

## Mission

> A model that game makers can tell which fighter they want, and it fights that way, knowing hundreds of styles, using real recorded moves, and easy to plug into any indie game (API).

The owner's own picture of it: a game maker takes our API, links it to their character and says, "he boxes, but he's drunk, impatient and angry, he has a history of guerrilla fighting, and he likes nunchucks". The model puts together the fighting style for him. When two such characters fight, each fights as described, **and the odds are what they are supposed to be: a drunk is less likely to beat a calm one.** Skewed, not impossible: "I'm not saying the drunk can never win. The odds get skewed."

For small game makers everywhere, not for one hero. Vesper is one person; this is for thousands of fighters.

1. **Moves:** real recorded fight moves, cut, cleaned, named, ready for any character, so that nobody has to dig through raw recordings.
2. **Fight cards:** one for each style.
3. **The model:** told who the fighter is, it fights that way.
4. **The API:** simple for a game to use.
5. **The player too:** pick a style, press buttons, and every button gives a move that belongs to that style. Asked for by the owner: "so that a gamer can just start fighting in the correct style."

**Not wanted:** newly invented moves; videos; something for one character only.

## Decided by the owner

- **Every style gets a fair chance; who the person is changes the odds.** Boxing against karate starts even. Drunk against calm does not, nor beginner against master: the odds are skewed, but the weaker one can still win. Mixing styles may change the odds too. Not rock, paper, scissors. "If we don't give every fighting style a fair chance then why even consider it."
- **The master is the test that the model is complete.** One fighter who holds every style and answers each opponent with the right one. "Not because I want the model to be the greatest fighter but because if he is, it means our model is complete." He gets no extra strength, so the fair chance of every style stays: he is ahead only because he knows more, and he can still lose. Winning alone proves nothing, one good trick could do it: he must also win with moves out of many styles, and lose the edge when styles are taken away from him.
- **Hand to hand first, weapons after.** "Leave the weapons for now. Let it come next when hand to hand is mastered." Said again the same day: "I want the model to master all forms of hand to hand contact. Then only next step arrived." Hand to hand is 1,293 of the 1,547 moves in the book. What *mastered* means is in the list below, ring 2.
- **Later, not now:** mix and match styles; let styles evolve; work out how two styles would fight each other, and why one wins.
- **From inside to outside.** "Prioritize what forms first." The to-do list follows that: nothing outer is polished while something inside it is missing.
- Search widely before building: repositories, best practices, materials.
- Free tools only, unless the owner agrees to a cost. Nothing private in this repository.
- The owner judges 20 finished sample moves before the rest are made.
- Explain in plain, short words, pictures first. Twice the owner could not tell what was being done.

## Right now (26 December 2026)

Working on **hand to hand**. Read this first if a chat was cut off.

1. **In training since 26 December, 06:10 UTC:** 47 moves: the 22 first blows, elbow, knee, low kick, five open-hand blows (`chop hammer ridge spear push`), eight throws (`tackle throw lift hip reap shoulder trip snap`), three plain holds (`clinch waist pin`), six chokes and locks (`choke guillotine armbar triangle armlock leglock`), and two new defences: `shin` (stops kicks at the legs) and `sprawl` (stops takedowns that need the hips). In a choke or lock somebody with 18 health or less **gives up**. Until this line is gone, `model.json` on the branch is a **placeholder without fair odds**. The last good one is in commit `95cb2fe`.
2. **After it:** `odds.py`, `pack.py`, then `balance.py`, `check.py` with several seeds, `words-check.mjs`, `serve-check.mjs`, `exam.mjs`; then the page "Tell me a fighter".
3. **A repository of its own** (the owner, 26 December: "Main has something. We'll open a new repo"). The fighter model is **not** merged into Vesper's `main`. It moves to the new repository with `fighters/`, `moves/` and the few files it reads from `library/motion/`, with their licences. Until then it lives on the branch `claude/friendly-goldberg-ca1cbl`.
4. **Then:** the master test without weapons (ring 7). It shows what is still missing.
5. **The way to the master (the owner asked "how long?", 26 December):**
   - *First master:* this training (about 3.3 s a round, 1,000 rounds, done about 07:05 UTC), then odds, checks and `master.py`. The same day.
   - *A master who passes the three checks:* a guess of three to six more rounds of "see what he lacks, add it, train again", about an hour of training each.
   - *A master who holds every hand-to-hand move:* no date. It waits for recordings nobody has given away yet (headbutts, palms, wrist locks), and for people who practise a style to say whether it is right.
6. **Next round, from [science.md](science.md):** headbutt and palm strike into the ring; harm by measured force; a tired man loses less force and more speed; a drunk reacts later. One round kick becomes three (Muay Thai, karate, taekwondo) from measured numbers. Then build the foot sweep and the first wrist lock (shihonage, nikyo, sankyo have recipes).
7. **Still nothing to watch for:** claws, wrist locks (aikido, hapkido, chin na), foot sweeps, suplex backwards. The karate files (Harmony4D 9 to 11) hold many good kicks not yet cut, such as high side kicks.

## Where it stands

| Part | State |
|---|---|
| Moves | Begun. Tools find and fetch them; **no move is ready for a game yet** |
| **Book of styles** | [272 real styles with 1,547 named moves](book/README.md), 97% of the names found on a source page. **696 of the moves can be watched**: 11 by a person of that style (Shotokan, tai chi), 144 the same move by somebody else, 48 the same move **drawn by hand after a teacher, not recorded**, 26 **built by us from research, because nobody recorded them** (headbutt, palm strike), 467 only an example |
| Fight cards | All 272 styles of the book, and 105 characters. Written from general knowledge, not measured. **70 of the styles have no favourite move of their own yet**, most of them weapon styles; they fight with stand-ins and the model says so |
| Model | Before throws and holds: in three bouts the right one of 377 came first 52% of the time, among the first five 80%. To be measured again |
| Describing a character | Works in layers: style, past, nature, condition (`words.js`). Says what it understood and what it cannot show yet, such as nunchucks. A list of words, so unusual sentences are missed |
| Odds | Follow from the condition (`odds.py`). `words-check.mjs` tests them: drunk against calm, champion against rookie, and more |
| Complete? | **No.** Of the 1,547 moves in the book, the ring can do 602 (39%): 8 by a person of that style, 131 the same move by somebody else, 47 the same but drawn by hand, 416 only a close example. `styles.py` counts it every time. 103 styles have three favourites out of their own book, 70 have none yet. Steps and stances are not counted |
| Fairness | Before throws and holds: 85% of the 272 styles win 30 to 70% (`balance.py`), **not fair pair by pair**: about 12% of pairs were hopeless for one side, in a sample of 40 styles. To be measured again |
| Style's own moves | **Only partly.** Each style has three favourites out of 47 shared moves. A Muay Thai kick and a karate kick are the same recording. No stance, walk or guard of its own |
| API | A first version works, in the page (`fighter.js`) and over the web (`serve.mjs`, no password yet) |
| Test page | "Tell me a fighter", private, among the owner's Claude pages |

## To do, from the inside out

Each ring stands on the one inside it. Rings 3 to 5 were built early, on 22 borrowed moves; they work, and have to be fed again once rings 1 and 2 are real.

**1. The body.** What every fighter stands on.
- [ ] One standard skeleton that every recording is put on, and that fits other characters.
- [ ] Stance, step, guard, being hit, falling, getting up.

**2. The techniques.** Real recorded moves, one by one.
- [x] The book of styles: which named moves belong to each style ([`book/`](book/README.md)). Asked for by the owner: "a compilation of all 200+ fighting styles with accurate moves".
- [x] Link every move in the book to a recording: *own*, *same*, *like* or none ([how](book/README.md#the-movements)).
- [ ] Fill the holes, biggest first: holds (83 still empty, mostly wrist and other joint locks), throws (87), hand blows (98: palms, claws, single knuckles), kicks (about 50), headbutts (19), elbows (one of the many kinds is in).
- [ ] Somebody who practises a style reads its page.
- [ ] Better names (a roundhouse is called a front kick), then cleaning.
- [ ] **20 sample moves for the owner to judge.** The karate set is the cleanest.
- [ ] For each move: when it starts, lands and ends.
- [ ] Throws and holds: six from the two-person recordings are in training. Eleven more, drawn by hand (GrappleMap), are in the ring and in training.
- [ ] **Hand to hand is mastered when:** every hand-to-hand move in the book has something to watch or is on a short list with the reason; the ring can do each *family* of them (blows with hand, elbow, knee, foot, head; throws; holds; locks and chokes with giving up; defences); every style uses its own; and the master test of ring 7 passes without weapons.
- [x] Knees, elbows and low kicks, from real sparring (Harmony4D, MMA files 12 to 15).
- [x] Chokes and arm, leg and shoulder locks (GrappleMap); knife-hand, ridge hand, falling arm (G1 Moves); tai chi push and press (Carnegie Mellon 12).
- [x] **Science where there is no recording** ([science.md](science.md)). The owner: "Even if we cannot watch live videos in some stuff, the science applies and we can get closer." The headbutt and the palm strike are built that way, on a recorded body, and marked *built*.
- [ ] Build the same way: foot sweep, wrist locks, claw, suplex backwards. Somebody who knows them has to look at them.
- [ ] **Only after hand to hand is mastered:** weapons. The largest job: the sword recordings do not show the sword, and no free nunchuck recording has been found.

**3. The styles.** Which techniques belong together.
- [x] One list: the book is the list of styles, characters (golem, bully) are a layer of their own.
- [ ] Throws and holds in the ring: rules, drawing and styles are done, training is running.
- [ ] A move set for every style: stance, step, guard, quick, heavy, low, high, special, answer to a miss. Every move marked *from this style*, *borrowed from a close one* or *missing*.
- [ ] Check them against real matches and with people who know the styles.

**4. The person.** Past, nature, condition.
- [x] Layers from plain words, a first version.
- [ ] Understand unusual sentences.
- [ ] Condition must be seen as well as counted: a drunk sways, a tired one drops the hands.

**5. Two people meet.** The odds.
- [x] Odds follow from the condition, a first version.
- [ ] Pairs of styles that are hopeless for one side.
- [ ] Train again on the real move sets. Then the hard test: a fresh attacker trained only to beat our model.

**6. Into a game.**
- [ ] Files for Unity, Unreal, Godot and the web; try it in a real game.
- [ ] A player picks a style and fights in it at once.
- [ ] A person plays against it; people try "Who is who?". Nobody has yet.
- [ ] Password and limits before the web API is offered to anyone.

**7. The master.** The last test, and a guide on the way: whatever he has no answer to shows what is missing.
- [x] A fighter who may change style during the bout, with no extra strength (`master.py`, written 26 December; it runs, but has no result worth telling until the training is done).
- [ ] Pass the three checks: he is ahead of every single style; he used many of them; he gets worse with each family of styles taken away.

**8. Later.** Mix, evolve, style against style and why. Perhaps learn a player's own style from a few matches, as Killer Instinct does.

**Waiting for others:** permission to use the 22 named Chinese styles (HKMALA-Motion). A letter is written; the owner sends it. Nothing may depend on it before a yes in writing.

Missing styles by name: [README.md, *Not there yet*](README.md#not-there-yet).

Styles left out of the book for lack of a source: [book/README.md](book/README.md).

## Recordings

| Set | What | In a product? |
|---|---|---|
| [Carnegie Mellon](http://mocap.cs.cmu.edu) | 60 fight recordings, in use | Yes. The raw recordings may not be resold |
| [ACCAD, Open Motion Project](https://accad.osu.edu/research/motion-lab/mocap-system-and-data) | Martial arts, in use | Yes, CC BY 3.0, credit |
| [Harmony4D](https://huggingface.co/datasets/Jyun-Ting/Harmony4D) ([code](https://github.com/jyuntins/harmony4d), [paper](https://arxiv.org/pdf/2410.20294)) | **Two people:** wrestling in use; MMA (5 files), karate (3), hugging, swords, ballroom | Marked MIT. 20 pictures a second. Take the 3D points, not the SMPL files. No hands, feet or swords |
| [GrappleMap](https://github.com/Eelis/GrappleMap) (commit `032c8f9`; reader `moves/drawn.py`) | **Two people, drawn by hand** after named teachers: 1,485 throws, locks, chokes and escapes, joined like a map, 29 end in a tap. In use | Yes, public domain. Not a recording: the shapes are right, the speed is a guess. No jacket grips |
| [G1 Moves](https://huggingface.co/datasets/exptech/g1-moves) (reader `moves/bvh.py`) | 27 karate recordings by Mike Gassaway. In use | Yes, CC BY 4.0, credit. The fingers never move, the wrist hardly bends |
| Karate forms, Casa Paganini InfoMus (infomus.org/karate) | Bassai Dai and Heian Yondan, 7 people | Said to be CC BY 4.0 in [this paper](https://arxiv.org/pdf/2303.04244). The owner allowed the site on 26 December, but it does not answer (connection dropped); not seen yet |
| [RTK Motion](https://huggingface.co/rtk-training) | Real two-person jiu-jitsu, hands included (kimura, de la riva, side control) | Costs 99 dollars for one recording; a free version is non-commercial. Not bought |
| [judo_throws](https://huggingface.co/datasets/adenhaus/judo_throws), [BJJ positions](https://huggingface.co/datasets/carlosj934/BJJ_Positions_Submissions) | Videos and flat points of judo throws and jiu-jitsu | Marked MIT, but nobody says who filmed them. Not used |
| [KungFu-Fiesta](https://huggingface.co/datasets/MingfuYAN/KungFu-Fiesta) | Two-person kung fu videos out of a game engine | **No**, non-commercial |
| [Kyokushin karate](https://springernature.figshare.com/collections/Optical_motion_captured_dataset_of_selected_techniques_in_beginner_and_advanced_Kyokushin_karate_athletes/4981073) ([paper](https://www.nature.com/articles/s41597-021-00801-5)) | 37 people, 3,229 kicks and punches, four techniques | Yes, CC0 |
| [UMONS-TAICHI](https://zenodo.org/records/2784581) | 2,200 tai chi recordings, 12 people | **No.** Its page says CC BY 4.0, but the licence inside its files and on its GitHub says non-commercial. Ask the makers first |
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

- Each new move needed its own wiring in the net by hand. Now every move has one number, its own pull when it is a favourite (`f` in `train.py`), and `grow.py` carries an old model over to more moves by name. **When a job comes back a third time, build the tool.**
- A training was left to run for moves that were already out of date. **Finish the list of moves first, then train once.**
- "Kicks are too strong", said after one pair. Measuring all styles showed the opposite problem: patience and trickery did not pay. **Measure all before explaining.**
- "93% fair", an average that hid the hopeless pairs. **Always check pair by pair too.**
- "No free recordings of two people exist." They do. **Open the good finds, not only the search results.**
- The fighters floated: feet have to be put on the floor for each move.
- The model was balanced with edges it had never practised with.
- "Fingers are open, so it is a chop." The fingers in those files never move at all. **Check that a measurement can change before believing it.**
- One test run said the game and the training agree. Five runs, with the edges on, found a rounding slip at exactly 0.6 seconds. **Test with several seeds, and with everything switched on.**
- New moves were ignored in training, three times over, because the old ones already worked. **Look at how often each move is used after 100 rounds, not at the end** ([what fixed it](../.claude/skills/game-floor/references/lessons/fights.md)).
