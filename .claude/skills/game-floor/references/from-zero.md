# From an empty folder to this level

The order that would have saved us most of the way. Everything named here is in this repository and was run from a clean copy on 25 December 2026: the hero came out the same to the last byte, the game was identical, and the parts passed. **Take it, do not look for it again.** The idea, the hero, the world and the look are new every time. How to get them good is not.

## 0. The machine

```bash
bash library/setup.sh WORK        # Blender without a window, picture tools, mesh packer, browser check. WORK is outside the repository
bash painting/build.sh OUT && (cd OUT && python3 -m http.server 8171)      # play the bar you have to beat
```

Only a new human hero needs the first line. A 2D game, or one without people, can skip it.

**What this level means, so it can be checked:** a face you remember, movement that is a pleasure with nothing to do, blows that land and can be seen landing, one look with a reason behind it, no freeze in a fight, a story told by the world and not by counters, an ending with a held breath, and a page you can close and come back to.

## 1. The way, step by step

| | Take | Then do | Go on when | What it cost us the first time |
|---|---|---|---|---|
| 1. Idea | `graveyard.md`, `start.md` | One sentence: the verb, and what it means. The enemies, the powers and the ending come out of that same sentence | No other hero could stand in it | A whole flat game, then a middle rebuilt |
| 2. Look | `library/aesthetic/`, the owner's own works and favourites | Two or three real pictures side by side in the first hour | The owner points at one | "Messy", "unclear", "vague": three looks thrown away |
| 3. Movement | `library/parts/` (keys, thumbs, camera, loop, sharpness), numbers in `craft.md` | Grey boxes. One way of moving that is a thrill | Thirty seconds of it are fun | Plumbing, written once and then cleaned. Here it is done |
| 4. Hero, body | `hero/README.md`, `hero/body-heroic.npz`, `hero/hands.json` | Proportions first (`bodies-and-fights.md`, part 1), then clothes, hair and face | The face is liked close up **and** tiny, by the owner | Villain, then too cute, then a beard. Shoulders and hands wrong for days |
| 5. Hero, moves | `library/motion/` (about 150 moves), `library/motion/look.py` for thousands more | Recorded people for walking, fighting and hands. Other people, faces and touches are ready: `library/people/`, `library/parts/mood.js`, `library/parts/eyes.js` and `library/parts/touch.js`. Own drawings only for held poses. `library/parts/blend.js` between two moves. The plain jump goes straight, with the leg in front that already is; film it from behind | One sheet, four angles, nobody looks odd, and the standing foot does not slide (`Plant` in `library/parts/meet.js`). He sets off, stops and turns with weight and never runs backwards (`library/parts/footwork.js`) | Every blow drawn three times by hand, then replaced by recordings |
| 6. Fights | `library/parts/meet.js` and `library/parts/fight.js`; `bodies-and-fights.md`, parts 3 and 4; `painting/shades.js` as the example of enemies | One weak enemy that is good to fight, before a second kind | A strip of stills shows wind-up, contact and answer, and `painting/check/contact.cjs` says a few centimetres (`library/parts/meet.js`) | Hits that froze two metres short, a boss too big to film |
| 7. World | `library/procwright/`; `painting/look.js` for water, light and the spreading comic | One place at full quality, near, middle and far | Pictures from a real run hold up in grey | Plain roofs, borrowed cars, doors at the wrong height |
| 8. Story | `painting/why.js`, `painting/cape-scene.js` as examples; the last part of `lessons/story.md` for the words | First one sentence from the owner: what is it about? Then a table of times, one idea in each shot, music cut to it (`painting/making/cape-music.mjs`) | It can be skipped, and ends inside play. All lines read in one go say the same thing | The same scene moved three times and rebuilt twice; the darkness written as a temptation when it was a struggle |
| 9. Sound | `library/cozy-tracker/`, `library/parts/sound.js` | A theme of four notes used everywhere, calm and fight as layers | A sound for every action, silence before the biggest | |
| 10. Whole | `library/parts/keep.js`, `painting/check/play.cjs` as the example of a test player | Start, middle, end, again. Closing and coming back. A stranger who knows only what the screen shows finds every next place by himself (`painting/check/calls.cjs`; how to guide without arrows is in `lessons/world.md`) | It finishes from the start, several times, with different luck | "Fixed" after lucky runs |
| 11. Smooth | `scripts/cost.cjs`, `library/parts/sharp.js`; for uneven movement `painting/check/smooth.cjs`; for wasted memory `painting/check/waste.cjs` | Draw every look once, unseen, on the first page. Count pixels before triangles | No freeze, on a phone as well | It lagged in the owner's hands and not in our tests |
| 12. Judge | `critic.md`, `library/anti-slop/` | Fix the worst three, take the same pictures again | Nothing a player would mention | |

**The body, in numbers.** Vesper reaches these, and the ready parts bring them to any skeleton. Start with them, do not end with them. `body.html`, `fight.html` and `cape.html` in `library/parts/check/` are the short examples of putting them on somebody else.

