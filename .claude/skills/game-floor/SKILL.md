---
name: game-floor
description: The starting point for the owner's next project of any kind (game, interactive picture, page, short film, character, music) and the full standard for a browser game - process, quality bar, proven numbers, tested parts (controls, camera, sound, test player), a free hero and music workshop, and mistakes already paid for, learned while making Vesper. Use it before planning or starting anything new, before restyling or judging a game, and when asked to make one better.
---

# The game floor

**Beginning something new, a game or not?** Read `references/start.md` first: one page with what is ready to use, the owner's eye, the first day and the mistakes that cost the most. For a game, `references/from-zero.md` is next: the whole way in order. This page is the full playbook.

**Where the files are.** Every path below, such as `library/parts/`, starts at `${CLAUDE_SKILL_DIR}/../../..`. That is the top of the Vesper repository, or of its installed copy when this came as a plugin. In an installed copy:

- Read from it and copy out of it, but never write in it: the next update would erase that. Copy what the game needs into the game's own folder, with its licence.
- "The owner" is the person you are working for.
- Keep new lessons in that project's own notes. Offer to bring the best ones back to the Vesper repository afterwards.

> "Everything you had to search and learn to reach here, someone with that handbook already begins with." (the owner)

**What the owner means by the floor.** Where Vesper stands today is where the next game begins. The effort it took to get here is never spent twice: not the searching, not the tools, not the solved problems. All of the new effort goes into reaching somewhere Vesper did not. Looking for new things is welcome. Looking again for the same things is not.

**How this handbook is judged** (the owner, 26 December 2026): *"any new agent would be able to create a game at least as good with just the reference of the handbook. That all our hard earned and won efforts are accessible. So that this is the floor for newer conquests."* So a fight is not won when it works in Vesper. It is won when somebody who knows nothing can take it: the reason on its page in `lessons/`, the code as a part in `library/parts/` wherever another game could use it, a test that passes on a body or place that is not ours, and a run from a fresh copy taken from GitHub.

**So on day one a new game already has:**

- **Controls, camera, sound, smooth pictures and a test player** that work on a computer and a phone: `library/parts/`. Do not write these again.
- **A way to make a human hero for free**, with a real body and about 150 recorded moves: `hero/README.md`. The body and the moves come ready. The clothes, hair and face are the design work.
- **A way to make music** by writing it, in layers: `library/cozy-tracker/`.
- **The standards** to judge it by, and the mistakes not to make: `references/`.

What it does not have, on purpose: an idea, a look, a hero or a world. Those are the new effort.

**The next game is a new game, not another Vesper.** The owner wants to keep the learning, not the hero, the city, the story, the comic look or the genre. What carries over is knowledge: which skills and tools help, what works, and which mistakes to skip. Vesper is only the worked example it came from, twice over: `skyline/` is the original game, `painting/` is the newer one and the higher bar for beauty, story and staging. Both stay as they are.

So let the new idea choose the genre, the look, 2D or 3D, and the engine. Where a page here describes Vesper's choice, take the reason and not the choice. Read this page first, then the reference you need.

- `references/start.md` the first hour of any project
- `references/from-zero.md` **the way from an empty folder to this level**, step by step: what to take, when to go on, what it cost us
- `references/owner.md` how the owner works, and what their words have meant
- `references/craft.md` the look, feel, fights, choices, story and sound, with numbers
- `references/comic-look.md` how the printed look works
- `references/toolbox.md` where everything came from, grouped by what you need: what it was good for, what was skipped, what was refused, and the reading
- `references/lessons.md` the index to `references/lessons/`: mistakes and bugs, one page for each subject, so nobody pays for them twice
- `references/graveyard.md` every idea that was built and buried, why, and where it lies. Read it before proposing one
- `references/bodies-and-fights.md` proportions, poses, blows and fights on one page
- `references/critic.md` how to judge the pictures before the owner has to

## Do not search again

A wiped machine: `bash library/setup.sh WORK`, once.

The owner has already paid for the search. The useful skills, tools and movement files are stored in `library/` at the top of this repository.

Not all of it is equally tested. `library/README.md` and `.claude/skills/README.md` say for each one whether it is proven in Vesper, only read, or barely used. Reach for the proven ones first.

