# Fights

## "Atleast in browser games no one can have better fight scenes, human anatomy, and superhero poses better than us"

The owner named *Sleeping Dogs* as the fights to learn from. What we took: blows come in chains, the body answers the blow it got, and you see it from the side.

- **Recorded athletes beat blows we invent.** Every cross, hook, uppercut and kick now comes from a real person. We had redrawn ours three times and they still looked made up.
- **A boxer's legs stand on a floor.** Put him in the air and they look parked. Take the legs from a jump, the fists from the boxer, and tip the whole body into it.
- **The one who is hit sells the blow.** Straight blow: folds. From the side: the head goes first and drags the shoulders. From below: stretched off his feet.
- **Two or three blows, not one.** Each lands before the body has recovered from the last.
- **End a chain in the way it was going.** The last blow used to turn into the same overhead smash every time. Now a sweep ends with him on his back and a fist into the floor beside him, a hook ends as a hook.
- **The takedown is the strongest moment on foot:** punch, leg swept away, flat on his back, fist down. The fist stays down for .62 s, or it was never seen. Only against a figure on two legs.
- **On the ground, punch from a planted back foot.** Recorded straight and low body punches did more than any flying one.
- **What falls once must rise once.** A clip that plays in a loop laid Umbra down a second time. Falling and getting up play once and stop on their last picture (`shades.js`). Look at whoever *survives* the new blow, not only at the last one beaten.
- **Give him a moment after winning.** Feet wide, chest open, fists low, a look over the shoulder, until the player moves.
- **Move the camera to the side of the two of them.** From behind his back he hides his own fist. Not when reduced motion is asked for.
- **Black needs a light wall.** We darkened the houses behind him so that their windows would not distract. That was right for his light coat. When his coat turned black, black fought black on dark red and his legs were gone. Now the wall behind the two of them turns one warm colour, like the panel of a comic (`stage` in `painting/look.js`, `uStage` in `game.js`). It is there from the first blow, follows both of them and fades when it is over. It is only a colour in a shader that ran anyway. For another game: `LightWall` in `library/parts/fight.js`. After every change of costume, film a fight against a wall again: `WALL=1 node painting/check/hits.cjs PORT OUT 2 man game`.
- **Film every fight on an upright phone as well.** The owner plays there. Tuned on a wide screen, the view cut him off at the edge in the first blow, and after a big kick only his boot was left. An upright phone is narrow, and beside a wall there is no room to step back. So the lens looks where the two of them really are and opens as far as it must, at once for him, softly for the other one (`need` in `painting/game.js`). `PHONE=1 node painting/check/hits.cjs PORT OUT 3 man game` now says who is outside; Vesper never may be. 0 of 72 pictures since.
- **Nothing on top of the contact.** The word KRAK! and the afterimages covered the very moment they were for.
- **Fix the body before the pose.** His shoulders were too narrow and his hips too wide for a hero, so every pose looked weak. Shoulders 12% wider and hips 11% narrower improved all of them at once, and took half the depth off two of the overlaps.
- **A new body needs its clothes checked.** Muscle showed through the coat as two little points. Smoothing from point to point leaves them, because the mesh is densest there. Smooth by distance (`iron` in `hero/vesper3.py`).
- **Same numbers after a change means the change did not run.** A setting was lost between two commands and I judged the same picture twice. Settings belong in the build script.
- **Two poses that look alike are one pose.** Rising and floating were twins, both straight. One knee up, and fists for one, open hands for the other.

## About the last blow

- Hold the enemy's death back until the picture is over. Sparks hid the hero for months; delaying the burst by half a second solved it without removing one spark.
- Order in Vesper since 27 December 2026: the picture holds for a quarter of a second, the burst goes on in slow motion, and the painting flows back from the spot where the blow landed, in about a second and a half (`J.wash` in `painting/shades.js`). Only for a last blow, so it stays special, and not for Umbra, whose ending is his own. The first game, `skyline/`, has one frame in ink and one comic panel there; the points below about paper and layers belong to that one.
- Draw only the people and leave the rest as paper. Put them on their own camera layer. Anything far away is background, and that is all the shader needs to know.
- Look from behind his shoulder on the sunlit side, so he is big, and test for walls before choosing.
- Everything stands still but the cloth.
- Move the camera and you must also move the eye that the shaders use. The skin turned pink because they still had the old one.
- "Stop the world" must be a switch, not a short countdown. On a slow machine the countdown ran out between two pictures and the enemy died early.
- With reduced motion switched on there is no flash, cut or hold. The painting still flows back.
- **If the player starts something new, the return stops at once.** Otherwise an old ending runs into the next fight.

## Many enemies, one at a time
A pack feels like a crowd but stays fair if they take turns: everyone circles, one (later two) may strike, and the view and the warning follow whoever is about to. Give each its own place round the hero and keep them pushed apart.

