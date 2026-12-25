# Start here, whatever it is

One page for the first hour of any new project: a game, a picture, a page, a short film, a character, a piece of music. It holds what cost the most to learn and is true beyond Vesper. The rest of the handbook is detail.

## What is already here

| Making | Begin with | Seen working in |
|---|---|---|
| A game | `../SKILL.md`, then `library/parts/` | `skyline/`, `painting/` |
| A still picture with light that moves | One render for each lamp, added together on the page. Blender runs from Python, no window or graphics card needed | `art/one-window/` |
| A quiet page to look at | A painted sky, a mirror of water, one thing that answers a touch | `art/what-the-water-kept/`, `painting/look.js` |
| A person: body, face, clothes, moves | `hero/README.md`. New clothes for the same body: `hero/evening.py`, the short example | `painting/hero.js` |
| Many people, no models | Real bodies posed, dressed, kept as outlines: `painting/shadows.py` | `painting/shadows.png` |
| Wall paintings, prints, posters | `painting/graffiti.py`; `library/comic-cover/` for print | `painting/murals.webp` |
| A film inside a page | One table of times, one idea in each shot, a search for the best place: `painting/cape-scene.js`, `painting/why.js` | the ending of `painting/` |
| Light let go into the sky; light that flies home as birds | `painting/lanterns.js`, `painting/swallows.js` | the ending and the cleansing of `painting/` |
| A pose that looks heroic | `painting/poses.py` and `painting/pose-sheet.cjs`: several versions, four angles, pick by the outline | the landing in `painting/` |
| Music and sound | `library/cozy-tracker/` to write it, `library/sound-effects/` and `library/game-audio/` to shape and judge it | `skyline/score/` |
| Story pages, a storyboard | `library/storyboarding/`, `skyline/comic.js` | `skyline/` |
| A website or an app screen | `library/aesthetic/` before, `library/anti-slop/` after. Nothing of this kind has been built here yet, so expect to learn | none |

Anything else: say which part is missing, look in `toolbox.md` and `hunt.md`, and only then search, for that one thing.

## The owner's eye

- **Beauty decides.** If it does not make the picture more beautiful, it stays out, however useful it is.
- **Character first**, then world. A face is judged close up and tiny.
- **What the owner says when it fails:** "messy", "unclear", "vague", "blocky", "erratic and random", "boring", "villain", "too cute", "weird". Each has a cure in `lessons.md`; search for the word.
- **What was loved:** painted evening skies, one warm light in a large dark, still water, gold in the seams, print and comic ink when something happens, figures behind lit glass.
- **Soft is not blurred.** Painterly means chosen edges and few tones, never a filter.
- **Meaning is felt, not explained.** No legends, no icons, no lecture. Yet not everything must mean something: some things are only there to be beautiful.
- **Classy is fewer pieces, better cut.**
- **A reaction to a real picture beats every written taste guide.** Two pictures side by side get a clear answer; a description gets a polite one.

This is a beginning, not a style to repeat. A new project gets its own look.

## The first day

0. **Walk through `graveyard.md`.** Five minutes. The idea may already lie there, with the reason.
1. **One sentence:** what will somebody feel, and what will they tell a friend? If any other hero, brand or title could stand in it, the idea is not there yet.
2. **Ask three things, once:** the feeling, who it is about, a few works the owner loves.
3. **Take from the table above.** An hour of reading here replaces the days it took.
4. **Two or three real pictures of the look, side by side,** made in the medium itself. The owner points. Nothing is built around a look or a face before that.
5. **The smallest whole thing.** Beginning, middle and end, a minute or two, all at final quality. Then more.
6. **Look at it as a stranger would,** at their size and their speed. Fix the weakest part, not a little of everything.
7. **When the work has changed shape, go through the shelf again.** What was read for the last version was read with other questions. Three ideas at most: *Go back to the shelf* in `lessons.md`.
8. **Show, ask one precise question, and write down the answer as a rule** in `lessons.md` the same day.

## The mistakes that cost the most

| It cost | The mistake | Instead |
|---|---|---|
| A whole version | Built first, searched for tools later | They are here. Read first |
| A whole version | Built a world around a hero nobody had approved | The hero, then the world |
| Many rounds | Polished an idea that was flat | Change what it *is*: another dimension, another verb |
| Many rounds | Drew people from balls and tubes | Real body data and recorded moves, under one style |
| An idea thrown away | Took a bold idea from paper to finished without a picture | One picture in the first hour. The boldest idea was "messy" in its first real one |
| A scene thrown away | Read "the first scene" as the wrong scene and built it | When a request can mean two things, show a picture of each |
| Most of the beauty, unseen | Everything beautiful was in places nobody looked | Pictures from a real run, not posed ones |
| Clothes that looked torn | Looked good up close, broken at the size people see | Judge the version, distance and screen the player gets |
| Several rounds | Beautiful, but wrong for the theme | The verb, the biggest moment and the ending must say the same thing. Save the biggest picture for last |
| Several rounds | Trusted tests that passed | Tests prove that it works. Only pictures and people say whether it is good |
| Nearly the original | Changed a finished work in place | Every new version in its own folder, and compare before merging |
| A villain nobody remembered, and three rounds after that | A mask, a silhouette, then an ink shape with a face | A hero who went wrong: the same body and care, and the evil as something that happens to him |
| Several rounds | Corrected a pose number by number, from one angle | Four versions, four angles, one sheet. Pick, then refine |
| An effect thrown away | Invented a new effect for a word the owner used | Ask which effect the work already has that they could mean |
| Trust | Said "fixed" after a few lucky runs | Repeat with other luck, and say what was not checked |

## Before showing it

- Look at every picture yourself first, small and in grey as well (`scripts/value.py`).
- Phone upright and sideways. Start again after the end: old state hides there.
- Words off the picture, nothing on top of the face, nothing always on the screen that could go.
- Say what is made here, what is borrowed and under which licence, and what nobody has tested.

## This kind of machine

A cloud machine without a graphics card, wiped between visits. So:

- Save to GitHub the same day. Whatever is only on the machine is lost.
- Three or four browsers at once is the limit. 3D runs at a third to half of real speed: wait for a state, never for seconds.
- `node scripts/look.cjs` photographs any page, at any size, after any steps. `scripts/sheet.py` puts the pictures on one sheet, so one look judges them all.
- When a test moves the camera by itself, the shaders must be told as well, or colours go wrong in the picture and not in the game.
- Work can be judged here for looks, rules and errors. Never for sound by ear, real speed or fun. Those need a person and a phone.