| You need | Open |
|---|---|
| Controls, camera, main loop, sharpness, sound, a warning for danger out of sight, a body with weight, blows that land, the view in a fight, a cape, saving the player's progress, a test player | `library/parts/` |
| Another part Vesper solved | `skyline/`, see *Borrowing code from Vesper* below |
| A 3D game's structure, movement, shaders, worlds | `library/threejs-ops/SKILL.md` |
| A 2D game | the `pixijs` skill, and `earlier/city/` as an example |
| Design, genre rules, pacing, balance | `library/game-designer/` |
| Difficulty tuned for real people, sound judged without hearing it, layered effects, phone limits | `library/code-only-games/` |
| The highest standard, and how to judge against it without fooling yourself | `library/highest-bar/` |
| Judging one picture, or dressing an empty place | `library/picture-polish/SKILL.md`, part 10, then part 3 |
| Judging sound without hearing it, and music that follows play | `library/game-audio/SKILL.md` |
| Watching a real person play, or turning a talked-over recording into a list of fixes | `library/playtesting/`, with `skyline/PLAYTEST.md` as the example |
| Starting numbers for controls and fights | `library/gamedev-craft/`, then `T` and `F` in `skyline/` |
| Deciding what a view is about, before you build it | `library/aesthetic/` (taste-skill): the one aesthetic reference |
| Finding what looks machine-made, once it is built | `library/anti-slop/` (Hallmark): the one anti-slop reference |
| A world that looks painted, without blur | `painting/look.js`, and *Soft is not blurred* in `references/lessons/world.md` |
| Still water that mirrors the city, or shows it as it used to be | `painting/look.js` (`uMem`), `painting/world.js` |
| A look that changes with what happens: calm painting, comic when there is action | `chaos` in `painting/shades.js`, `heatNow` in `painting/look.js` |
| A story scene that feels big | `painting/cape-scene.js`: one table of times, a search for the best place to film |
| Putting a finished game on a website without losing what only the website's page has | `painting/to-site.sh` |
| After the ending: the page remembers, one new thing each day, and a door to the next story | `painting/home.js`, and *After the end* in `references/lessons/idea.md` |
| Closing the page and coming back | `painting/keep.js`, with `pack` and `unpack` in `painting/shades.js` |
| Music that lands on the picture | `painting/making/cape-music.mjs`: the piece is written to the film's table of times, and both share one tempo |
| A short film that says why the hero does it, and teaches the one move at the same time | `painting/why.js` |
| Showing the way with no arrow and no marker | Somebody in the world wants him to come: `painting/calls.js`, the rules in `references/lessons/world.md`, and `painting/check/calls.cjs`, which sends strangers after it |
| Progress with no counter on the screen | The world itself: lit windows count the homes (`lamplit` in `painting/look.js`), and the light moves from dusk through rain to the hour before dawn (`painting/hours.js`) |
| A hero's body, a pose, a blow or a whole fight | `references/bodies-and-fights.md` first |
| Poses that read as a hero | `painting/making/poses.py` (our own, loaded with `POSES_FILE`), `painting/check/pose-sheet.cjs` to compare them from four angles, `painting/check/pose-wall.cjs` for all of them at once, `painting/check/hits.cjs` for blows in the real game, `painting/check/touch.py` to find limbs that pass through each other, and *A hero landing that looked weird* in `references/lessons/bodies.md` |
| Taken over: a black lotus opens under him and folds shut, a red sun comes up behind it, gold comes through the cracks, he bursts it, the sun turns to dawn | `painting/surge.js`, `uLost` and `uTear` in `painting/look.js`, and *A second of power* in `references/lessons/bodies.md` |
| Travelling for the joy of it: through the water into another state of the same city, and out somewhere else | `painting/deep.js`, and *Dash is so close to it* in `references/lessons/movement.md`. Teleports with a calm camera and drawn lightning: `references/graveyard.md` |
| A body with weight: sway, shudder, eyes that follow | `library/parts/alive.js`, for any skeleton with a spine and a head |
| One move flowing into the next, without a limb that jumps | `library/parts/blend.js`, for any skeleton. `painting/check/snap.cjs` measures it, and films the worst moments |
| Blows that arrive, and feet that do not slide | `library/parts/meet.js` (`Meet` and `Plant`), for any skeleton. Say which bone is which and what each blow is meant for. `painting/check/contact.cjs` measures it. Put it in with the first punch, not after the last |
| Setting off, stopping and turning round with weight, and never running backwards | `library/parts/footwork.js`. `library/parts/check/body.html` shows it, `meet.js` and `alive.js` on a body that is not Vesper's |
| Seen from the side while they fight, both in the picture, nobody inside anybody, a blow taken on the feet, black figures on a light wall | `library/parts/fight.js`, any bodies. Example and test: `library/parts/check/fight.html`, `fight.cjs` |
| How large a hero's head is | `hero/head.py`: one number, no new modelling |
| A cape that falls like cloth | `library/parts/cape.js`, for any skeleton: a cheap net, and a fine pleated sheet drawn through it. Example and test: `library/parts/check/cape.html`, `cape.cjs`. The satin look is `capeMaterial` in `painting/look.js` |
| Somebody kicked into a wall, the crack, and sliding down it | `wallBy` and `combo` in `painting/game.js`, `J.slam` and `crack` in `painting/shades.js`, *The place fights too* in `references/lessons/fights.md` |
| A dash that is a move, with copies that trail behind | `dash` and `ghost` in `painting/game.js`, `lance`, `blade` and `charge` in `painting/making/poses.py` |
| Muscles that swell as they work | `strain` in `painting/game.js`, `flesh` in `painting/look.js` |
| A throw, or anything where two people hold each other | `PAIR` in `library/motion/recordings.py`, `swing` in `painting/game.js`, `hold` in `painting/shades.js` |
| A body with the night sky inside it | `SPACE` in `painting/look.js` |
| A villain made from the hero | `DARK` in `painting/look.js`: the hero's material with its own numbers. `painting/making/umbra_face.py`: a handsome face, and a scar that spreads with every blow |
| A flock, or light that travels home | `painting/swallows.js`: 150 birds in one drawing call, each with a window to reach |
| The same hero in other clothes | `hero/evening.py`, then `painting/making/pack-hero.sh`. `painting/making/lite.mjs` makes the cheaper body without tearing the clothes |
| Many figures from few drawings, with no twins side by side | the lattice rule in `lamplit`, `painting/look.js` |
| Kinds of enemy in a climbing order, taking turns, and a boss with an entrance | `painting/shades.js`, `painting/beasts.js` |
| A power that fights its owner for control, with a price, and a fall that ends in a rescue | `painting/will.js`, `J.ask`, `GAZE` and `RESCUE` in `painting/shades.js`, and *The best idea must be in the hands* in `references/lessons/idea.md` |
| Powers that arrive one at a time | `S.has` and `S.able` in `painting/shades.js` |
| People, with no small 3D people | `painting/making/shadows.py`: posed bodies turned into outlines behind lit glass |
| Street paintings on walls | `painting/making/graffiti.py` (a pretend spray can: overspray, runs, a line that softens with distance), `mural` in `painting/world.js` |
| A crowd that cheers, with no recordings | `painting/crowd.js` |
| A still picture whose lights can change live | `art/one-window/`: one render for each light, added together on the page |
| A last blow worth waiting for | `skyline/finale.js`, and the `fin` part of the last shader in `skyline/look.js` |
| Neighbours, small jobs and a place that remembers | `skyline/life.js`, and `skyline/talk.js` for what they say |
| Wind that moves everything loose, and air that follows the hero | `AIR` and `loosen` in `skyline/look.js` |
| Something the player makes, remembered in a few letters | `skyline/paint.js` |
| Vaults, a handspring, wall flips, leaps from a run that keep the leading leg, dives into a roll | `PARK` in `library/motion/recordings.py`, `TRICKS`, `vault` and `grab` in `painting/game.js` |
| Recorded people for any move, seen as stick figures before choosing | `library/motion/look.py`, then `library/motion/recordings.py` to cut it |
| Why it lags or stutters | `scripts/cost.cjs` for any page, `painting/check/even.cjs` for a heavy picture every so often, `painting/check/smooth.cjs` for uneven movement, `painting/check/scene-cost.cjs` for one big scene, then `references/lessons/speed.md` |
| A hero | `hero/` for how Vesper was built, `library/motion/` for about 150 recorded moves |
| A printed look, only if the new game wants one | `references/comic-look.md`, `library/comic-cover/` |
| Music | `library/cozy-tracker/`, with `skyline/score/score.mjs` as the example |
| A world made by rules, or one without an end | `library/procwright/`, with `skyline/places.js` as the example |
| Story pages | `skyline/comic.js`, `library/storyboarding/` |
| Impact and polish | the `game-feel` skill |
| A test player that knows the story | `painting/check/play.cjs`: starts from any fight or straight at an ending, and takes pictures as it goes |
| Testing | `playtest.js`, `bot.js`, `fair.mjs`, `soundcheck.js`, `soundlevels.mjs`, and the `web-game-playtest` skill |

