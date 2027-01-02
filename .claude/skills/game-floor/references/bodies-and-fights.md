# Bodies, poses and fights

Everything learnt about fight scenes, superhero poses, anatomy and proportions, in the order to use it. One page to open before making or judging a hero or a fight. The stories behind the rules are in `lessons/bodies.md` and `lessons/fights.md`; the searches, with what was turned down, are in `toolbox.md`.

## 1. The body first

A pose cannot rescue a body. Check these before posing anything.

| | A real man | Drawn heroes | Vesper, measured 25 December 2026 |
|---|---|---|---|
| Height, in heads | about 7.5 | 8 is the ideal figure, 8.5 the heroic one | **about 7**, without his hair |
| Shoulders | about 2 heads (by height) wide | about 3 head-widths, sometimes more | 2.5 head-heights, a bit over 3 head-widths |
| Hip joint, share of height | about half | the extra length goes into chest and legs | 54% |
| Hand, share of height | near 11% | the same | 10.4% |

- **Seven heads, chosen by the owner** on 26 December 2026 from three real pictures side by side: 6.4 as it was, 7, and 7.5. The large head kept his face readable but was part of what once made him "too cute". One number in one place: `HEAD` in `painting/making/pack-hero.sh`, done by `hero/head.py` (.91 is 7 heads, .85 is 7.5). Decide it before the clothes, and tell `library/parts/meet.js` when a head gets smaller, or fists stop short of it.
- How it was measured: chin and eye line from his own mesh; the eyes sit half way up a head, which gives the skull under the hair. So it can be off by about 0.3 of a head.
- Shoulders 12% wider and hips 11% narrower improved every pose at once.
- Hands: 17% too big was enough to look weird. Palms face the thighs, thumbs forward. Take fingers from recorded hands (`hero/hands.json`), never invent them.
- **Muscles work:** the arm swells when it bends or strikes, the thigh when he crouches. Done while the game runs, so the hero's file does not grow (`strain`, `flesh`).
- **A body that grows:** lean at the start, 5% more with every lotus (`GROWN` in `painting/look.js`, `bulk` in `painting/game.js`). Why and how: `lessons/bodies.md`.
- After changing a body, check its clothes for bumps, and limbs for passing through each other (`painting/check/touch.py`).

