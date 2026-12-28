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
| The view in the last fight of `by-heart/`: jerks over 5 degrees, leaps over a metre | 0 and 0, computer and upright phone | 56 and 20 |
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

### What carries over, and what is new every time

The owner asked it on 27 December 2026: *"Whatever you're making will be adaptable right? It's not necessary that all games will be same."* They must not be.

- **Carries over:** how things work. Light, mist, shadows, a body with weight, turns in a fight, a camera, a test.
- **New every time:** the idea, the hero, the place, the colours, the story, the rules, and which parts are left out.
- **A part is ready when it can look unlike its first game.** Before a part goes in, make one picture with it that nobody would take for the game it came from. If that cannot be done, a choice is still baked in: make it a dial.

## 3. Where the floor is still soft

Do not take these as solved, because they are not.

**A second game was made only from this page** (27 December 2026): [`by-heart/`](../../../../by-heart/README.md), about five minutes, everything Vesper does once. The idea, the look and the story took the time, as they should. These were the holes:

| What was missing | Now |
|---|---|
| New people could walk, wait and touch, but not run, jump or fight | `library/motion/clips.py`: any recorded move for anybody, one word each in `acts` in `hero/folk.py` |
| Putting weight, eyes, face, blows and feet on a person was an afternoon of wiring, and the order matters | `library/parts/person.js`: one call. `hold` joins two people recorded together |
| Every film scene knew Vesper by name | `library/parts/film.js`, and `between`, which films two people so that no back hides a face |
| The helper that turns notes into music was locked inside one piece | `library/parts/song.mjs`, example `by-heart/score.mjs`: four layers in eight seconds |
| `loop.js` showed one empty picture whenever the sharpness changed | Mended at the source |
| A test had to play in real time, so a whole game took many minutes | `loop.turn`: `by-heart/check/whole.cjs` plays all of it in about a minute, in three parts side by side |
| Enemies who take turns and a boss in rounds had been written twice from nothing | `library/parts/foes.js`: only the rules, any look. `by-heart/game.js` runs on it, `library/parts/check/foes.mjs` fights a thousand fights in a second |
| The painted look knew Vesper by name, so light, outline, mist, fading and shadows were written again | `library/parts/painted.js`: give it a painting of the sky and the light follows. Dials for outline, softness, brush, colour. `library/painted/sky.py` paints the sky, free. Proved on a village on a lake, which it turned into three different games |
| Nothing showed how the parts fit into one whole game | `by-heart/build.sh` and `game.js` are the shortest example. Take the wiring, not the look |

**Still missing, the most useful first** (28 December 2026, asked by the owner: *"what lacks for future use?"*). Take the top one the new game needs, make it a part, and prove it by making one more thing:

1. **A person and a real phone, early.** Every check of By Heart had passed when the owner said, after playing, that the last fight glitched and the game suffered. Let somebody play the first fight on a phone in the first days, not at the end.
2. **A test that measures calm in any game.** `by-heart/check/steady.cjs` counts jerks and jumps, but knows By Heart by name. A new game copies it and changes the names at the top; it belongs in the first week.
3. **Meaning in the hands, and an act that grows.** Fighting is ready to take. A game whose main act is something else (building, calming, making, listening) has no part here at all, and the owner's best ideas are of that kind. Proved from outside on 28 December 2026: another AI made *Rainmaker* from this handbook alone (a woman brings rain to a salt desert, three minutes, no fighting). It worked and looked unlike our two games. But the same act came back fifteen times, and a careless pretend player finished in 156 seconds, a perfect one in 171: the shifting wind changed nothing. Test it so: if the careless one does as well, nothing is being asked of the hands. Then change what the hand does, not a number (`lessons/idea.md`). A second test the next day, *The Flying Post* (a daughter sends her father's letters by kite), did ask four different things: steer, hold a height, shelter in time, let go in time. Doing nothing sent 1 letter of 32, a person's hands 32. It scored us 1 of 10 here, because every rule of it was written from nothing. Its other lesson: eight times the same at each stop is still too many, and a fixed clock leaves empty seconds.
4. **A guide in the world.** A lamp in one game, a thread in the other, each built from nothing.
5. **Moving over ground that is not flat.** The camera for it is a part (`trail` in `library/parts/camera.js`); the movement is still inside `step` in `by-heart/game.js`. And shoes: `Plant` keeps a foot from sliding sideways and knows nothing of a slope, so soles sank up to 4.5 cm into a ramp in *The Flying Post*. Until there is a part: after the body is posed, measure its lowest shoe point against the ground and lift all of it by what is missing.
6. **A new hero's clothes and hair.** Body, face, moves, cape and braid are ready. The cut of the clothes is drawn by hand each time, in `hero/folk.py`. Begin with the outline: *look like a heroine* in `lessons/people.md`.
7. **Three small things the same test found.** One finger anywhere on the screen as the control (`input.js` knows only stick and view). A game as one file that opens with a double-click, without a server. And `library/parts/play.cjs`: its phone is only sideways, and it starts up to four browsers at once, too many for a small laptop.
8. **The standards do not stop anybody.** Both outside games read that the look comes first, that every pose is seen from four angles, that a stranger must find the way, and both went past it, because nothing asks. *The Flying Post* also passed its phone test twice while a real finger could not reach the picture: a pretend player must press the screen at a place, not send the event to the game.
9. **Rooms and animals.** Both games are outdoors and full of humans. Only `painting/beasts.js` is a beginning.

What no page can give: whether it is fun. Both games still wait for their first stranger.

- **Some solved things are examples and not parts.** The takeover, the way through the water and the lamp that shows the way live inside `painting/` and know Vesper by name. Reading them saves the thinking, not all of the work. Take one out into `library/parts/` when the new game needs it, as was done with `meet.js`, `fight.js` and `cape.js`, and test it on another body or place.
- **"Better than any other browser game" is the owner's aim, not a finding.** Nobody has put it beside the others yet.
- **No stranger has played it.** Fun, difficulty and the length of the fights rest on pretend players and on the owner.
- **No real phone and no graphics card** was ever measured here, and nobody has judged the sound by ear.
- **The hands do little.** The owner asked if it was special, and the honest answer was: the world, the body and the ending are; holding a button nine times is not. In the next game the meaning should be in what the player *does*. One worked-out idea for that waits in `graveyard.md`, *Not dead, waiting*.
- **Up close many buildings are still plain blocks.**