Search only when the new game needs something none of these cover. Name the gap first, look for that one thing, and store what you use in `library/` with its licence.

## The first conversation

Ask for only three things, together, then begin: **what should it feel like, who is the player, and which few games or films do you love?** Suggest answers if the owner is unsure. Everything else has a default in this playbook.

## Seven beliefs

1. **Ambition beats polish.** When a game is dull, change what it *is*. The jump from the flat 2D level to a 3D city did more than every round of polishing before it.
2. **One great verb.** Vesper drains a skyscraper dark floor by floor, then launches across the city with it. Say the new game's verb in one sentence before writing code.
3. **The character comes first.** Get the owner to approve the hero, at the size they appear in play, before building a world around them.
4. **One strong style over everything.** Free models and recorded motion look borrowed until one set of written rules covers them all.
5. **What it is about must cost something.** In a game of choices, a run that refuses temptation should be harder: measure it. In a game about a struggle, the power itself has the price, and no line judges the hero for paying it.
6. **The world answers.** Windows go dark, neighbours turn their backs, the newspaper reports it. Show consequences; do not state them.
7. **A person judges the fun.** Tests prove that it works. They never prove that it is good.

## The order of work

Each step ends with something the owner can play or see. Do not start the next while this one is weak.

1. **Aim.** Verb, feeling, hero, and the one moment people will describe to a friend. Ask for three to five games, films or clips they love.
2. **Gather.** Take what the game needs from the table above. Most of it is one read away.
3. **Grey boxes.** Only movement and camera, built on `library/parts/`, so this starts with how it feels and not with plumbing. If it is not a thrill in 30 seconds, change the idea.
4. **Hero.** Silhouette, face, costume, then motion. Judge the face in close-up *and* tiny.
5. **Look.** Write four or five rules (see craft), then apply them to everything.
6. **One mission, whole.** Start, rise, rest, peak, choice, ending, play again. Three good minutes beat thirty thin ones.
7. **Sound.** Music that follows play, and a sound for every action.
8. **Test, look, fix.** See below. Repeat until the pictures and the numbers are both right.
9. **Watch one stranger play**, in silence, before more polish. Ask what hooked, bored and confused them.
10. **Hand over.** Say what was not checked, and ask one precise question about how it felt.