Sources: [body proportions](https://en.wikipedia.org/wiki/Body_proportions), [ImagineFX on heroic figures](https://www.pressreader.com/australia/imagine-fx/20160422/282368333813293).

## 2. The pose

- **Look at the outline first,** from the camera that will show it, small, from four angles.
- **Vesper and Umbra stand like men:** hips level, feet as wide as the shoulders, back straight, toes not pointed, hands half closed. One exception, chosen by the owner: at rest Vesper's golden hand is open and low, away from the body, because it is what makes his shadow his own. This beats the older rule of tilting hips against shoulders, which made them look feminine.
- **No twins.** Get the difference from one foot forward, turned shoulders and different arms, not from the hip.
- One long line through the body. Two poses that look alike are one pose.
- Limits: elbow 10 to 152 degrees and never locked in a blow, wrist under 50, up to 62 only in a slow gesture where the palm has something to show. Chest turns before the head does.
- A fist only when he means it.
- Two corrections of the same pose: change the idea, not the pose.

## 3. The blow

- **Real athletes beat invented moves.** Cut from recordings (`library/motion/recordings.py`). Trained people hold the end of a kick, which is why those are the best poses in the game.
- **Three pictures:** wind-up, contact 0.125 s after the blow starts, follow-through. Hips lead, then chest, then arm.
- Bring him to where the blow lands, and draw him there at once. Then steer the fist or foot the last few centimetres onto the body (`library/parts/meet.js`), and count them (`painting/check/contact.cjs`).
- **On the ground, whoever is hit keeps his feet on it.** Poses drawn for the air float.
- **The one who is hit sells it,** and must already be bent in the picture where time stands still. Straight blow: folds. From the side: the head goes first. From below: stretched off his feet.
- **The hero takes blows as well as he gives them.** Light: he stumbles back on real steps and gets his fists up. Heavy: over backwards on his hand and up. Never thrown into the air to hang there. The player can jump or dash out of both. How: `lessons/fights.md`.
- Nothing on top of the contact: no word, no afterimage.
- **On the ground, both feet stay on the ground.** In the air, take the legs from a jump and the fists from the boxer.
- **Two people who touch must be recorded together,** and their hands locked while it plays.

## 4. The fight

- **Blows come in chains of two or three,** each landing before the body has recovered from the last.
- **Nothing twice in one fight.** Do not write chains down: write openers, middles and ends, and always take the one not used for longest (`plan` in `painting/game.js`). It needs more kinds than the longest fight has blows, here over thirty. Throws and other showpieces rarely.
- **His face is always visible.** When darkness takes him, and only then, his clothes turn red and his eyes glow; face and neck stay. As a black shape between black enemies nobody could tell who struck.
- **Film it from the side of the two of them.** From behind, his back hides his fist. Pull back while he swings somebody, or the man flies through the camera. Whoever is kicked away stays in the picture until he lands; if only one can stay, it is the hero.
- **Nobody stands inside anybody.** Everyone keeps an arm's length, more while he reels, and the others make room while he holds one of them.
- **Use the place.** *Sleeping Dogs*, the owner's reference, is remembered for three things: taking hold of people, using what stands around, and counters. We have the hold and throw, walls and other men to throw them into, the counter, and a push kick into a wall close behind him with a last blow there (`wallBy` in `painting/game.js`, `J.slam` in `painting/shades.js`). Not yet: objects such as railings, windows or a parked car. (Known from summaries of articles; the articles refused us.)
- **A boss is what he does, not his size.** Umbra starts sooner, stops the blow, and hits further. A block must open something. Teach the way through on weaker men first.
- **Nobody ever stands like a photograph.** Enemies get a new pose in every picture, and whoever waits for the next blow staggers. A freeze on a blow is counted in real time, or slow motion stretches it.
- Fighters keep their fists up when somebody is near, do not turn their backs, and get up after a fall.
- **Length of the fight with Umbra,** by pretend players: about 25 s when skilled, 50 s in the middle, 70 s when slow. The owner has not said yet whether that is right.

## 5. How to check it

| Question | Tool |
|---|---|
| Is the pose good? | `painting/check/pose-wall.cjs` (all, plain light), then `painting/check/pose-sheet.cjs` (the game's own paint, last word) |
| Do limbs pass through each other? | `painting/check/touch.py` |
| Does he come alive when left alone, and stop when needed? Do face and eyes change? | `painting/check/alone.cjs`, `painting/check/faces.cjs` |
| Are other people right, and do their hands arrive? | In motion `library/parts/check/people.cjs`; painted, in stills, `painting/check/folk.cjs` |
| Does the blow land and read? | `painting/check/hits.cjs`, with `THROW=1` (a throw), `KICK=1`, `COUNTER=1`, `PARRY=1`, `DODGE=1` or `WALL=1` (a wall close behind him) |
| Is one blow a good pose? Does a blow come back in the same fight? | `painting/check/blows.cjs`; `painting/check/repeats.cjs` |
| Does the fist reach the body, in centimetres? | `painting/check/contact.cjs` |
| When he is hit: how does he take it, does he hang, does anybody stand inside him? | `painting/check/hurt.cjs` |
| Does the foot he stands on slide? Does he face the way he runs? | `painting/check/slide.cjs` |
| Do all his leaps look good, at the speed a new player has? | `painting/check/leaps.cjs` |
| Do his hands meet the edge? | `painting/check/moves.cjs`, with `NTH=1` to `5` for another way over and `CAPE=1`; `dash` and `roof` for the two dashes; `turn`, `stop`, `start`, `land` for his footwork |
| Can he get stuck or into a wall? | `painting/check/roam.cjs` |
| How long and how hard is a duel? | `painting/check/duel.cjs` |
| Do the enemies hang, jump or spin? | `painting/check/shades-check.cjs` |
| Is the cape on his back? | in flight and on slow phones `painting/check/cape-air.cjs`, when he leaves `painting/check/cape-check.cjs`, on another body `library/parts/check/cape.cjs` |
| Power-up, cape, ending | `painting/check/moments.cjs` |

Look at still pictures in a row. At full speed every one of these faults hid. Hanging is the other way round: no still picture shows it, only the count does.

## Hands, other bodies and touch

Learnt on 27 December 2026. The reasons are in `lessons/bodies.md` and `lessons/people.md`.

**A hand that does something.** Say three things: where the palm looks, where the fingers point, how far each finger closes. The forearm turns first and the wrist gives the rest. Begin and end in the resting pose.

**Another body.**
1. A real shape of that age and build (`WHO` in `hero/folk.py`), never the hero scaled.
2. Put a recorded move on it as turns of the bones, and correct for the angle its arms and legs have at rest. Copying positions would bend them wrongly.
3. Scale the way it travels by the length of its legs, and set the height by its own lowest foot. Otherwise it floats, or its feet slide.
4. A long skirt follows the hip at the top, the thigh on its own side below, and the shin under the knee. A belt takes the movement of the skin under it.

**Two people who touch** (`library/parts/touch.js`).
1. Take two who were recorded together, and measure which places come nearest to each other, picture by picture. That says which hand rests on what, and when.
2. If the arms are too short together, one comes nearer over the ground first. Never stretch an arm. Count the hand's length only when the hand lies along the arm: a palm laid on a sleeve adds nothing.
3. Hand to hand: meet at a place both can reach. Hand to body: aim at the clothes, not at the bone inside.
4. Turn the palm, reach, and repeat about five times, because each turn moves the hand a little. Then close the fingers.
5. A hand that rests stays where it was laid: remember the spot on the arm. The nearest spot changes sides when somebody stands up, and the hand jumps.
6. Work the correction out anew in every picture. One that builds on the last one feeds on itself, and she walked right into him.
7. Ease once, outside the loop. Eased in each of five rounds, a hand lets go with a jerk.
8. **Bodies take up room.** A recording of an adult and a child puts two adults inside each other. First come near enough to reach, then step apart, in that order: the other way round, the two rules undo each other. Elbows count, too.
9. **Who is as tall is held by the arm.** Round a child's back an arm goes from above; round the back of an equal it would go through the chest.
10. A hand lets go at once, a body needs a second to stand elsewhere again. Turn a palm by equal steps of angle, and push a hand aside with a spring, or it flips and snaps.
11. Measure in motion. Every still was perfect while most of these faults were there. Now: at most half a centimetre from hand to skin, no arm more than 2 cm into the other, `library/parts/check/people.cjs`. And look from behind as well: from the front, his arm through her back was hidden.

### A face that acts

Do not sculpt expressions. They are mixed from ready muscle movements that fit every MakeHuman body, whatever its age.
1. The recipes are `UNITS` in `hero/human.py`: warm is a quarter-closed eye, raised inner brows and a small smile. A new one is one line.
2. Half strength for quiet feelings: brows and lids say more than the mouth. Sorrow is raised inner brows, a little lid and the corners down.
3. Whatever is drawn on the face (brows, the line of the mouth, a beard) must take the movement of the skin under it. If the eyes were made larger, the lids need the same change, or they do not close.
4. Play them with `library/parts/mood.js`, and give each person something to look at with `eyes.js`.
5. Look at every expression on every face, side by side: `painting/check/folk.cjs`, `woman:wait_woman:.3:sorrow@20`, height `face`. Numbers cannot see a green face; a picture can.

### Still to know

**A trap when photographing them:** the game keeps the glow where a picture keeps how solid a thing is, so everybody came out black. `painting/check/folk.cjs` handles it.

**Not proven yet:** the four people and their touches run on the example page, not in a game. Vesper's clothes are finished as they are: smooth, no creases (`graveyard.md`).

## Over things and through the air

- **A flip is not a pose that spins.** One curled pose turned by code looks like a toy. In a recording the arms throw first, the head looks for the ground, and the body opens before the feet come down.
- **The game carries him, the recording only turns him.** Take the travel and the rise out of the clip. Keep its going down only for a roll.
- **Line up one moment with the world:** the hand on the edge, the foot on the wall, the hands on the floor. Work out how long until he gets there and start the clip that much before it (`TRICKS` and `vault` in `painting/game.js`).
- **Then lay the palm on the edge** by raising or lowering all of him by what is missing, in over the last fifth of a second and out over the next third (`grab`). Under a metre at this speed nobody sees it. A hand beside the edge everybody sees.
- **Round a post:** both hands on it, one above the other, the body out level like a flag, in three beats and never one still pose (`library/parts/swing.js`).
- **The moves in between are half of parkour:** setting off, stopping, turning round, getting up. Each needs a body, not only a speed (`footwork` in `painting/game.js`).
- **Never the same way over twice in a row,** for blows, vaults and flips: seven ways over a thing. Not for the plain jump: there it only looked as if his legs did not know where to go (`lessons/movement.md`).
- **Judge every move with the hero as he is on the first street.** He is slower there, and a move that needs more speed never shows.
- **He goes over what he runs into.** Anything up to about two men high, without a button, but only if he is running at it.
- **Somebody who falls while running falls head first,** stretched out, the steeper the faster. The roll then follows by itself. Falling straight down he comes feet first, for the landing.
- **Along a wall he runs nearly upright,** leaning out about 45 degrees, and leaps off the corner where it ends.
- **Off a wall he goes backwards,** and turns round in the second half. Flipping forwards away from a wall has no push in it.
- **A kick may end with him kicking himself off.** His foot is on the enemy anyway: he goes backwards over from it and lands facing him. Only after a foot. After a throw there is nothing to push against.
- **Whoever dodges goes over sideways,** not sliding.
- **A dash is a move with a beginning and an end,** not a speed with one flat pose. On the ground one low stride that runs on; in the air shut, one turn, thrown open; at an enemy the fist already back (`blade`, `lance`, `charge` in `painting/making/poses.py`). His copies stay behind him.
- **End the clip facing the way he goes.** A side flip ends a quarter turn round. Take that out little by little over the whole clip.
