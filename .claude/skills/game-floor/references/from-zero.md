# From an empty folder to this level

The order that would have saved us most of the way. Everything named here is in this repository and was run from a clean copy on 25 December 2026: the hero came out the same to the last byte, the game was identical, and the parts passed. **Take it, do not look for it again.** The idea, the hero, the world and the look are new every time. How to get them good is not.

## 0. The machine

```bash
bash library/setup.sh WORK        # Blender without a window, picture tools, mesh packer, browser check. WORK is outside the repository
bash painting/build.sh OUT && (cd OUT && python3 -m http.server 8171)      # play the bar you have to beat
```

Only a hero made like Vesper needs the first line. **A new person, dressed and moving, does not need Blender:** Python, NumPy and one free download are enough, see *Other people are far quicker* in `hero/README.md`. The browser checks need Playwright, which `setup.sh` expects to find and does not install. A 2D game, or one without people, can skip all of it.

**What this level means, so it can be checked:** a face you remember, movement that is a pleasure with nothing to do, blows that land and can be seen landing, one look with a reason behind it, no freeze in a fight, a story told by the world and not by counters, an ending with a held breath, and a page you can close and come back to.

## 1. The way, step by step

| | Take | Then do | Go on when | What it cost us the first time |
|---|---|---|---|---|
| 1. Idea | `graveyard.md`, `start.md` | One sentence: the verb, and what it means. The enemies, the powers and the ending come out of that same sentence | No other hero could stand in it | A whole flat game, then a middle rebuilt |
| 2. Look | `library/aesthetic/`, the owner's own works and favourites | Two or three real pictures side by side in the first hour | The owner points at one | "Messy", "unclear", "vague": three looks thrown away |
| 3. Movement | `library/parts/` (keys, thumbs, camera, loop, sharpness), numbers in `craft.md` | Grey boxes. One way of moving that is a thrill | Thirty seconds of it are fun | Plumbing, written once and then cleaned. Here it is done |
| 4. Hero, body | `hero/README.md`, `hero/body-heroic.npz`, `hero/hands.json` | Proportions first (`bodies-and-fights.md`, part 1), then clothes, hair and face | The face is liked close up **and** tiny, by the owner | Villain, then too cute, then a beard. Shoulders and hands wrong for days |
| 5. Hero, moves | `library/motion/` (about 150 moves), `library/motion/look.py` for thousands more | Recorded people for walking, fighting and hands. Other people, faces and touches are ready: `library/people/`, `library/parts/mood.js`, `library/parts/eyes.js` and `library/parts/touch.js`. Own drawings only for held poses. `library/parts/blend.js` between two moves. The plain jump goes straight, with the leg in front that already is; film it from behind | One sheet, four angles, nobody looks odd, and the standing foot does not slide (`Plant` in `library/parts/meet.js`). He sets off, stops and turns with weight and never runs backwards (`library/parts/footwork.js`) | Every blow drawn three times by hand, then replaced by recordings |
| 6. Fights | `library/parts/meet.js` and `library/parts/fight.js`; `bodies-and-fights.md`, parts 3 and 4; `library/parts/foes.js` for who strikes when, `painting/shades.js` for many kinds of enemy | One weak enemy that is good to fight, before a second kind | A strip of stills shows wind-up, contact and answer, and `painting/check/contact.cjs` says a few centimetres (`library/parts/meet.js`) | Hits that froze two metres short, a boss too big to film |
| 7. World | `library/parts/painted.js` for light, mist, water and the spreading comic; `skyline/places.js` for a world made by rules | One place at full quality, near, middle and far | Pictures from a real run hold up in grey | Plain roofs, borrowed cars, doors at the wrong height |
| 8. Story | `painting/why.js`, `painting/cape-scene.js` as examples; the last part of `lessons/story.md` for the words | First one sentence from the owner: what is it about? Then a table of times, one idea in each shot, music cut to it (`painting/making/cape-music.mjs`) | It can be skipped, and ends inside play. All lines read in one go say the same thing | The same scene moved three times and rebuilt twice; the darkness written as a temptation when it was a struggle |
| 9. Sound | `library/cozy-tracker/`, `library/parts/sound.js` | A theme of four notes used everywhere, calm and fight as layers | A sound for every action, silence before the biggest | |
| 10. Whole | `library/parts/keep.js`, `library/parts/trial.cjs`, `library/parts/guide.js`; `painting/check/play.cjs` as the example of a test player who knows the story | Start, middle, end, again. Closing and coming back. A stranger who knows only what the screen shows finds every next place by himself (`painting/check/calls.cjs`; how to guide without arrows is in `lessons/world.md`) | It finishes from the start, several times, with different luck | "Fixed" after lucky runs |
| 11. Smooth | `scripts/cost.cjs`, `library/parts/sharp.js`; for uneven movement `painting/check/smooth.cjs`; for wasted memory `painting/check/waste.cjs` | Draw every look once, unseen, on the first page. Count pixels before triangles | No freeze, on a phone as well | It lagged in the owner's hands and not in our tests |
| 12. Judge | `critic.md`, `library/anti-slop/`, `scripts/ready.py` | Fix the worst three, take the same pictures again | Nothing a player would mention | |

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
| The view in the last fight of `by-heart/`: jerks over 5 degrees, leaps over a metre | 0 and 0, computer and upright phone | 56 and 20 |
| Cape on his chest side, a slow phone, flying at random | 0 to 1 of 100 pictures | 12 |
| Height in heads | 7 | 6.4 |
| A pretend stranger looking for the next place, whole game | 20 seconds in the middle, 56 at worst, 0 presses at a wrong wall | 21 to 152 for the first place, 2 to 10 wrong presses |