**Before anything is added, one question: does it make the picture more beautiful?** The owner's own rule. If it does not, it stays out, however useful it is. A game can be an aesthetic, poetic micro experience as well, so give its best sights a few still seconds of their own.

When the owner says "better", name the weakest part of the game out loud and rebuild that. Do not add a little to everything.

## Is it one of the best yet? Five things, all of them

The owner asks this often and wants the true answer. Judge a game by these five, in this order, and say which are strong, weak or unknown. "One of the best" needs all five. Never call something good that nobody has checked: write *unknown*.

| | Strong means | Who can say |
|---|---|---|
| **Look and character** | One picture of it is recognised among a hundred others. A hero with his own face and story | Pictures beside the best games, then the owner |
| **Movement and fights** | Every move reads at a glance and feels good in the hand | Pictures and tests for the first half. For the second, only someone who plays |
| **Sound** | Music and blows please on real speakers and on a phone | Only ears. We can measure loudness, not beauty |
| **Reasons to come back** | Something new tomorrow: a friend, a rival, a day that differs | Whether people do come back |
| **Proof** | Strangers play to the end without help, and tell someone | Five strangers, watched in silence |

- When the first two are strong, more polish is no longer the biggest step. The weakest row is.
- We cannot give ourselves proof. Do not answer a missing row with more work on a strong one. Offer the test.
- Where Vesper stands is in `references/lessons/how-we-work.md`, under *Not solved yet*. Write the new standing there after every large change.

