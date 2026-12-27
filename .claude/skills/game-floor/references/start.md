# Start here, whatever it is

One page for the first hour of any new project: a game, a picture, a page, a short film, a character, a piece of music. It holds what cost the most to learn and is true beyond Vesper. The rest of the handbook is detail.

**A game?** Read this page, then [from-zero.md](from-zero.md): the way from an empty folder to where Vesper stands, step by step. **Working with the owner of this repository?** [owner.md](owner.md) says how they work and what their words have meant.

## What is already here

| Making | Begin with | Seen working in |
|---|---|---|
| A game | `from-zero.md`, `../SKILL.md`, then `library/parts/` | `skyline/`, `painting/` |
| A still picture with light that moves | One render for each lamp, added together on the page. Blender runs from Python, no window or graphics card needed | `art/one-window/` |
| A world that looks painted, in any colours | `library/parts/painted.js`, a sky from `library/painted/sky.py`. Turn the dials until it looks like nothing we made before | `library/parts/check/painted.html` |
| A quiet page to look at | A painted sky, a mirror of water, one thing that answers a touch | `art/what-the-water-kept/`, `painting/look.js` |
| A person: body, face, clothes, moves | `library/setup.sh`, then `hero/README.md`. New clothes for the same body: `hero/evening.py`, the short example | `painting/hero.js` |
| A whole small game, to see how the parts fit | `by-heart/game.js` and `build.sh`. Take the wiring, not the look | `by-heart/` |
| Another person, whole and moving | `bash hero/person.sh WORK NAME`: builds them and photographs them beside Vesper. Copy `grandmother` in `hero/folk.py`, about fourteen lines. `acts` adds any recorded move, `python3 library/motion/clips.py` lists them | `library/people/` |
| Many people, no models | Real bodies posed, dressed, kept as outlines: `painting/making/shadows.py` | `painting/shadows.png` |
| Wall paintings, prints, posters | `painting/making/graffiti.py`; `library/comic-cover/` for print | `painting/murals.webp` |
| A film inside a page | One table of times, one idea in each shot, a search for the best place: `painting/cape-scene.js`, `painting/why.js` | the ending of `painting/` |
| Light let go into the sky; light that flies home as birds | `painting/lanterns.js`, `painting/swallows.js` | the ending and the cleansing of `painting/` |
| A pose that looks heroic | `painting/making/poses.py` and `painting/check/pose-sheet.cjs`: several versions, four angles, pick by the outline | the landing in `painting/` |
| A great moment: something takes him, he vanishes, he breaks out | *A second of power* in `lessons/bodies.md`, then `painting/surge.js`: a painted sun, a flower that opens and shuts, a dark that cracks | `painting/` |
| A power that makes people say "wow" | *Dash is so close to it* in `lessons/movement.md`, then `painting/deep.js` | `painting/`, after the fifth win |
| A fight, a throw, a counter | `bodies-and-fights.md`; `library/motion/look.py` to look through thousands of recorded people | `painting/` |
| Cloth, a cape | `library/parts/cape.js`, for any body: a cheap net, a fine pleated sheet drawn through it | `painting/` |
| Closing the page and coming back | `library/parts/keep.js` | `painting/keep.js` |
| Music and sound | `library/cozy-tracker/` to write it, `library/game-audio/` to judge it | `skyline/score/` |
| Story pages, a storyboard | `library/storyboarding/`, `skyline/comic.js` | `skyline/` |
| A website or an app screen | `library/aesthetic/` before, `library/anti-slop/` after. Nothing of this kind has been built here yet, so expect to learn | none |

Anything else: say which part is missing, look in `toolbox.md`, and only then search, for that one thing.

## The owner's eye

