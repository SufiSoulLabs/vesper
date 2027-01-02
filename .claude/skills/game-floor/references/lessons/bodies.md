# Bodies, poses, cloth and parkour

## A hero landing that looked weird

The owner said the superhero landing looked weird. It had the right parts (fist, knee, head up) and the wrong shape.

- **Judge a pose by its outline, from the camera that will show it.** `painting/check/pose-sheet.cjs` does it. Render 3 or 4 versions from 4 angles, small, side by side, and pick. Changing numbers one at a time and looking at one angle cost four rounds; the sheet settled it in one.
- **A hero landing is seen from the front, low.** From the side the raised arm hides behind the head and he looks like a runner at the start line.
- **One long line.** Ours runs from the swept-out foot through the chest to the raised hand. One hand is down, the other is far from the body.
- **Head down at the hit, then he looks up.** The look is the moment, not the hit.
- **Never the same on both sides.** Standing: one foot forward, shoulders turned, arms different, hips level (tilted hips were corrected later, see *slightly feminine poses*). Falling: one knee up, arms wide and uneven.
- A head bent far back on a leaning body stretches the neck. Turn the chest up first, the head only a little.
- `charkit.py` could only point knees up. It now takes `knee_l` and `knee_r` (under 0 points to the ground), so kneeling is possible.
- We found no ready skill or repo for hero poses (December 2026). The best reading is in `toolbox.md`, under *A pose*. The checks that helped: a clear outline, one line of action, no two limbs doing the same.

## "A lot of postures still look off", and "he's still glitching"

- **He had no fingers and no punch.** Each hand was one stiff piece, and every hit in the game was the flying pose. The owner felt it for days as "off". Before polishing poses, list what the body *cannot do*. `FINGERS=1` in `hero/export3d.py` now gives every pose a grip, from open to fist.
- **Redraw the whole book, not the one pose that was named.** Rules that fixed nearly all of them: one foot forward and shoulders turned, with level hips; one line through the body; no twinned limbs; palms face the thighs; a fist only when he means it; the hand continues the forearm.
- **A closed fist**: the three joints bend about 180 degrees together. More, and the fingertips come out through the back of the hand. The thumb lies across the fingers.
- **A blow is three pictures**: wind-up, contact 0.125 s later, follow-through. Start the wind-up early enough that contact falls exactly on the hit (`blow`, `land` in `painting/game.js`). Bring the fist to the body: he used to stop two metres short.
- **Whoever is hit must already be folded in the picture where time stands still** (`snap` in `painting/shades.js`). A blend that starts after the freeze throws the best picture away.
- **No somersault on the way in.** The dash began with a flip, so he punched curled up like a ball.
- **An arm that reaches must take its hand from a pose made for reaching.** A resting hand held out hangs like a claw. Seen only in the close-up.
- **When the same glitch is reported again, measure him, the camera and the thing.** For the lanterns we had only moved the lanterns. The real cause: his clock moved once per picture while his place moved in fixed steps. Now both move once per picture (`soar`). Worst jump in speed between two pictures: 6.3 to 1.8 m/s at 60 Hz, 73.6 to 0.8 at 144 Hz.
- **Look at a fight as a strip of still pictures** (`painting/check/hits.cjs`). At full speed every one of these faults hid.
- **Draw him where the blow lands, at once.** The picture runs one step behind his real place. In two hits out of three the freeze showed him metres short, until `land` moved the drawn place too.
- **Look at every pose on one sheet, front and side, on a plain ground,** before the owner finds the odd ones. What was wrong: flat on the ground, knees out like a frog in the air, both arms straight out, a twisted neck. What works: one long line, no two limbs doing the same, chest open, chin level. A game brings its own poses with `POSES_FILE`.

## "Why are the hands being so weird?"