## A boss must be seen, sized and announced
Black on black at twice the size was no boss. What worked: an edge and embers that glow, more than twice his height, an arrival of its own (quiet, a fall, one knee, the water thrown back), and a cut to a camera at its feet.

## Look at the fight from the player's view
A chase camera puts the hero exactly in front of whoever he fights. Turn the view a little to one side while an enemy is out.

## Length comes from kinds, not repeats
To make it longer the owner asked for new kinds of enemy in a climbing order, not more of the same. Let the last fight of each kind bring in the next.

## A trail must travel with him
Coloured copies left standing after a dash end up behind a chase camera, where nobody sees them. Let them chase him at a little less than his speed (.80) and drift to the sides. Do not move a copy in the picture it was made in, or it runs ahead of him. Draw them before him without writing depth, so they never cover him.

## The place fights too

With a wall within six metres behind the enemy, the last blow becomes a push kick into it. He hits it, it cracks, Vesper follows with one more, and he slides down to sit.
- Not twice in a row, and the word for the wall must be gone before the word for the blow.
- Cracks are ink with a thin pale edge. Ink alone cannot be seen on a dark wall. Never gold: the building is not the kintsugi, he is.
- Whoever sits against a wall gets up from sitting. Our recording starts flat on the back, and he lay down into the wall first.
- Film it with `WALL=1 node painting/check/hits.cjs`.

## Fair fights

- **A crowd fight stays fair when few may attack.** God of War gives out a limited number of turns, and only to enemies the player can see. Vesper already does both (`F.atOnce`, `seen`). Not done yet: knocking a beaten enemy towards the middle of the picture, and an arrow for a threat behind you.
- **Easing the attacks after two hits did nothing.** Longer warnings and fewer attacks for a while: 156 hits against 150 without, 24 games each. Taken out again.
- **The first shot from out of sight goes wide.** The idea is from BioShock. Beginners were hit from out of sight 28 times instead of 45, twenty games each. All hits together stayed the same, 98 and 95. So it is probably fairer, and not easier.

## The body that is hit must be where the blow is
- **A last kick to the head turned nobody's head:** every last blow folded him forward, so the foot went over his back. Now a blow to the head turns the head first (`TOOK` in `painting/shades.js`), and only then he flies.
- **Every blow has its own distance** (`FAR` in `painting/game.js`). A high kick needs a third of a metre less than a low one with the same leg.
- **Two answers to an attack, by turns:** turned away with the forearm, or it goes over him and he comes up out of his knees into an uppercut. Two kicks on one leg, ribs then head, are worth more than two different kicks: the foot does not come down between them.
- Look at one chain: `START=5 node painting/check/hits.cjs PORT OUT 1 man 1 0`. The numbers are the order of `STANDS`.

## An enemy must never hang
"The enemies I meant. They hang." Five causes, all found by following every enemy picture by picture (`painting/check/shades-check.cjs`):
- **Poses 14 times a second on a body that glides 60 times a second.** In nearly half of all pictures the body moved and the arms and legs did not. Drawing on twos needs the body to step too. Now enemies are posed in every picture; it cost nothing we could measure.
- **The freeze of a blow was slowed down by the slow motion.** .045 s became a sixth of a second, and the pose after it hung as well. Count a freeze in real time.
- **A pose that ends before the next blow comes.** Whoever waits for a blow staggers.
- **Two poses taking turns at a limit** (flying, floating, flying). While he only follows, keep a pose at least a quarter of a second.
- **Pushed out of a wall in one picture.** Let the drawn body slide there, and limit how fast it can turn.

Ask which shadows are meant when somebody says "the shadows": on the ground, or the enemies. We measured the wrong ones first.

## The fist must arrive (26 December 2026)

"Atleast in browser games no one should be able to have better combat, anatomy, poses, and parkour better than us." We looked for more moves and needed none. What was missing was contact.

