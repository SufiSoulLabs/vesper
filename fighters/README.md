# Fighters

**Mission, to-do list and all links: [PLAN.md](PLAN.md).**

One small model that gives any number of game fighters a style of their own. It decides what a fighter does ten times a second. A **card** says who the fighter is: no new training for a new fighter.

It was trained here, from nothing, by fighting itself. It has seen no film. The reach, height and speed of its 22 blows were measured from recorded people in `library/motion/fights.json`.

## Use it in a game

Copy `fighter.js` and `model.json`. No packages, no internet.

```js
import { load } from './fighter.js'
const school = await load('./model.json')
const marrow = school.card('Old Marrow')                                  // a name gives a fighter, always the same one
const heron  = school.card({ name: 'The Heron', distance: 1, trick: .8, favourites: ['side', 'crescent', 'boot'] })
const bout   = school.bout(marrow, heron, 'any seed')
const events = bout.step()                                                // every 0.1 s: start, feint, hit, blocked, ducked, miss, over
const events2 = bout.step({ 0: 'cross' })                                 // a person plays side 0; leave it out and the model does
```

`bout.fighters[i]` has `x` (metres), `hp`, `stam` and `phase`. `start` says in how many seconds the blow `lands`: play the animation to meet it. `shadow.js` is a working example.

For a game in another language: `node fighters/serve.mjs`, then the four addresses at the top of that file. It has no password, so keep it on your own machine or put one in front of it.

## Tell it who the fighter is

```js
import { describe } from './words.js'
const { card, heard } = describe('an old sumo who fakes a lot', 'Bo', school.styles)   // heard: what it understood
const viking = school.style('viking')                                                  // or straight from the style book
```

It is a list of words, not a language model: it says what it understood and ignores the rest. `styles.txt` holds every style of the [book](book/README.md) with its other names (272), and 105 characters such as `golem`. The numbers are general knowledge, not measured. Blows the book names for a style come first; `school.styles[name].stand` lists the blows that only stand in, `lacks` what the ring cannot show (throws, holds, weapons, elbows, knees). After changing it: `python3 fighters/styles.py`, then `pack.py`.

## The card

| Trait | Low | High |
|---|---|---|
| `aggression` 0..1 | waits | attacks |
| `distance` 0..1 | chest to chest | far |
| `combos` 0..1 | single blows | chains |
| `counter` 0..1 | takes the lead | answers a miss |
| `guard` 0..1 | ducks | blocks |
| `trick` 0..1 | honest | feints |
| `temper` -1..1 | quiet when badly hurt | wild when badly hurt |
| `weight`, `size` -1..1 | light, small | heavy, tall |
| `favourites` | one to three blows, names in `school.moves` | |

It sees the other fighter 0.2 seconds late, as a person does.

## Throws and holds

| Move | What happens | Stopped by |
|---|---|---|
| `tackle` | dives at the legs from a distance, the other one goes down | a blow in time, stepping back |
| `throw`, `lift` | puts the other one on the ground | the same, or ducking |
| `clinch`, `waist` | holds; it hurts little by little | the same; ducking against `clinch` |
| `hip`, `shoulder`, `trip` | over the hip, over the shoulder, a leg hooked from inside; the other one goes down | a blow in time, stepping back, `sprawl` |
| `reap`, `snap` | the leg swept from behind; the head pulled down | a blow in time, stepping back |
| `choke` | arm round the neck from behind | the same; ducking |
| `guillotine`, `armbar`, `triangle`, `armlock`, `leglock` | a choke or lock on somebody who is on the ground | getting up in time, struggling |
| `pin` | holds down somebody who is on the ground | getting up in time |
| `sweep` | the old leg sweep, now it fells | a blow in time, stepping back |

**Giving up.** In a choke or lock (`choke` and the five on the ground) somebody with 18 health or less gives up, and the bout is over: event `tap`.

**Two more defences.** `shin` raises the shin and stops kicks at the legs, which a block does not. `sprawl` throws the legs back and stops `tackle lift waist hip shoulder trip`; whoever does it can be struck hard meanwhile.

`chop`, `ridge`, `hammer` and `spear` come from karate recordings (G1 Moves), `push` from tai chi, four times faster than it was done there. `elbow`, `knee` and `legkick` come from the same recordings. They only touched each other lightly, so the harm these do is chosen by us too (`HARM`). A low kick goes under a block.