- **Look at hands close up before calling them done.** From far away a bad hand only feels "off". `painting/check/pose-wall.cjs` with `R_Hand` or `L_Hand` and a close view shows it.
- **A loose hand is not a half-made fist.** It hardly bends at the knuckles, more at the middle joint, and a little at the tip (0-25, 29-35, 13-15 degrees, from google/xrblocks). One number for all joints gives a sharp L.
- **All four fingers bend about the hand's own hinge.** Taken from each finger, the hinge tips over with it, and the first and little finger poke out of the fist.
- **"Still weird" after two repairs: stop bending joints and look at the whole hand in the game's own paint.** Three other things were wrong. The hands were enlarged by 17% on purpose, long ago (13% of his height, a real hand is near 11%). Hanging hands showed their backs to the front, like a gorilla: palms belong to the thighs, thumbs forward (`hang` in `hero/export3d.py` does it for every pose). And middle and ring finger shared their bones.
- **Take hands from animators, do not invent them.** The answer was in our own `library/motion` all along: every clip has thirty finger joints, and we had thrown them away. `hero/hands.json` now holds an open hand, a loose one and a fist, read from those clips. Before building anything, ask what our own files already contain.
- **What their hands do:** a loose hand is a cascade, first finger nearly straight, little finger most closed. A fist bends 78, 77 and 77 degrees, so the tips tuck in.

## "Why does he have slightly feminine poses."

Said on 25 December 2026, right after all the poses had been redrawn once more. The owner was right.

- **Cause:** poses taken from fashion figures. Hip pushed out, feet on one line, back arched, toes pointed, fingers soft and open. Our own rule of tilting shoulders against hips, taken too far, makes exactly that.
- **For Vesper and Umbra:** hips level and under him, feet as wide as his shoulders, back straight, feet not pointed, hands half closed. Open hands only where opening the hand is the meaning. `carried` in `painting/making/poses.py` applies this to the standing and flying poses.
- **Never the same on both sides still holds**, but get it from one foot forward, turned shoulders and different arms, not from the hip.
- **The walk counts most, he does it all day.** `Walk_Formal_Loop` is a catwalk walk. Now `Walk_Loop`, with each leg set 5 degrees outward (`APART`).
- **Look at a new wall of poses and ask "who stands like this?"** before asking whether it is beautiful.

## The throw, the cape, the light and the last suit

- **Two people who touch must be recorded together.** The throw is one recording of two athletes. Two separate moves never meet at the hands. While he swings, the thrown man's wrist is locked to Vesper's hand every picture (`job.hold`).
- **On the ground, keep both feet on the ground.** Moves lifted a little off the floor look weightless. Grounded copies of the blows end in `G`.
- **Never give a recorded move the name of a pose that exists** (`whip` was both, and the wrong one played).
- **Power is a shape he stands in, not a fire he stands under.** Owner: the power-up "can look more aesthetic". A thick arch with an ink outline looked like a campfire. Three thin veils, bright at the edge and clear in the middle, with leaning flame tips. No thread of light crosses his face.
- **A saw-tooth needs a lean to become a flame.** Straight across, the jump in the wave is a cut; leaning outward it is a pointed tip.
- **What the gold leaves is the universe.** Owner: when he lets go it leaves "universe like black" down to his trousers, and his boots stay gold. Mostly black, little violet, round stars that move less than he does, a thin edge of light so the night does not swallow him, the gold seams kept.

## "Superhero poses, anatomy, parkour. First look for best material"

Said on 25 December 2026. The aim: no browser game with better fights, bodies, poses and action.