- **Measure the gap.** `painting/check/contact.cjs` counts the centimetres between fist and skin in the picture where a blow lands. On the ground the middle blow missed by 15 cm and the worst by 80. We had looked at strips of these blows many times and never counted. Now 3 and 9.
- **Steer the last twelfth of a second** (`library/parts/meet.js`): two bones are bent so the fist lands on the head, chest, belly or shin it was meant for, and the body steps in for the rest. Big studios call it motion warping. A recorded move cannot know where the other one stands.
- **He winds up for the blow he lands.** The chain was chosen at the moment of contact, so he drew back for a kick and landed a punch. Choose it when the wind-up starts (`first` in `painting/game.js`).
- **Poses drawn for the air do not work on the ground.** Toes down and one foot hanging made whoever was hit look like a dancer. On the ground there are five of their own: chest, belly, head from the left, head from the right, chin (`FIRM` in `painting/shades.js`).
- **An arm is a straight line to a higher point.** Aimed at a head above his own shoulder, a stretched arm falls short by up to 15 cm even when the feet are at the right distance. He steps closer by exactly what is missing (`near` in the same file). Found by trying the part on another body, not in the game.
- **He turns the way the blow would turn him** (`struck` in `library/parts/alive.js`): where it lands and which way it travels decide, not one pose for all. Take the direction from the whole wind-up. At full stretch a fist stands still, and its direction there is noise.
- **Film the blows he takes as carefully as the ones he gives.** Theirs landed in the air, a moment after he had already been thrown back; and every hit threw him 11 m/s up, so he hung there like a doll for half a second. Now a hit on the ground stays on the ground: his body gives where it was struck, then recorded feet catch him (`reel`, quick large steps backwards), or a heavy blow takes him backwards over his hand and up again (`spill`). A second hit within 2.6 seconds, a hound and Umbra are heavy; the first ordinary blow is light. He may jump or dash out of either (`struck` in `painting/game.js`).
- **Whoever flies stays in the picture, and Vesper always does.** The view looks at the middle between the two, steps back as they part, and knows beforehand where a wall will stop the other one. It looks along that wall, so you see him hit it. When the chain is over it goes no further than 4.2 m with the loser. When Vesper kicks himself off backwards, it stays with him. Following both equally lost him altogether. Count it: `hits.cjs` with `game` writes OUTSIDE.
- **Two bodies never stand in one place.** A lunge that arrives while he is safe used to end inside him, and after a throw three bodies lay in one heap. They keep 1.15 m from him, 1.5 while he reels, and 3.8 while he has another one in his hands (`painting/shades.js`). `hurt.cjs` counts both this and the time he spends off the ground.

## He must not repeat himself in one fight

*"He repeats certain combat moves specifically even in the same fight. He shouldn't right?"* Right. The chains were fixed lists taken in turn, and a few blows opened nearly all of them: 53 blows in five fights, 19% already seen in the same fight. Now 55 blows in five fights, none.

- **Never write chains down. Write openers, middles and ends, and always take the one not used for longest** (`plan` and `pick` in `painting/game.js`). Keep only pairs that belong together: sweep then fist, low then high, duck then rise.
- **A spectacular blow needs a rest of its own.** The throw and the kick against the wall come at most once in sixteen blows (`rare`). The throw had replaced every second last blow, so the best move became the most tired one.
- **The fix is mostly more blows.** Twelve new ones were cut from recordings we already had; a clever choice from too few still repeats. Count: the longest fight takes about 19 blows, so there must be more than 19.
- **A knee and an elbow are ends too.** `library/parts/meet.js` treats each as a limb of one bone. In the air the knee missed by 15 cm in one picture, so it stays on the ground.
- **The enemies go through their list as well,** or the repeat only changes sides.
- Counted by `painting/check/repeats.cjs PORT 3,7`, in the full check.

## Hammering one button was safe (27 December 2026)

Found by pretend players, not by pictures: whoever only hit, fast, was never in danger, because every hit cancelled the enemy's blow. The rule now, in `library/parts/foes.js`: **once an enemy has made up its mind, a light blow hurts it but does not stop it.** Slip under it, or land the hard one that ends a chain. And a boss needs rounds: five blows, then it is out of reach, dives, and lies open to whoever slips the dive. Before that, one fell in 3.6 seconds.

Two smaller ones from the same day:
- **Whatever stands in the arena is solid for everybody**, the camera included. She walked through a loom, and it hid the fight.
- **A part that writes on somebody else's object needs names of its own.** `alive` and `t` already meant something on a person, and nothing complained: some pauses simply ran too fast.

## "The last fight scene was glitching" (27 December 2026)

Every check had passed. They asked whether both fighters could be *seen*, and nobody had asked whether the view was *calm*. In one fight it jerked 56 times and leapt 20 times.

- **Compare by nearness, never by identity.** The view asked "is this still the same opponent?" with `===`, and the game handed it a fresh point in every picture. So it chose a new side sixty times a second. Same place within 2.5 m means same opponent (`library/parts/fight.js`).
- **A view begins where the camera already is** and walks round at a speed a person could walk. Afterwards it gives its angle to the chase camera, a little every picture, so nothing swings back.
- **An arm sets off before the blow lands.** Whether the reach happens is decided at the start of the move. Decided at the hit, the enemy covered a metre in one picture.
- **Pushed out of a wall or a loom is also a movement.** Give it a top speed, or it looks like a teleport.
- **Count it:** `node by-heart/check/steady.cjs PORT 3`. Turns over 5 degrees in one picture, leaps, bodies that jump. All zero, on a computer and an upright phone. Switch the shake of a hard blow off first: that one is meant.
