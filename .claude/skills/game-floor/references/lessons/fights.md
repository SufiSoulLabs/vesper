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
- **Nothing on top of the contact.** The word KRAK! and the afterimages covered the very moment they were for.
- **Fix the body before the pose.** His shoulders were too narrow and his hips too wide for a hero, so every pose looked weak. Shoulders 12% wider and hips 11% narrower improved all of them at once, and took half the depth off two of the overlaps.
- **A new body needs its clothes checked.** Muscle showed through the coat as two little points. Smoothing from point to point leaves them, because the mesh is densest there. Smooth by distance (`iron` in `hero/vesper3.py`).
- **Same numbers after a change means the change did not run.** A setting was lost between two commands and I judged the same picture twice. Settings belong in the build script.
- **Two poses that look alike are one pose.** Rising and floating were twins, both straight. One knee up, and fists for one, open hands for the other.

## About the last blow

- Hold the enemy's death back until the picture is over. Sparks hid the hero for months; delaying the burst by half a second solved it without removing one spark.
- Order: a held breath, one frame in ink, one comic panel held for half a second, the burst in slow motion, then home. About a second and a half in all, and only for a last blow, so it stays special.
- Draw only the people and leave the rest as paper. Put them on their own camera layer. Anything far away is background, and that is all the shader needs to know.
- Look from behind his shoulder on the sunlit side, so he is big, and test for walls before choosing.
- Everything stands still but the cloth.
- Move the camera and you must also move the eye that the shaders use. The skin turned pink because they still had the old one.
- "Stop the world" must be a switch, not a short countdown. On a slow machine the countdown ran out between two pictures and the enemy died early.
- With reduced motion switched on there is no flash and no cut, only the plain hit.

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
- Film it with `WALL=1 node painting/hits.cjs`.

## Fair fights

- **A crowd fight stays fair when few may attack.** God of War gives out a limited number of turns, and only to enemies the player can see. Vesper already does both (`F.atOnce`, `seen`). Not done yet: knocking a beaten enemy towards the middle of the picture, and an arrow for a threat behind you.
- **Easing the attacks after two hits did nothing.** Longer warnings and fewer attacks for a while: 156 hits against 150 without, 24 games each. Taken out again.
- **The first shot from out of sight goes wide.** The idea is from BioShock. Beginners were hit from out of sight 28 times instead of 45, twenty games each. All hits together stayed the same, 98 and 95. So it is probably fairer, and not easier.

## The body that is hit must be where the blow is
- **A last kick to the head turned nobody's head:** every last blow folded him forward, so the foot went over his back. Now a blow to the head turns the head first (`TOOK` in `painting/shades.js`), and only then he flies.
- **Every blow has its own distance** (`FAR` in `painting/game.js`). A high kick needs a third of a metre less than a low one with the same leg.
- **Two answers to an attack, by turns:** turned away with the forearm, or it goes over him and he comes up out of his knees into an uppercut. Two kicks on one leg, ribs then head, are worth more than two different kicks: the foot does not come down between them.
- Look at one chain: `START=5 node painting/hits.cjs PORT OUT 1 man 1 0`. The numbers are the order of `STANDS`.

## An enemy must never hang
"The enemies I meant. They hang." Five causes, all found by following every enemy picture by picture (`painting/shades-check.cjs`):
- **Poses 14 times a second on a body that glides 60 times a second.** In nearly half of all pictures the body moved and the arms and legs did not. Drawing on twos needs the body to step too. Now enemies are posed in every picture; it cost nothing we could measure.
- **The freeze of a blow was slowed down by the slow motion.** .045 s became a sixth of a second, and the pose after it hung as well. Count a freeze in real time.
- **A pose that ends before the next blow comes.** Whoever waits for a blow staggers.
- **Two poses taking turns at a limit** (flying, floating, flying). While he only follows, keep a pose at least a quarter of a second.
- **Pushed out of a wall in one picture.** Let the drawn body slide there, and limit how fast it can turn.

Ask which shadows are meant when somebody says "the shadows": on the ground, or the enemies. We measured the wrong ones first.

## Every style gets a fair chance, not every person

The owner, about fighters with hundreds of styles: "If we don't give every fighting style a fair chance then why even consider it." And later the same day: "The odds are the way it's supposed to be. Like a drunk person cannot win in comparison to a calm person."

So two things, kept apart: the **style** starts even with every other style; the **condition** (drunk, hurt, tired, calm, new to it, a master) moves the odds, in the direction everybody expects. Skewed, never decided: "I'm not saying the drunk can never win. The odds get skewed." We had read "cannot win" as nought.

- **Try the owner's own example first.** Theirs, a drunk and angry boxer, showed in a minute that a drunk beat a calm one 96% of the time. All our tests had passed.
- **A word must not wipe out another.** "Drunk" had replaced his boxing. Style, past, nature and condition are layers: each colours the one below.
- **Say what cannot be shown yet.** Nunchucks were ignored in silence. Now it says so.
- **Take away the odds a character has by chance, then add the odds that were asked for.** A patient card lost only because patience is weak in our rules. `odds.py` in the [fighter model](https://github.com/SufiSoulLabs/fighter-model) learns that and cancels it.
- **Leave room for a surprise.** Without good and bad days an injured fighter lost every single time.
- **Measure all styles before guessing why one loses**, and pair by pair, not only on average.
- **Mend the rules first, then the numbers.** A fake has to open the other one, an answer to a miss has to hurt, and attacking without end has to tire.

**Adding a new kind of move to a trained fighter (26 December 2026).** The new moves were ignored: old ones already worked, so the fighter had no reason to try. Three things together fixed it, none alone did: pay a little for landing its own new favourite, charge a little for leaving any favourite unused, and give the net a ready-made wire from "this is my favourite" to the new move. Look at how often each move is used after 100 rounds, not after the whole training.