- **He had one flip for everything.** Dashes, vents, rails, wall jumps and hops all spun the same curled pose. It passed every fight review because we only ever filmed the blows. Film how he moves about, too (`painting/check/moves.cjs`).
- **The best material used the skeleton we already had.** Nine new moves went from a downloaded file to his body in under an hour, because the cutter, the exporter and the picture sheets were already here.
- **A random runner finds what a player test does not.** The scripted player goes from house to house. Somebody just roaming found that 26 of 175 cables ran straight through buildings, and he rode them through the walls. It had been so since the first version.
- **Deeper muscle only where nothing overlaps.** Arms and back took it (`MUSCLE=.7` in `painting/making/pack-hero.sh`). Shoulder, belt and boots tore, thighs grew knobs, and the whole body at once only looked puffed up. Thicker arms press into the chest in poses that were clear before, so run `painting/check/touch.py` again afterwards.
- **Legs are drawn muscle by muscle, not made deeper.** Making the scan's own muscle deeper gave knobs. `legs()` in `hero/evening.py` lays each one on by hand: how far down, how long, where round the leg, how far out. Kneecap, the drop above it, calf (inside lower and bigger, outside higher), shin, ankle. A boot is still a leg.
- **The coat too.** It was ironed smooth to get rid of bumps, and the chest went with them: a pillow. `torso()` in `hero/evening.py` puts chest, ribs, shoulder blades, spine, shoulder cap, biceps and triceps back by hand, as tight cloth. The lower edge of a man's chest is nearly straight, with a corner under the armpit. Drawn round, it is a breast.
- **His clothes stay smooth: no creases.** The owner took them out at once. What is true of real cloth is not a reason to draw it; ask whether the picture is more beautiful with it.
- **What no recording has in it** is in `library/parts/alive.js`: the chest carries on when he brakes, folds when he lands, shudders after a blow, and the head looks at whoever matters. Springs laid over every pose, for everybody. Off while a hand or a foot has to land on something. The mixer only writes what has changed, so take your own turn off again before it runs, or it adds up. Measured: eyes on the target from every pose, a push moves the head 8 cm and is gone in half a second.
- **Cut an edge last.** A boot top cut first and smoothed after was in tatters. A boot ends under the knee, lower behind, so that the knee can bend.
- **Poses that follow each other in the air must be opposites:** up is one long line, coming down is wide and gathered. On a wall his soles are on it and he looks back over his shoulder. After every new pose run `touch.py` and `cape-check.cjs`: a deep crouch in the air put his knee 43 mm into his chest and his cape in front of him.
- **Muscles that work.** A bent elbow swells the front of the arm, a straight one under load the back of it, a bent knee the thigh (`strain` in `painting/game.js`, `flesh` in `painting/look.js`). It costs no file size. Two centimetres at his size could not be seen, four could.
- **A body that grows with the story.** Owner, 2 January 2027: *"Every time he goes into the lotus, he bulks up by 5 percent. Initially he is lean."* Earlier attempts to deepen his muscles tore at shoulder, belt and boots, because they pushed the surface out. What works is to widen the whole space around each bone, smoothly: cloth, belt and buttons are in that space and go along (`GROWN` in `painting/look.js`, `bulk` in `painting/game.js`). Head, hands and boots stay. Three things made it a man and not a balloon: the chest grows three times as much as the waist, the shoulder joints move apart as the arms thicken, and the boots stay as they are. One step cannot be seen; the first beside the last is another man. So let it swell inside the moment that causes it, a little too far, and settle. Take the size from the count in the save, never store it. `painting/check/grow.cjs` measures all of it.
- **A dash needs an idea, not a speed.** Owner: "his dash could be better? As in, what he does in it". It was the same flat pose every time. Now it says where he is: on a roof one long low stride and straight on running; in the air shut like a drill, one turn, then thrown open; at somebody, the fist already back. A dash along the ground must not climb.
- **A recorded roll goes through a heavier body.** A shoulder roll over a box put his calf 10 cm into his chest. `painting/check/touch.py` found it, the pictures did not. Left out.
- **Never change his proportions unasked.** His head is about a sixth of his height. Real is a seventh or more, heroic an eighth. Shown to the owner as three pictures side by side.

## A second of power

The great moment of `painting/`: the dark he took in takes him, and he breaks out of it. It was built six times. The scene is `painting/surge.js`, its times are in `takeover()`, its poses are `coil`, `taken`, `torn` and `surge` in `painting/making/poses.py`.