| What | Vesper today | Before we measured |
|---|---|---|
| Fist or foot to the body it hits, blow on the ground | 2 cm in the middle, 7 at worst | 15 in the middle, 80 at worst |
| The foot he runs on | slides 0 m/s in most pictures; about one in ten still moves, probably as it lifts off (not confirmed) | 8 m/s |
| Pulled round from a full run | never runs backwards | backwards the whole way |
| When he is hit on the ground | feet on the ground, in control again after about a second | hung in the air for half a second |
| Bodies standing inside each other after a hit | 0 pictures | three in one heap |
| Fighters outside the picture, chain that ends with his foot | Vesper 0 of 44, the other one 5 | 12 and 17 |
| Wall against bodies, in grey (0 to 255), two dark dummies before a dark house | 115 | 28 |
| Cape on his chest side, a slow phone, flying at random | 0 to 1 of 100 pictures | 12 |
| Height in heads | 7 | 6.4 |
| A pretend stranger looking for the next place, whole game | 20 seconds in the middle, 56 at worst, 0 presses at a wrong wall | 21 to 152 for the first place, 2 to 10 wrong presses |

**Putting it on the owner's website** (`SufiSoulLabs/sufiSoulLabs.github.io`, branch `master`). Only after a clear yes for that very version.

1. Copy the built folder into a folder of its own, as `vesper/` is. The first time, add what only the website needs: a description, a share picture (1200 by 630) and its lines at the top of `index.html`, a card on the front page and a line in `sitemap.xml`.
2. Later, `bash painting/to-site.sh BUILT_GAME SITE/vesper`. Run it from the build that passed `check.sh`, never from a newer one. `BUILT_GAME` is the folder `game` inside `OUT`: `OUT` itself also holds the test pictures. It copies what differs and keeps the website's own lines, `card.webp` and `share.jpg`. Never copy `index.html` by hand.
3. It takes a minute or two to appear. Push first and look afterwards: a push can be held back without the page showing it. Compare every changed file with ours, look at the real page, and only then say it is there.

Three rules that hold for every row:

- **What is felt comes from what it means.** The best parts of Vesper (enemies who are his own shadows, a painting that turns to comic only when there is action, a body that shows what it carried, winning by letting go) came from one idea followed all the way. None came from a repository.
- **Recorded beats invented, measured beats guessed, and our own files come before the web.** Hands, walks and blows were all lying in `library/motion/` while we searched.
- **Give the player one spectacle he steers himself, about halfway.** Films and great moments are watched. In Vesper it is falling through the water, after the fifth win. Plan it with the powers: one line for what he can do now that he could not before, better without a new key (`lessons/movement.md`).
- **Beauty, body and fights are one budget.** Do not finish the world before the body: every fault people named in the last days was in the body.

## 2. When the new thing is different

| It is | Use | Leave |
|---|---|---|
| 2D | the `pixijs` skill, `input.js`, `sound.js`, `keep.js`, `earlier/city/` | the hero workshop, unless you photograph him into sprites |
| Without people | steps 1 to 3 and 7 to 12 | `hero/`, `bodies-and-fights.md` |
| An animal or a creature | `painting/beasts.js` (a free fox and a swarm as examples) | `hero/`: its body is human |
| Quiet, with no enemy | `art/`, `painting/why.js`, step 11 | step 6. Tension can come from waiting and from light |
| Not in a browser | everything that judges: `start.md`, `owner.md`, `critic.md`, `bodies-and-fights.md` | the code |

## 3. Where the floor is still soft

Do not take these as solved, because they are not.

**What would make the next game quicker still, the most useful first** (27 December 2026). The owner wants to spend time only on what has never been done. Take the top one that the new game needs, make it a part or one command, and prove it by making one more:

1. **A small second game, made only from this handbook.** It shows every hole at once; guessing shows few.
2. **The painted look as a part.** It is what the owner loves most, and it still knows Vesper by name.
3. **Enemies who take turns, and a boss, as a part,** on top of `library/parts/fight.js`.
4. **A film scene as a part:** the table of times and the search for a good place to film.


- **No second game has been made from this page yet.** The owner asked whether Vesper is now the minimum. For what can be reused, that is the aim: controls, camera, a body with weight, blows that land, smooth pictures, the tests. For the idea, the look, the face and the story, no: a page can stop an old mistake, but it cannot promise something new is good. After the first new game, write here what was missing.
- **Some solved things are examples and not parts.** The painted look, the enemies and the boss, the takeover, the way through the water, the lamp that shows the way and the film scenes live inside `painting/` and know Vesper by name. Reading them saves the thinking, not all of the work. Take one out into `library/parts/` when the new game needs it, as was done with `meet.js`, `fight.js` and `cape.js`, and test it on another body or place.
- **"Better than any other browser game" is the owner's aim, not a finding.** Nobody has put it beside the others yet.
- **No stranger has played it.** Fun, difficulty and the length of the fights rest on pretend players and on the owner.
- **No real phone and no graphics card** was ever measured here, and nobody has judged the sound by ear.
- **The hands do little.** The owner asked if it was special, and the honest answer was: the world, the body and the ending are; holding a button nine times is not. In the next game the meaning should be in what the player *does*. One worked-out idea for that waits in `graveyard.md`, *Not dead, waiting*.
- **Up close many buildings are still plain blocks.**