## Borrowing code from Vesper

Optional. Start the new game in its own empty folder. For controls, camera, loop and sound take the clean versions in `library/parts/`, not the ones here. If it happens to need something else Vesper already solved, such as traffic or a crowd, lift that one part and restyle it. Do not copy the whole folder, and do not offer a sequel or a reskin.

| File | Reuse | Replace |
|---|---|---|
| `game.js` | movement on walls, cables and in the air, effects | the verb, the numbers in `T` |
| `look.js` | shadows, drawing passes, glow | the style rules |
| `comic.js` | live panels rendered from the game | shots, words, page design |
| `sound.js` | a list of about 25 effects with their measured loudness, a tune that plays while files load | score, sounds |
| `job.js` | stages, warnings before attacks, choice, restart | the mission, the numbers in `F` |
| `flight.js` | an opening the player steers but cannot fail: a drawn path, a tube to move in, a camera that knows where to look | the path, the power, the reason it is lost |
| `street.js` | vehicles, lamps, light on the ground, traffic that keeps the rules | the designs and colours |
| `walkers.js` | a crowd in one drawing call, routes, queues, reactions | the people and their manners |
| `umbra.js` | a second character on the first one's skeleton and moves, with another head, clothes and outline | everything he looks like |
| `rival.js` | an opponent who wants the same thing as the player, and remembers | what he wants, his page |
| `chase.js` | something that runs away through traffic, and stops when beaten | the truck, its route, the reward |
| `life.js` | homes, neighbours, birds, optional jobs, one speech balloon at a time | the people, their troubles and their words |
| `paint.js` | paint that follows the feet, the repeat round the middle, clean merged shapes, the short save | the colours and what is painted on |
| `bolt.js`, `people.js` | lightning, a small crowd | colours, designs |
| `hero.js` | shows how a skinned, compressed hero is packed | the hero. Vesper stays Vesper |
| `playtest.js`, `tour.js`, `bot.js`, `soundcheck.js` | how every scene is driven and photographed | scenes and names |

Keep the test hook: one global object (`window.vesper`) with a read-only `now` and helpers to place and aim the player. Build it on day one.

## Testing

```bash
cd skyline && python3 -m http.server 8124 &       # stop it when finished
node playtest.js drain OUT                        # one scene: real keys, screenshots, errors
bash all.sh OUT                                   # every scene, four at a time, about nine minutes
node tour.js OUT                                  # the same photographs of every kind of place; judge with critic.md
node crowd.mjs 0,0 1,0                            # five minutes of crowd in seconds: walls, cars, overlaps, stuck, lost
node chase.mjs 0,0 1,0                            # five minutes of truck in seconds: walls, cars, people, getting stuck
node duel.mjs 0,0 1,0                             # the rival in seconds: standing on air, idle, how much he takes
node bot.js 0 give                                # finishes the mission; try 1.3, keep and burn as well
node fair.mjs 6                                   # how hard it is: whole missions with beginner, average and expert hands
node reach.mjs                                    # does he grow: out of reach at first, in reach after the first street
node courier.mjs 40                               # does moving feel smooth: snags, roofs flown past, landings
node sharp.mjs                                    # ten pretend phones: weak, hot, saving power
node soundcheck.js                                # measures the music in every state
node soundlevels.mjs                              # every effect: loud enough, and still there on a phone
python3 ../.claude/skills/game-floor/scripts/sheet.py OUT/sheet.png OUT/a1.png OUT/a2.png
```