| Round | What it was | The owner | What it taught |
|---|---|---|---|
| 1 | A burst of gold flame, chest out, hair up | "It's technically the opposite right. He's being taken over by dark energy" | Say in one sentence who does what to whom, before drawing |
| 2 | Black, crouched, hands on his head, cords round his body | "Holding his head like a headache" | Give him something to pull against. Ask "what is this man doing?" of the outline alone |
| 3 | Strung up by the wrists in a hand of ink, on red | "It's the right direction but it can be more visually delightful" | One big simple shape, and strong contrast |
| 4 | A red sun behind him, whips from every side until he is gone, gold cracks, dawn | "Awesome", about the sun. The whips were the owner's own idea | He has to lose before he wins |
| 5 | A black lotus opens on the lake under him and folds shut. Then the sun and the rest as before | The owner's idea: "It's perfect but the very beginning could be better. How about something similar to a black lotus consuming him then the sun shot and rest". Seen, and sent to main and the website | Beauty that closes frightens more than a monster's hand. Keep what is called perfect, change only what was named |
| 6 | The same without the whips | "When the lotus enclosed him, the tendrils are not needed. Rest is same" | The shut flower alone in front of the sun. Sent to main and the website |

**Who has the power decides every sign.** If the hero is the one it happens to, turn each of them round:

| Power is his | It takes him |
|---|---|
| Light bursts out of him | The light goes out, and the brightness is behind him, so he is an outline |
| Chest out, fists, feet planted | Hanging in the air, one arm high and one wide, feet hanging |
| Shapes point up and away | Shapes close in over him |
| All at once | It climbs, from the feet, the face last |
| It fades | He vanishes in it. A quiet second. Then his own colour comes through the cracks from inside, and it goes to pieces |

**The picture**

- **One big simple shape beats many effects.** He was black on muddy red, and the gold burst was gold on orange. A black figure needs something bright behind him, a bright moment needs something dark around it. The fifth finger, the haze and half the size of the sparks went out.
- **Let the shape carry the story.** The same sun rises red, turns to dawn when he tears free, then shrinks into his hands: that is what he gives back.
- **He has to lose before he wins:** until he is gone completely, nothing may help him. Then nothing moves but the sun. The break is strong because of that quiet second.
- **The trap must be beautiful and slow, then quick.** The lotus: rise, one still moment wide open, each petal draws back a little and shuts, the inner ones first. The last thing seen is his hand. From then on the shut flower is the shape: nothing else touches it, the gold cracks run through its petals, and it bursts open again when he does. An old dark shape in front of it looked like a hole.
- **Open, it must not hide him:** petals flat, a quarter shorter, and the camera a metre and a half higher until it shuts. Petals lie over each other like tiles, or they cut through each other.
- **One big shape, not two.** Whips from every side were right while the dark had no shape of its own. Round a flower that had already shut they were too much: "the tendrils are not needed". When something new does the work, take out what did it before. (If you do need tendrils: a whip, not a pipe. Thick at the root, thin at the tip, two bends. `130c7fa:painting/surge.js`)
- **Red sun and straight even rays make a war flag.** Uneven leaning flames instead. Flat yellow rings made it a child's sticker: soft paint and bars of cloud.
- **Few big shapes with thin dull lines.** Many outlined arms looked like a neon tent. Cords wound round the body looked like tangled wire; straight, tight, tapering ones look like force, and their ends must sit on something.
- **Do not end a style in the middle of a shape.** The comic look drained away while the sun was still there and left a dotted patch on it. It now stays until the sun is gone.

**The poses**

- **Hands on the head read as pain, not as a fight.** Hung up, hauling, bursting: each has a direction.
- **Let one side win first:** one fist already at his chest, the other arm still dragged out. Both arms wide looked like a bow on a stage.
- In a pure black outline, look between the legs: a coat tail there looks wrong. Hanging legs fall together.

**Always true of such moments**

