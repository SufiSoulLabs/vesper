# Anatomy: the handbook for bodies that look true

Made on 27 December 2026 for the owner's words: *"when we make AI movies they'll be based on characters sketches by AI. The anatomy must be very good."* It also serves any game or picture with a person in it.

**It is measured, not remembered.** Sizes come from 6,068 people, joint limits from 674, each with its source beside it. Where something is our own experience or a guess, it says so. Where we found nothing, it says that too: do not fill the gap with a number from memory.

![](proportions.png)

## Start here

| You want to | Open |
|---|---|
| **Make a character for a film, from sketch to shot. The list of 21 checks** | **`ai-films.md`** |
| Know how big, wide, thick anything is; tall, short, lean, heavy; children | `proportions.md` |
| Know how far something bends and what moves with it; weight; walking | `joints-and-movement.md` |
| Draw or check a hand or a foot | `hands-and-feet.md` |
| Draw or check a face; expressions; age; the uncanny | `face.md` |
| Know what shows under the skin and how it changes with the pose | `surface.md` |
| **Lay real people's measures over a sketch** | `python check.py ruler PICTURE OUT.png man TOP SOLE MIDDLE` |
| Test marked points, or compare two pictures of one character | `python check.py` prints how |
| A plain true body to draw from or give to a picture model | `body-man.png`, `body-woman.png`, `hand.png`; `draw-body.py` draws the two bodies again |

## If you only read ten lines

1. 7 1/2 heads high. 8 is a hero.
2. Eyes halfway down the head.
3. Hand 8/10 of the head; foot longer than the head. Nearly always drawn too small.
4. Wrist level with the crotch, fingertips mid-thigh.
5. Men and women differ in width, not in height of anything: shoulders to hips 1.48 and 1.27.
6. Weight changes flesh, not wrists, hands and head.
7. Knees and elbows stop at straight. A thigh goes back only 17 degrees.
8. An arm above horizontal lifts the shoulder; a turned palm turns the forearm.
9. The more real the skin, the less you may bend the sizes.
10. Look at every part enlarged, one by one. A beautiful picture proves nothing.

## How the checker was tested

- On the survey's own people, 14 measures each: 95 of 100 collect at most three marks "RARE", more than half none. So **four or more means redraw**; one to three may simply be somebody. These are the same people the ranges come from, so strangers will do a little worse.
- On an invented bad body with typical faults (big head, long legs, small hands and feet): ten marks.
- On `body-man.png`: one mark (the ears were counted into the head).
- **Not yet tried on a real AI sketch, nor on photographs.** The points are marked by eye: by a person, or by an agent looking at the picture. Do that carefully; it decides everything.

## What is weak

- **Children**: only heads high at two ages and the leg share. **Old bodies**: joints and muscle, no sizes.
- **Soldiers are fit and 17 to 58.** Very thin, very heavy and old people are missing. Origin changes proportions; the survey mixes all.
- Hip turning, chest turning and toes: no free source found. Lower back: summary only.
- Faces: three groups measured, and small ones.
- Hair, teeth, skin colour, bodies with a disability, pregnancy: nothing yet.
- The way to work in `ai-films.md` has not been through a whole film.

## Where the pieces come from

| Piece | Source and terms |
|---|---|
| Body sizes | ANSUR II, US Army 2012, public release, [Penn State Open Design Lab](https://www.openlab.psu.edu/ansur/). Only our sums are kept here |
| Joint limits | [CDC](https://archive.cdc.gov/www_cdc_gov/ncbddd/jointrom/index.html), Soucie and others 2011. The page asks that its data serve health statistics; we quote averages with their source |
| Muscles, bones, expressions | Duval, *Artistic Anatomy*, 1905 printing, out of copyright in the USA. Its remarks on "races" are of its time, partly wrong, and left out |
| The bodies and the hand in the pictures | Drawn from [MHR](https://github.com/facebookresearch/MHR), Meta, Apache 2.0, set by us near the survey's middle man and woman, faces smoothed away. Credit it when you pass the pictures on |
| Everything else | linked where it is used |

`numbers.json` is written by `measure.py`; never edit it by hand. When a page here turns out wrong, rewrite the line, do not add a second one under it.