**Putting it on the owner's website** (`SufiSoulLabs/sufiSoulLabs.github.io`, branch `master`). Only after a clear yes for that very version.

1. Never copy the game onto the website. The website only links to it, as to the owner's other projects, and the game's own repository publishes it: `.github/workflows/play.yml` does that for Vesper, take it as the pattern. The owner switches it on once: Settings, Pages, Source: GitHub Actions. The game's page carries its own description, share picture (1200 by 630) and their lines at the top of `index.html`. The website gets a card on the front page and a line in `sitemap.xml`.
2. From then on a yes to main is a yes to the public page: run `check.sh` and the whole story first.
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

### What carries over, and what is new every time

The owner asked it on 27 December 2026: *"Whatever you're making will be adaptable right? It's not necessary that all games will be same."* They must not be.

- **Carries over:** how things work. Light, mist, shadows, a body with weight, turns in a fight, a camera, a test.
- **New every time:** the idea, the hero, the place, the colours, the story, the rules, and which parts are left out.
- **A part is ready when it can look unlike its first game.** Before a part goes in, make one picture with it that nobody would take for the game it came from. If that cannot be done, a choice is still baked in: make it a dial.

## 3. Where the floor is still soft

Do not take these as solved, because they are not.

**Three games have tested this page.** [`by-heart/`](../../../../by-heart/README.md) was made here from nothing else (27 December 2026). *Rainmaker* and *The Flying Post* were made outside, by another AI with only this repository. All three worked and looked unlike each other, and every hole they found is closed: the parts are on the [shelf](shelf.md). What they taught beyond the parts:

- **The standards were read, and walked past.** So `scripts/ready.py` wants a picture, a number or a trial for each, or it says *not ready*.
- **A careless player did as well as a perfect one,** and the phone test passed twice while no real finger could reach the picture. `library/parts/trial.cjs` plays with careful, human, careless and blind hands, and presses the screen at a place.
- **A main act that is not fighting came back fifteen times the same.** Build it in stages that each ask for something else (`library/parts/deed.js`).
- **A face was first seen under painted light, too late.** Plain light first (`library/parts/check/face.cjs`).

**On the first day:** `python3 .claude/skills/game-floor/scripts/ready.py GAME --new`, and put `window.game` in the page (three lines, at the top of `trial.cjs`). Both are quick on the first day and painful on the last.

**Still missing, the most useful first.** Take the top one the new game needs, make it a part, and prove it by making one more thing:

1. **A person and a real phone, early.** Every check of By Heart had passed when the owner said, after playing, that the last fight glitched and the game suffered. Let somebody play the first minute on a phone in the first days, not at the end.
2. **World and look.** The outside games scored us lowest here, 2 and 3 of 10, and that is half on purpose: no two games may look alike. What is ready is how light, mist and water work (`painted.js`), not what stands in them. Give it the most time.
3. **Moving over open ground.** The feet are solved, and so is the camera (`trail`). How a body runs, leaps and glides over hills still lies inside `step` in `by-heart/game.js`, and climbing, balancing and swinging in `painting/game.js`. Lift out what you need.
4. **A new hero's clothes and hair.** Body, face, moves, cape and braid are ready. The cut of the clothes is drawn by hand each time, in `hero/folk.py`. Begin with the outline: *look like a heroine* in `lessons/people.md`.
5. **Rooms and animals.** All games so far are outdoors and full of humans. Only `painting/beasts.js` is a beginning.

What no page can give: whether it is fun. No stranger, no real phone and no ears have judged any of these games yet, and nobody has put them beside the best others. Where each one stands: *Not solved yet* in `lessons/how-we-work.md`.

- **Some solved things are examples and not parts.** The takeover, the way through the water and the lamp that shows the way live inside `painting/` and know Vesper by name. Reading them saves the thinking, not all of the work. Take one out into `library/parts/` when the new game needs it, and test it on another body or place.
- **The hands do little.** The owner asked if it was special, and the honest answer was: the world, the body and the ending are; holding a button nine times is not. In the next game the meaning should be in what the player *does*. One worked-out idea for that waits in `graveyard.md`, *Not dead, waiting*.