- **After two corrections of the same pose, change the idea, not the pose.**
- **Power needs its opposite first.** Half a second closed tight, then flung open in one drawing, then planted and shaking. The longest hold comes after the snap, never before it.
- **Brief is what makes it powerful,** and the quiet after it makes the birds more beautiful. It grows with every building he frees.
- **Bright behind him, not on him.** The first version was all light, and his face and coat were gone. A flame with a dark, hollow middle makes him the clearest thing in the picture.
- **Glow is written in alpha.** Anything blended over the picture with its own alpha also writes glow, and burns out. Use `blendSrcAlpha: ConstantAlphaFactor` with a small `blendAlpha`.
- **Small round things get an ink outline and turn into eggs.** Let them skip the depth buffer (`depthWrite: false`), and shrink them near the camera.
- **Borrow the feeling, not the picture.** Rising hair and an aura belong to a whole kind of story. The colours, the ink, the drops from the lake and the hero are ours.
- Hair can stand up without new models: push the vertices that are hair away from the skull, more at the tips, in locks (`uSurge` in `heroMaterial`).

## The cape
Ready for any body: `library/parts/cape.js`. On a dummy that is not Vesper it was in front in 0 of 100 pictures, at 60, 30 and 15 pictures a second (`library/parts/check/cape.cjs`).

- **A cape is a board until it has pleats.** Owner: "His cape can be better." The net that is simulated stays coarse and cheap; the graphics card lays a fine sheet through it and puts the pleats in there (`CLOTH`). Then satin: dark valley, cloth, one hard band of light (`capeMaterial` in `painting/look.js`).
- **Try a lining against the light behind him.** A gold lining was fine in the street and mud brown in front of the moon. Deep red held in both.
- **Its edge stops on top of the shoulders.** Brought round to the front, it cut through the chest.

**It stays on his back, whichever way up he is.** "When he launches into the sky at the end, the cape is on the front." Up to three quarters of the cloth was on his chest side. The rule that keeps it behind him used the direction he faces, which is right for somebody standing. Head first, "behind him" is where his feet point, so nothing guarded his chest.

- Take his back from his own bones: spine crossed with shoulders. In every flight, head first or gliding at a slant; only on his feet not, because there it made the cape narrow. (The owner saw it again on 26 December: "The cape is below him in some scenes." A glide leans about 40 degrees, and the rule took him for standing.)
- Begin the cloth along his back, not straight down: laid down under a flying man, it stays there. And cloth that is right through to his chest goes back at once, not gently.
- **Test cloth at 30 and 15 pictures a second.** At 60 it was perfect; at 30, as on many phones, it hung under his chest in 12 of 100 pictures. `painting/check/cape-air.cjs` flies at random and counts, pose by pose: now 0 to 1.4 of 100, only in the middle of a somersault.
- Keep the cloth out by moving it, without giving it speed. Otherwise the push throws it over his head.
- At the start he is still slow, so give the cloth its own wind for a second, or it hangs beside him.
- The film had been looked at many times, from cameras where it seemed fine. `painting/check/cape-check.cjs` counts instead.

## "Work on the middle and weak areas": hands, eyes, being alone

- **A hand has three answers to give:** where the palm looks, where the fingers point, how far each finger closes. A pose that only says where the hand is gets a mitten (`palm_`, `aim_`, `fold_` in `hero/export3d.py`). Turn the forearm first; the wrist gives only what is left, up to 62 degrees.
- **A hand is only as alive as what it holds.** The lamplighter's flame (`painting/alone.js`) says more than any gesture with nothing in it.
- **What somebody does when nobody watches is who they are.** Begin after about five seconds of rest, start and end in the resting pose, and stop the moment the player wants something. `painting/check/alone.cjs` proves all three.
- **Eyes jump, then rest.** They never slide. Eyes on the hand make a gesture mean something (`library/parts/eyes.js`).
- **At rest a face is warm, not smiling.** A constant smile reads as a mask. Sorrow and a crooked smile are used for a moment and then go.
- **The shadow test:** fill the figure with black. If he could be anybody, change what he does with his hands or his weight, not his clothes. Of three stances the owner chose the golden hand held open and low, as if it feels the wind (`rest` in `painting/making/poses.py`). It stays strong because the feet are wide and the arm is away from the body; the wrist is never limp.
- **Undo corrections in the opposite order.** When one bone is corrected twice in a picture, going back in the same order leaves half of it in (`before` in `library/parts/meet.js` had this).