A block does not stop a grab. Who is held can struggle (`out`): out sooner, but it costs breath. Nobody can be struck while on the ground, only pinned, choked or locked. The bodies of `tackle throw lift clinch waist pin` come from two people really wrestling (Harmony4D). The others were **drawn by hand** after teachers (GrappleMap, public domain), so their speed is a guess; how strong and how long each one is was chosen by us (`GRABS` in `measure.py`), not measured. In the events: `throw`, `hold`, `release`; `poses.json` has both bodies for each under `duo`.

## Files

| File | What it does |
|---|---|
| `styles.txt`, `styles.py`, `words.js`, `words-check.mjs` | the style book, and plain words to a card |
| `measure.py` | recorded blows to `moves.json` |
| `ring.py`, `train.py`, `pack.py` | rules, training, `model.json` |
| `fighter.js`, `serve.mjs` | the model for games, and over the web |
| `grow.py`, `master.py` | carries an old model over to new moves; the test whether the model is complete |
| `odds.py`, `odds.json` | the odds: fair by nature, skewed by condition. Run it after training, before `pack.py` |
| `balance.py`, `edges.json` | the older way, style by style; still used in training |
| `check.py`, `check.mjs`, `serve-check.mjs` | do the game's rules equal the training's; does the web side answer |
| `exam.mjs` | does the card show in the fight |
| `index.html`, `shadow.js`, `poses.json` | the test page: who is who |

Train again: `pip install jax optax numpy`, then `python fighters/train.py model.npz 1500` and `python fighters/pack.py model.npz`. Free, no graphics card.

## Exam

`node fighters/exam.mjs` gives the numbers for the model in the folder. This one, 26 December 2026, trained on the style book:

| Question | Answer |
|---|---|
| Does behaviour follow the card? (1 is perfectly) | blows a second .94, chains .95, feints .97, blocks not ducks .97, answers .83, distance .60 |
| Does it throw its favourites? | 71%, by chance 14% |
| Three bouts watched, which of the 377 is it? | right first 52%, among five 80%, among twenty 94% |
| Against simple opponents | one blow over and over 77% won, block and poke 95%, pressing anything 78% |
| Fair on average? | 85% of the 272 styles win 30 to 70% (`balance.py`, 192 bouts each). Weakest: schwingen 12%, vale tudo 17%. Strongest: juttejutsu 79% |
| Odds as asked? (`odds.py`, cards it never met) | asked 73%, won 72%; asked 88%, won 85%; asked 95%, won 90% |
| Drunk against calm, both boxers | the drunk wins 25% |
| Fair pair by pair? (40 styles, 780 pairs, 32 bouts each) | **not yet:** 54% of pairs are 7 to 3 or closer, 12% are 9 to 1 or worse |

Weak: distance follows the card least; some pairs of styles are hopeless for one side. `odds.py` gives every card its balance, also one without a name in the book. The words for a condition (`STATE` in `words.js`) and how much each weighs are our own guesses, not measured from real people.

## Asked for by the owner, for later

**The rule for fairness (owner, 26 December 2026):** every style starts with a fair chance; the person's condition skews the odds, and mixing styles may too. `odds.py` learns how much a card wins by its nature alone and cancels that, then adds the `level` that was asked for. `level` 0 is a fair chance; `slip` is how often the fighter hesitates; both can be set on a card. Each bout also has good and bad days, so the weaker one can win.

1. **Mix and match:** two or more styles become one fighter.
2. **Evolve:** styles change over generations of fights, and good ones carry on.
3. **Style against style:** how would these two fight each other, and who tends to win, and why.

A card is only numbers and favourite blows, so mixing and changing cards needs no new training. What stands in the way: the brain must fight well first, or evolving only finds its weak spots; and results between styles say how these *cards* do under these *rules*, not who would win in life.

## Not there yet

- Weapons: kendo, arnis, longsword and the other weapon styles are in the book but fight with empty hands. The model says so.
- It picks from recorded blows. It does not invent movements.
- One against one, on a line. No walls to use, no groups.
- Nobody has played against it by hand, and no person has done the guessing test yet.

Recordings: Carnegie Mellon University motion capture database (mocap.cs.cmu.edu, funded by NSF EIA-0196217) and the Open Motion Project by ACCAD, The Ohio State University (CC BY 3.0). See `library/motion/LICENSE.txt`. Karate blows: G1 Moves by Experiential Technologies, moves by Mike Gassaway (CC BY 4.0). Throws, chokes and locks: GrappleMap (public domain, drawn by hand). Two people wrestling: Harmony4D by Khirodkar, Song, Cao, Luo and Kitani (MIT).