For `painting/`: `bash painting/check.sh OUT` runs the whole set before a change goes out, in about six minutes. One at a time, all in `painting/check/`: `tower.cjs` for the chase up the tallest tower, `catch.cjs` for one press of dash at what flies (near, far, looking past it), `deep.cjs` for going through the water, `straight.cjs` for whether he jumps straight, `snap.cjs` for limbs that jump from one picture to the next, `border.cjs` for guides that lead over the edge of the city, `contact.cjs` for blows that miss the body, `repeats.cjs` for blows that come back in the same fight, `red.cjs` for whether he is red only while the darkness has him, `blows.cjs` and `leaps.cjs` for pictures of every blow and every leap, `slide.cjs` for a standing foot that slides, `hurt.cjs` for how he takes a blow and whether bodies stand inside each other, `words.cjs` for text that does not fit (`words.cjs list` prints every line of the game), `will-check.cjs` for what it costs when the darkness takes over, `shades-check.cjs` for enemies that hang, `cape-air.cjs` and `cape-check.cjs` for the cape, `home.cjs` for coming back on other days, `calls.cjs` for whether a stranger finds the way, `second.cjs` for the second star (the example of testing something that happens once, on one evening), `play.cjs` (its first lines explain it), `pose-sheet.cjs`, `hits.cjs` for blows, `duel.cjs` for whole fights with Umbra, `moments.cjs` for the takeover, the cape and the ending from close by, `phone.cjs` for a phone played with a finger, `smooth.cjs` for uneven movement, and `even.cjs` for stutter: is every so often one picture much heavier? For any page at all: `scripts/look.cjs` for pictures, `scripts/cost.cjs` for speed.

The first number given to `play.cjs` is a time limit: a whole game needs 700. "NOT FINISHED" near your own limit is the limit, not a fault: from Umbra to the end (`0 9` last) needs 200. When in doubt, run the last version beside it.

- **Look at the pictures.** Most faults found in Vesper were in screenshots of tests that had passed.
- **Look at them without colour as well:** `scripts/value.py OUT.png a.png b.png`. If you lose the hero in the grey or the tiny copy, the player will lose him in motion.
- Play it with a clumsy bot too, and with every ending. After an ending, play again: reset bugs hide there.
- Three or four browsers at once is the limit on a machine with no graphics card, where it runs at 4 to 18 frames a second. So wait for game states, never for seconds.
- Check a phone upright and sideways.

## The bar

- [ ] The first ten seconds are the most exciting thing the game can do, in the player's own hands. Then take it away and let them win it back: `skyline/flight.js`. A quieter game may open with a story film instead (`painting/why.js`), if the first page is as loud as its best moment, the film is under half a minute, and any key or tap skips it.
- [ ] A stranger can start, understand, finish and replay it without help.
- [ ] The hero reads from their shadow, and their face says who they are.
- [ ] Every pose has been seen on one sheet, small, from four angles. None is the same on both sides, and each has one long line.
- [ ] The hero is easy to find in a grey, thumbnail-sized picture, in every kind of place and at full speed.
- [ ] No marker, message or button sits on the hero, and none sits on another.
- [ ] A phone that is saving power still gets a sharp picture, and the picture never changes sharpness in a way you can see.
- [ ] Every action answers in movement, light and sound at once.
- [ ] Every attack that can hurt gives a warning you can see, also when it comes from behind.
- [ ] Pictures from a real run, not staged ones, show every beautiful thing that was made.
- [ ] Every story scene has a chosen place, one idea in each shot, and ends inside play.
- [ ] Peaks have rests between them.
- [ ] If there is a choice, both sides tempt. If there is a struggle, both ways it can go are a thrill. The world shows which it was.
- [ ] Every line has been read in one go, first to last, against one sentence that says what the story is about (`references/lessons/story.md`).
- [ ] Every place the player can reach has been photographed up close, and nothing in it looks borrowed.
- [ ] A round of `references/critic.md` finds nothing a player would mention.
- [ ] The weakest view has a near, a middle and a far, and one subject (`library/aesthetic/`).
- [ ] No text covers text, nothing is said twice, and no screen would suit another game (`library/anti-slop/`).
- [ ] Titles and endings belong to the game's world. Nothing looks like a landing page.
- [ ] Every scene and every ending runs with no errors; the bots finish.
- [ ] Only free tools, every licence recorded in a credits file.
- [ ] The owner has played it on their own phone. **Vesper has not passed this line yet.**

## House rules

Free tools only, unless the owner agrees to a cost. Learn techniques from work you admire; never copy its characters, art or names. If a repo is refused by a permission check, do not fetch it another way: do without it and say so. This repository is public, so nothing private goes in it.

Add what you learn to the references before you finish, then run `python3 .claude/skills/game-floor/scripts/handbook.py`: it rewrites the index of the lessons and names every link, file and heading that leads nowhere. If the new game solved something every game needs, clean it and put it in `library/parts/`. Then compare everything you opened or used with what is written down: the first time we did, about twenty pages were missing. The floor should rise with each game.