- **Beauty decides.** If it does not make the picture more beautiful, it stays out, however useful it is.
- **Character first**, then world. A face is judged close up and tiny.
- **What the owner says when it fails:** "messy", "unclear", "vague", "blocky", "erratic and random", "boring", "villain", "too cute", "weird". The table at the end of `owner.md` says what each one meant and what cured it.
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
7. **When the work has changed shape, go through the shelf again.** What was read for the last version was read with other questions. Three ideas at most: *Go back to the shelf* in `lessons/how-we-work.md`.
8. **Show, ask one precise question, and write down the answer as a rule** in `lessons/` the same day.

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
| Every line, four times | Wrote the words before asking what the story is about, then mended them one by one | One sentence from the owner first. Then all lines in one go (`lessons/story.md`, last part) |
| Trust | Said "fixed" after a few lucky runs | Repeat with other luck, and say what was not checked |
| Trust | Said "everything is in the handbook" when it was not | Compare with the whole list of what was asked before saying it |
| Four rounds on one scene | Drew the great moment before saying who does what to whom, then added effects | One sentence first. Then one big simple shape with strong contrast, and let him lose before he wins |
| Trust in the picture | Cured stutter by dropping the sharpness in one jump | Quality may change only in steps nobody sees (`library/parts/sharp.js`) |
| Days of "something is off" | Polished poses on a body with narrow shoulders, big stiff hands and no punch | List what the body cannot do, and measure it, before posing it |
| Every blow, three times | Invented moves and fingers | Recorded people. They were in our own files |
| Days of better poses in fights that still felt off | Looked at the poses, never at the gap between the two bodies. The middle blow missed by 15 cm, the worst by 80, and his foot slid when he ran | Where two things touch, measure it in centimetres: fist and body, hand and edge, foot and ground |
| Every start, stop and turn, since the first version | Filmed the vaults and flips, never the dull moves. He ran backwards when pulled round, and nobody had seen it | Film everything he can do, the dull things first (`painting/check/moves.cjs`), and let a test count it (`painting/check/slide.cjs`) |
| Good work locked inside one game | Contact, weight and footwork were written into Vesper with his bones and his names | Take a solved thing out as a part and prove it on another body the same week. That test found a fault Vesper had too: a straight arm at a high head falls short |
| Half a second of a doll, for days | Filmed every blow he gives, never one he takes. The recordings that fixed it were already here | Film both sides of everything, and past the end of the move. Look in your own library before searching |
| Two rounds of camera work | Filmed round a problem, a boss twice the hero's size | At the third repair, ask what makes it hard, and remove that |
| Tools rebuilt or nearly lost | Left them on the machine that gets wiped | A tool used twice goes into the repository the same day |

## Before showing it

- Look at every picture yourself first, small and in grey as well (`scripts/value.py`).
- Phone upright and sideways. Start again after the end: old state hides there.
- Words off the picture, nothing on top of the face, nothing always on the screen that could go.
- Say what is made here, what is borrowed and under which licence, and what nobody has tested.

## This kind of machine

A cloud machine without a graphics card, wiped between visits. So:

- `bash library/setup.sh WORK` puts Blender, the picture tools and the mesh packer on it (tested from nothing).
- Save to GitHub the same day. Whatever is only on the machine is lost, your own test scripts as well.
- **Showing it:** a private Claude page takes the whole built folder, many files at once, and keeps its address. Afterwards send only the files that changed. Say so when the page is newer than the main version, and compare the two after merging (`diff -rq`).
- **Blocked websites:** many game sites do not open from here, and some turn machines away even when allowed. `toolbox.md` lists them. GitHub and Hugging Face files mostly open. Ask the owner once, for all of them together.
- After an interruption your local servers are gone. Look there first when every test fails at once.
- Long checks: split them and run three or four side by side. A whole playthrough can start from any fight (`painting/check/play.cjs`).
- Three or four browsers at once is the limit. 3D runs at a third to half of real speed: wait for a state, never for seconds.
- `node scripts/look.cjs` photographs any page, at any size, after any steps. `scripts/sheet.py` puts the pictures on one sheet, so one look judges them all.
- When a test moves the camera by itself, the shaders must be told as well, or colours go wrong in the picture and not in the game.
- Work can be judged here for looks, rules and errors. Never for sound by ear, real speed or fun. Those need a person and a phone.
