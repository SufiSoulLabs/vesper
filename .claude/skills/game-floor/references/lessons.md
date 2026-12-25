# Lessons already paid for

The dearest dozen are in `start.md`. This is the full record, grouped by subject: do not read it through, open the part that fits the moment.

| Now | Open the part | The most useful in it |
|---|---|---|
| Choosing the idea or the look | *The idea* | *About the idea in the middle*, *About a look nobody has* |
| Making a person | *The hero and the villain* | *About faces*, *A villain needs a face, and his own way to stand* |
| Poses, hands, cloth, getting over things | `bodies-and-fights.md` first, then *Bodies, poses, cloth and parkour* | *"A lot of postures still look off"*, *"Superhero poses, anatomy, parkour…"* |
| Fights | `bodies-and-fights.md` first, then *Fights* | *"Atleast in browser games…"*, *About the last blow* |
| Making the world | *The world* | *Soft is not blurred*, *Repeats are seen at once* |
| How he moves, and what he can do | *Movement and powers* | *About flying low*, and invisible help in *What closing the old gaps taught* |
| Story and staging | *Story and staging* | *A story moment is directed*, *Release needs a build, a held breath and a view* |
| Testing, slowness, or before a merge | *Testing and speed* | *About judging*, *"The game is lagging. Why?"*, *"It's not moving smoothly…"* |
| Stuck, or the work has changed shape | *How we work* | *Go back to the shelf*, *Five corrections in one evening* |
| The owner used a word you want to understand | the table in `owner.md` | |

A new lesson goes into the part it belongs to, not at the end.

# The idea

## About making

| What we did | What it cost | Do this instead |
|---|---|---|
| Built before searching for skills | The first version was thrown away | That search is done: start from `library/`. Search only for a named gap |
| Built a world around an unapproved character | Rebuilt the world | Approve the hero first, small and close up |
| Polished a flat game | Several rounds of "it's not good enough" | Raise the ambition: new dimension, new verb, new motion |
| Drew all the art in code | Shapes that look like shapes | Free models and recorded motion under one style. Code is for the game and the finish |
| Added beauty before knowing it was fun | Nice pictures, nothing to do | Grey boxes, then beauty |
| Made kindness free | No temptation. The run that took no light was the *fastest*, 37 s against 44 to 51 | Time both paths. In Vesper now, a bot that burns light finishes in about 29 s and one that saves it in about 48 s (one run each) |
| Trusted passing tests | Wrong framing, wrong wording, dark windows | Look at every picture |

## About searching

- The first search finds the obvious. Search by the *problem* ("comic shading", "enemy turn taking"), not only "game skill".
- Read the best two or three repos closely. Twelve installed skills helped less than two good ideas understood.
- One tool per weak spot. Name the weakest part of the game, then look for that.
- Say plainly what was used, what was only read and what was refused.

## About the idea in the middle (24 December 2026)

The owner asked whether the game stood out, and wanted it brutal. The answer was: the look, yes; the game, no. Then the middle was rebuilt.

- **Ask it early, not after months: what does the player do here that they do nowhere else?** If the hero could be swapped for any other hero, the idea is not in the game yet, only in the story.
- **Look for the rule that lies.** The story said he takes light from people. The rules said the windows come back by themselves. Fixing that one lie did more for the game than ten new features.
- **Give the good choice the same thrill as the bad one.** Paying a light back throws him just as high as taking one. A kind act that feels like a chore will be skipped.
- **One rule, said everywhere.** The same debt is in the windows (candles), the counter, the neighbours' words, the comic page, the paper and the map. No second system was added.
- **Consequence without scolding.** The first version said "dark because of you" and "owed". The owner's own work is about gentleness, so now the water at the door keeps each home's light safe until he brings one back. Same rule, kinder words, no fine from the next district. A pool with the windows still lit says it better than any counter.
- **Say who, at the moment of choosing.** "Dinner is on the stove in there" appears while the button is held and he can still let go.
- **A getter does not survive `Object.assign`.** It is read once and frozen. The counter stayed at zero until a picture showed it.

## About a look nobody has (24 December 2026)

- **The owner turned this look down, and it was taken out.** "Every light draws" gave each home its own drawing style. On paper it was the boldest idea of all. In pictures it was "messy" and "unclear". It must read at a glance first, and be new second. The code is in the history at `63dd0cc`.
- **A new look comes from the game's own rule, not from a list of styles.** About 500 projects were opened, two links out from the design ones. None held the answer. "Light is what he takes" did: so light became the thing that draws, and dark became paper.
- **Make it visible the same hour, on a copy.** One picture settled what a page of argument could not.
- **Do it once, over the finished picture.** `hands.js` (in the history) read depth, finds the spot in the world, asks which home is nearest, and redraws. Patterns are tied to walls and streets, and change size in steps with distance, so they neither swim nor flicker.
- **The hero keeps his ink lines in every hand.** In pure stitches or blueprint he vanished.
- **Say what was checked.** No game with this was found in the searches made. That is not proof that none exists.

## About keeping to the look that was chosen

- The owner chose the comic look by reacting to real pictures. A written guide to someone's taste never outranks that. Before trying another look, say plainly that it is a departure and why.
- "Too flat" is a note about light and depth. It is not a reason to drop the comic look: light the scene properly first, then print the comic look over that light.
- Offer a new look as the same moment two ways, with a switch, so it can be judged by eye.
- Print dots belong on open sky and water. On walls and people they read as messy.

## Do not call a concept a game
The owner corrected this: the painting is a concept. Judge a concept by whether the idea lands, not by how much there is to do. Leave out everything that is only there because games have it.

## One idea, one colour, everywhere
The story became clear when a single thing (chaos) explained the flood, the empty rooms, the enemies and the hero's power, and had one colour in the walls, the fights and his body. When a story feels thin, look for the one cause behind what is already on the screen before adding anything.

## The verb and the ending must agree with the theme
Two corrections in one message. "Take doesn't make sense for what he does": he cleanses. And being thrown into the sky after each building "looks beautiful but doesn't match the theme". Beautiful is not enough. Now he is heavy with what he took and sinks, nine times, so the one time he rises, at the end, means something. Save the biggest picture for the last minute.

## Not everything has to point at the story
The first wall paintings were a poem about the hero. The owner wanted "just aesthetic graffiti". In a game that already explains itself, some things should only be beautiful.

## Beauty decides what comes in
The owner's rule for anything ported or added: it must make the picture more beautiful, or it stays out. "I don't want people if they're just blocks." Look at the old part up close, in the new world, before offering it. Figures built from balls and tubes do not pass.

## About gifts and marks the player makes (read, not built)

- Making things must be a free present, never the way forward.
- Give the player's marks one style nobody else in the city uses, so they know their own from far away.

# The hero and the villain

## About faces

Vesper's face was redrawn several times. The owner's words were "villain", then "too cute", then a beard and earrings.

- **What reads as a villain:** heavy straight brows close to the eyes, lids that cut across the iris, small irises with white all round, bags and creases, a dark hollow lower face, a smirk with sharp corners, spiky hair swept back.
- **What reads as a child:** very large eyes, round full cheeks, thin high brows, a tiny upturned nose, a soft chin, blush.
- **What worked:** adult bones (wide chin, clear cheekbones, a full nose) with friendly signals on top: open warm-brown eyes, thick but level brows, a small even smile, hair that falls forward. A trimmed beard and gold hoops add age and style without anger.
- **Change bones and signals separately.** Bones say how old and strong; eyes, brows and mouth say how kind.
- **Light a drawn face as one smooth shape.** Real anatomy creates creases that look like age and menace under comic shading, so borrow the normals from an egg shape.
- **Check the angry pose too.** A lovely resting face can still scowl when it makes an effort.
- Show the owner old and new side by side before rebuilding anything around the hero.

## Classy means fewer pieces, better cut
"More classy" was not answered with more detail. The old suit had a guard, pouches, a thigh strap, knee pads, stripes and laces. The new one has a coat, trousers, boots and one glove. The rule that worked: nothing on him that a tailor would not have a word for. Judge it from behind first, because that is what the player sees.
- Gold edges are a thin cord sewn on (`piping` in `hero/evening.py`). Painted edges bleed across large triangles.
- The cheaper body used at normal distance had been cutting across colour edges, so clothes looked torn in play and perfect in close-up. `painting/lite.mjs` keeps the seams. Always judge the version the player gets.
- When he turns black, the seams stay gold. Without them a fine coat becomes a catsuit.

## A villain needs a face, and his own way to stand
Umbra was an outline with glowing eyes who used the hero's moves. On a body twice the size they looked "very weird". A walk made for a courier is comic on a giant.
- Choose moves for each character: how does he stand when nothing happens, warn, strike, tire, give up? Five answers, then look at all five side by side in the game's own light. Two of ours were poses we made, because nobody had recorded them.
- Try poses in an empty place. Umbra once seemed to have lost his legs. He was standing in a wall.
- The strongest face for a shadow is the hero's own, broken. One picture laid over the same head did it.
- Show the face close, once, in silence, when he arrives. After that people see it from far away too.

## A handsome villain, and a night that moves

The owner asked for Umbra's face to be "more aesthetic. Handsome villain".
- A net of cracks reads as damage, not as beauty. One fine scar, and the rest of the face left whole.
- What made him handsome: heavy lids (the blink shape held at .4), dark-lined eyes, strong brows, cheekbones as planes of shade, half a smile. Round open eyes made him look startled; a hard highlight on the cheek looked like war paint.
- Beauty first gives the fight something to break. Draw the later cracks in a second picture, one channel for where and one for when, and let each blow uncover the next.
- A last boss with the hero's own powers needs no new teaching: the player already knows what a dash, a jump and a cleansing are. Bring them in one at a time.
- Whatever he does must be in view. Hovering at window height he was above the picture; put him a man's height over the player.
- The same city can be three places. Grade the light by how far the story has gone (one number in the shared shader), before building more city.
- When the camera flies ahead of something that leaves sparks, the sparks burn out the picture. Start them behind it, smaller.
- In a wide night shot, the one star that matters must be about twice the size of the others.

## "Umbra can be the same size. Just quicker, more powerful and better defense abilities"

Said on 25 December 2026, while I was still trying to film a man beside a giant.

- **I was fixing the wrong thing.** Two rounds of camera work went into hiding that Umbra was 2.3 times his size. Every blow landed on his belt, and his own shadow did not look like him. Same size solved the blows, the camera and the story in one change. When a shot needs a third repair, ask what makes it hard.
- **Strong is what somebody does, not how big he is.** A boss needs three things you can see: he starts sooner, he stops your blow, and his own blow throws you further.
- **A block must open something.** He blocks, both step back, he points, and that is the moment to go into him. A block that only says no is a wall.
- **The way through is taught one step earlier.** The counter works on the rogues first (`met` in `shades.js`), then Umbra demands it.
- **A block has to be seen from the side,** like a blow (`fx.duel`). From behind, his own back hides it.
- **Fighters stand like fighters.** With a shadow near he keeps his fists up and his knees bent (`guard`), and he does not turn his back when he steps away.
- **Whoever is thrown has to get up.** Before, a man who hit the ground was simply standing again.
- **Where they wait and where the view turns must agree.** The shadow went to one side of the view while the view turned to the other, so it never came to rest and Vesper stood in front of him.

## About a rival

- **Give the choice a face.** The player may keep the light or give it back. Umbra is somebody who always keeps it.
- **Build him from the hero's own sign, turned round.** Vesper is the crescent, so Umbra is the eclipse. One idea decided his head, his colours and his crown.
- **A new outline needs new cloth, not new colours.** Recoloured, he was still Vesper in a hat. The mantle and the long coat made him somebody else, on the same skeleton and the same moves.
- **He wants what the player wants.** He races for the same cages. That is more alarming than somebody who only attacks.
- **What he takes can be won back, now or later.** A loss that is remembered becomes a reason to meet again.
- **Look at the character alone before writing what he does.** Two rounds of pictures were enough.
- **An opponent who cannot see the player must move until he can.** If no roof has a view, he lands on the player's own.
- **After a hit, slow him down for half a second.** At full speed nobody saw that he had been hit.
- **A test that tested nothing must say so.** A later change delayed his entrance, and `duel.mjs` went on printing clean zeros for a rival who never came. It now fails when he does not arrive.
- **Rerun every check after the last change, pictures included.** Three faults in his clothes were only visible in new photographs, and one only from behind.
- **He learns how you fight, he does not get tougher.** After two hits with the same dash he slips the next one. More health would only make the fight longer. This makes the player try something else.
- **Every trick he learns needs an answer the player can see.** He lands badly, so a second dash finds him. A dive from above works too, and so does catching him in mid-leap. The sign over his head says "knows your dash", then "off balance". And the dash he slipped is given back, so nobody is left without a move.
- **Let him learn slower at the first meeting.** Learning after two dashes, simulated beginners beat him in 2 games of 20, against 5 before. With three dashes until he has been beaten once, and a longer stumble, it was 7 of 20. Average players: 10 of 20 before, 2 of 10 after. That is too few games to be sure either way, so watch it with real people.
- **Decide what counts as the same move.** Only the dash itself counted at first, so the glide right after it passed as something new and made him forget. He never learned at all until a test caught it.
- **Measure cost by switching the thing on and off in the same view.** Two separate moments compared two different views: it said 2,000 triangles, the truth was 78,000.
- **Time can run backwards for one frame** after a page has been busy. Never let a time step be less than zero.

# Bodies, poses, cloth and parkour

## A hero landing that looked weird

The owner said the superhero landing looked weird. It had the right parts (fist, knee, head up) and the wrong shape.

- **Judge a pose by its outline, from the camera that will show it.** `painting/pose-sheet.cjs` does it. Render 3 or 4 versions from 4 angles, small, side by side, and pick. Changing numbers one at a time and looking at one angle cost four rounds; the sheet settled it in one.
- **A hero landing is seen from the front, low.** From the side the raised arm hides behind the head and he looks like a runner at the start line.
- **One long line.** Ours runs from the swept-out foot through the chest to the raised hand. One hand is down, the other is far from the body.
- **Head down at the hit, then he looks up.** The look is the moment, not the hit.
- **Never the same on both sides.** Standing: one foot forward, shoulders turned, arms different, hips level (tilted hips were corrected later, see *slightly feminine poses*). Falling: one knee up, arms wide and uneven.
- A head bent far back on a leaning body stretches the neck. Turn the chest up first, the head only a little.
- `charkit.py` could only point knees up. It now takes `knee_l` and `knee_r` (under 0 points to the ground), so kneeling is possible.
- We found no ready skill or repo for hero poses (December 2026). What was found is listed in `toolbox.md`, under *Bodies, poses and hands*. The checks that helped are in `character-animation/references/principles.md`: outline, line of action, no twinning.

## A second of power

The landing was corrected twice and still "weird". The owner asked for something else: "a brief super Saiyan powerful look before returning to normal". `painting/surge.js`, and `coil` and `surge` in `painting/poses.py`. That was right as energy and wrong as meaning, and was replaced later:

**"It's technically the opposite right. He's being taken over by dark energy."** Before drawing a big moment, say in one sentence who does what to whom. If the hero is the one it happens to, turn every sign of power round:

| Power is his | It takes him |
|---|---|
| Light bursts out of him | The light goes out, and the glow is behind him, so he is an outline |
| Chest out, fists, feet planted | Strung up by the wrists, one arm high and one wide, feet hanging |
| Shapes point up and away | Shapes close in over him: five fingers of ink |
| All at once | It climbs, from the feet, the face last. A little higher every time |
| It fades | He hauls the cords in, fists crossed at his chest, and bursts them. The way out is his own colour: gold, from his hands outward |

Poses `taken` and `torn`, the times in `takeover()` in `painting/surge.js`. Two mistakes on the way: a mound of many outlined arms looked like a neon tent (few big shapes, thin dull lines), and a dark finger straight behind a dark hero swallowed him (fade it into the glow).

**Then, the same day:** *"It doesn't look aesthetic specially because of his holding his head like a headache."*

- **Hands on the head read as pain, not as a fight.** To show a struggle, give him something to pull against: cords from its fingers to his wrists. Then every pose has a direction, and the snap has a reason.
- **Read the outline as a stranger would.** Asked "what is this man doing?", the old one answered "migraine". The new ones answer: hung up, hauling, bursting.
- **Let one side win first:** one fist already at his chest, the other arm still dragged out. Both arms wide looked like a bow on a stage.
- Cords that wind round the body looked like tangled wire. Straight, tight and tapering ones look like force. Their ends must sit on the finger, or they float.
- In a pure black outline, look between the legs: a coat tail there looks wrong. Hanging legs fall together.

**The takeover, third round**, 25 December 2026: *"It's the right direction but it can be more visually delightful."*

- **One big simple shape beats many effects.** He was black on muddy red, and the gold burst was gold on orange. Now a red sun comes up out of the lake behind him and the sky goes dark: a black figure needs something bright behind him, a bright moment needs something dark around it. Less was added than taken away (the fifth finger, the haze, half the size of the sparks).
- **He has to lose before he wins.** The owner's idea: *"Let the tendrils snap at him from all directions till he vanishes in it."* Sixteen strike one after another, each sooner than the last; the dark climbs him from the feet, so his face goes last; then stillness, one black shape and nothing moving in. The break is strong because of that quiet second.
- **A tendril is a whip, not a pipe:** thick at the root, thin at the tip, two bends, uneven edge. Even tubes look like plumbing, and wound round him, like a mummy.
- **Let the shape carry the story.** The same sun turns to dawn when he tears free, then shrinks into his hands: that is what he gives back.
- **Red sun and straight even rays make a war flag.** Uneven leaning flames instead. Flat rings of yellow made it a child's sticker: soft paint and bars of cloud.

**Better looks for no speed**, 25 December 2026: *"Are there ways we can enhance the quality without impacting the performance?"* Yes: a pose, a camera and light cost nothing, more things do. Lay the big moments side by side, and repair only the weakest.

- **Standing legs in the air look nailed to a floor that is not there.** The whole ending had them. In the air he hangs from his chest: one leg long, the other knee a little up, toes down (`hover`, `open`, `slump` in `painting/poses.py`).
- **Sharpen fine things, never the outline.** Where the picture is drawn smaller than the screen, the last step in `painting/look.js` tightens windows, clouds and faces. Done everywhere, it gave his outline stairs. It costs about 2% of a picture without a graphics card.

**Words age too.** *"Rework the text also because you wrote it initially and not as per the latest version."* When the story, a picture or a power changes, read all the lines again in one go, as one list. What had gone wrong: one enemy with three names (something dark, chaos, what he took in), Umbra as "it" and "he", and no word about what the picture now shows. One name for one thing; the count of nine tells how far the dark came; the last line answers the first.

- **After two corrections of the same pose, change the idea, not the pose.**
- **Power needs its opposite first.** Half a second closed tight, then flung open in one drawing, then planted and shaking. The longest hold comes after the snap, never before it.
- **Brief is what makes it powerful,** and the quiet after it makes the birds more beautiful. It grows with every building he frees.
- **Bright behind him, not on him.** The first version was all light, and his face and coat were gone. A flame with a dark, hollow middle makes him the clearest thing in the picture.
- **Glow is written in alpha.** Anything blended over the picture with its own alpha also writes glow, and burns out. Use `blendSrcAlpha: ConstantAlphaFactor` with a small `blendAlpha`.
- **Small round things get an ink outline and turn into eggs.** Let them skip the depth buffer (`depthWrite: false`), and shrink them near the camera.
- **Borrow the feeling, not the picture.** Rising hair and an aura belong to a whole kind of story. The colours, the ink, the drops from the lake and the hero are ours.
- Hair can stand up without new models: push the vertices that are hair away from the skull, more at the tips, in locks (`uSurge` in `heroMaterial`).

## "A lot of postures still look off", and "he's still glitching"

- **He had no fingers and no punch.** Each hand was one stiff piece, and every hit in the game was the flying pose. The owner felt it for days as "off". Before polishing poses, list what the body *cannot do*. `FINGERS=1` in `hero/export3d.py` now gives every pose a grip, from open to fist.
- **Redraw the whole book, not the one pose that was named.** Rules that fixed nearly all of them: one foot forward and shoulders turned, with level hips; one line through the body; no twinned limbs; palms face the thighs; a fist only when he means it; the hand continues the forearm.
- **A closed fist**: the three joints bend about 180 degrees together. More, and the fingertips come out through the back of the hand. The thumb lies across the fingers.
- **A blow is three pictures**: wind-up, contact 0.125 s later, follow-through. Start the wind-up early enough that contact falls exactly on the hit (`blow`, `land` in `painting/game.js`). Bring the fist to the body: he used to stop two metres short.
- **Whoever is hit must already be folded in the picture where time stands still** (`snap` in `painting/shades.js`). A blend that starts after the freeze throws the best picture away.
- **No somersault on the way in.** The dash began with a flip, so he punched curled up like a ball.
- **An arm that reaches must take its hand from a pose made for reaching.** A resting hand held out hangs like a claw. Seen only in the close-up.
- **When the same glitch is reported again, measure him, the camera and the thing.** For the lanterns we had only moved the lanterns. The real cause: his clock moved once per picture while his place moved in fixed steps. Now both move once per picture (`soar`). Worst jump in speed between two pictures: 6.3 to 1.8 m/s at 60 Hz, 73.6 to 0.8 at 144 Hz.
- **Look at a fight as a strip of still pictures** (`painting/hits.cjs`). At full speed every one of these faults hid.
- **Draw him where the blow lands, at once.** The picture runs one step behind his real place. In two hits out of three the freeze showed him metres short, until `land` moved the drawn place too.

## "Why are the hands being so weird?"

- **Look at hands close up before calling them done.** From far away a bad hand only feels "off". `painting/pose-wall.cjs` with `R_Hand` or `L_Hand` and a close view shows it.
- **A loose hand is not a half-made fist.** It hardly bends at the knuckles, more at the middle joint, and a little at the tip (0-25, 29-35, 13-15 degrees, from google/xrblocks). One number for all joints gives a sharp L.
- **All four fingers bend about the hand's own hinge.** Taken from each finger, the hinge tips over with it, and the first and little finger poke out of the fist.
- **"Still weird" after two repairs: stop bending joints and look at the whole hand in the game's own paint.** Three other things were wrong. The hands were enlarged by 17% on purpose, long ago (13% of his height, a real hand is near 11%). Hanging hands showed their backs to the front, like a gorilla: palms belong to the thighs, thumbs forward (`hang` in `hero/export3d.py` does it for every pose). And middle and ring finger shared their bones.
- **Take hands from animators, do not invent them.** The answer was in our own `library/motion` all along: every clip has thirty finger joints, and we had thrown them away. `hero/hands.json` now holds an open hand, a loose one and a fist, read from those clips. Before building anything, ask what our own files already contain.
- **What their hands do:** a loose hand is a cascade, first finger nearly straight, little finger most closed. A fist bends 78, 77 and 77 degrees, so the tips tuck in.

## "Why does he have slightly feminine poses."

Said on 25 December 2026, right after all the poses had been redrawn once more. The owner was right.

- **Cause:** poses taken from fashion figures. Hip pushed out, feet on one line, back arched, toes pointed, fingers soft and open. Our own rule of tilting shoulders against hips, taken too far, makes exactly that.
- **For Vesper and Umbra:** hips level and under him, feet as wide as his shoulders, back straight, feet not pointed, hands half closed. Open hands only where opening the hand is the meaning. `carried` in `painting/poses.py` applies this to the standing and flying poses.
- **Never the same on both sides still holds**, but get it from one foot forward, turned shoulders and different arms, not from the hip.
- **The walk counts most, he does it all day.** `Walk_Formal_Loop` is a catwalk walk. Now `Walk_Loop`, with each leg set 5 degrees outward (`APART`).
- **Look at a new wall of poses and ask "who stands like this?"** before asking whether it is beautiful.

## The throw, the cape, the light and the last suit

- **Two people who touch must be recorded together.** The throw is one recording of two athletes. Two separate moves never meet at the hands. While he swings, the thrown man's wrist is locked to Vesper's hand every picture (`job.hold`).
- **On the ground, keep both feet on the ground.** Moves lifted a little off the floor look weightless. Grounded copies of the blows end in `G`.
- **Never give a recorded move the name of a pose that exists** (`whip` was both, and the wrong one played).
- **A cape is a board until it has pleats.** Owner: "His cape can be better." The net that is simulated stays coarse and cheap; the graphics card lays a fine sheet through it and puts the pleats in there (`cape.js`, `CLOTH` in `look.js`). Then satin: dark valley, cloth, one hard band of light.
- **Try a lining against the light behind him.** A gold lining was fine in the street and mud brown in front of the moon. Deep red held in both.
- **A cape's edge stops on top of the shoulders.** Brought round to the front, it cut through the chest.
- **Power is a shape he stands in, not a fire he stands under.** Owner: the power-up "can look more aesthetic". A thick arch with an ink outline looked like a campfire. Three thin veils, bright at the edge and clear in the middle, with leaning flame tips. No thread of light crosses his face.
- **A saw-tooth needs a lean to become a flame.** Straight across, the jump in the wave is a cut; leaning outward it is a pointed tip.
- **What the gold leaves is the universe.** Owner: when he lets go it leaves "universe like black" down to his trousers, and his boots stay gold. Mostly black, little violet, round stars that move less than he does, a thin edge of light so the night does not swallow him, the gold seams kept.

## "Superhero poses, anatomy, parkour. First look for best material"

Said on 25 December 2026. The aim: no browser game with better fights, bodies, poses and action.

- **He had one flip for everything.** Dashes, vents, rails, wall jumps and hops all spun the same curled pose. It passed every fight review because we only ever filmed the blows. Film how he moves about, too (`painting/moves.cjs`).
- **The best material used the skeleton we already had.** Nine new moves went from a downloaded file to his body in under an hour, because the cutter, the exporter and the picture sheets were already here.
- **A random runner finds what a player test does not.** The scripted player goes from house to house. Somebody just roaming found that 26 of 175 cables ran straight through buildings, and he rode them through the walls. It had been so since the first version.
- **Never change his proportions unasked.** His head is about a sixth of his height. Real is a seventh or more, heroic an eighth. Shown to the owner as three pictures side by side.

# Fights

## "Atleast in browser games no one can have better fight scenes, human anatomy, and superhero poses better than us"

The owner named *Sleeping Dogs* as the fights to learn from. What we took: blows come in chains, the body answers the blow it got, and you see it from the side.

- **Recorded athletes beat blows we invent.** Every cross, hook, uppercut and kick now comes from a real person. We had redrawn ours three times and they still looked made up.
- **A boxer's legs stand on a floor.** Put him in the air and they look parked. Take the legs from a jump, the fists from the boxer, and tip the whole body into it.
- **The one who is hit sells the blow.** Straight blow: folds. From the side: the head goes first and drags the shoulders. From below: stretched off his feet.
- **Two or three blows, not one.** Each lands before the body has recovered from the last.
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
Coloured copies left standing after a dash end up behind a chase camera, where nobody sees them. Let them chase him at a little less than his speed and drift to the sides.

# The world

## About worlds that never end

- **More of the same is not more.** Each kind of district needs its own landmark, its own way to move and its own rule. Differences that change no decision are not noticed.
- **Make a place from its coordinates, not from chance.** The same address always gives the same place, so only what the player *did* has to be saved.
- **Check the generator in bulk.** 1,681 districts were compared by script; at first 387 shared a name or street with a neighbour, which nobody would have found by playing.
- **Remember choices.** Lit or dark, a district stays as the player left it, and the map shows it.
- **Go to the edge in tests.** The endless city broke assumptions everywhere: a comic page expected nine cages, and a flight test flew into the next district.

## About borrowed things, and the street

- **The owner said "the car etc aren't rendering well", and it was three faults, not one.** Stock models that never got the style, lamps that were never lit, and a road painted half a block off, under the houses. When one thing looks wrong, stand next to it and look at everything around it.
- **A recoloured stock model still looks borrowed.** Everything that stays on screen is drawn by the same hand: flat faces, one light, ink in the gaps, a hard streak on the glass.
- **At night a vehicle is its lights.** Headlamps, tail lamps, lit bus windows and the light they lay on the road do more than any detail on the body. A dark patch under it keeps it on the ground.
- **Photograph every place the player can stand**, not only the places the tests go. All the pictures were taken on roofs, so the street stayed wrong through many versions.
- **Simulate anything that moves by itself.** Minutes of traffic can be checked in seconds without a picture. It found cars that ran red lights, because they decided again on every frame. Decide once and keep to it.
- **Let a moving world run for ten hidden seconds** before the player arrives.
- When a generator loses a feature, keep using up its random numbers, or every place after it moves.

## About the street (24 December 2026)

- **Look where the player goes now.** Skimming brought him down to the pavement, where the walls were blank. Shops, painted shutters and doors changed the look of the game more than any other single step that week.
- **Paint it, do not build it.** All of it is drawn in the wall's own paint (`shop()` in `skyline/look.js`), with no new shapes. It goes dark and comes back with the building.
- **Printed dots are for small sizes.** Large ones on a wall look like leopard skin. Pen strokes suit big dark walls, one way only: crossed, they look like tartan, and wavy, like wood.
- **Wet asphalt pulls lights into tall streaks.** Mirrored windows looked like scribble. A few wide streaks look like rain.
- **Paint is not free.** The first version was about a quarter slower at street level. Skipping what is sunlit or far away brought it to 10 to 14% with software drawing. Not measured on a real graphics card.

## About big empty surfaces (roofs, 24 December 2026)
- **Half of every picture was one flat colour.** Players of a rooftop game look at roofs more than at anything else. Photograph the ground they stand on, not only the skyline.
- **Paint before props.** Skylights, painted suns, stripes, ball courts, tar patches and rain puddles are all drawn on the flat roof. No new objects, nothing to trip over, and the same time per frame in the software test (256 before, 263 after, on a computer without a graphics chip).
- **One idea to a roof.** The building's own number picks it. Some roofs stay plain, so the painted ones are noticed.
- **Tie the decoration to the main verb.** The skylights look into lit rooms, and go black when Vesper drinks the building. Now standing on a roof shows what he is taking.
- **Paint must lose to the hero.** The first version used pure yellow, cream and violet, and he vanished in it. Mix every paint with the roof's own colour until he is the brightest thing there.
- **A puddle that mirrors the top of a night sky is a black hole.** Bend the reflection down to the horizon, where the colour is.
- **Give a pattern a far version.** Past a certain size only its average colour is drawn, or it sparkles.

## About crowds

- **Measure the space first.** The pavement was one metre wide with lamp posts down the middle. Nobody could have walked there, so nobody would have looked right there.
- **Routes, queues and small dodges are enough** for passers-by. No path-finding library is needed.
- **Let the graphics chip swing the limbs.** 150 people with moving arms and legs cost two drawing calls and 600 triangles each.
- **People are believable when they answer.** Looking round, waving, pointing up and jumping back at a landing matter more than how they are drawn.
- **A perfect score is a reason to look again.** A crowd test reported no overlaps at all because half the people had no valid position, and every comparison with "not a number" is false. Count the invalid ones first, and always count who is not moving.
- **"Never appear in view" needs an exception for fast arrivals,** or every street he drops into is empty.
- Choose hair, coat and skirt separately. Whole ready-made characters repeat within one queue.

## People without models: pose a real body, keep the outline
Free body data (MakeHuman, CC0) posed by the bones, dressed, and reduced to a black shape behind lamplight gave warmth no small 3D figure did. `painting/shadows.py`. Trousers and sleeves must be drawn as cloth, or everybody looks undressed.

## Repeats are seen at once
Sixteen figures in hundreds of windows read as copies. What helped, in order: more figures (48), then a rule instead of chance for who stands where (column times nine plus floor times five, modulo thirty, keeps equal ones eighteen metres apart), then mirroring, small changes of size, and empty rooms. Chance alone puts twins side by side.

## About neighbours and small jobs

- **An empty roof needs a home, not a crowd.** One table laid for supper, a string of lanterns and somebody beside it changed the title screen more than any effect.
- **Light tells you where people are.** The homes were dark lumps until each stood in its own warm pool. Objects people own should be lit by their own lamp, not only by the sun.
- **Whatever the player is looking for is never in shadow.** The kite, the cat and the parcel are drawn flat and bright.
- **Pay in something that stays.** Points are forgotten. A lantern line that you can ride, and that is still there next week, is not.
- **Optional means optional.** Small jobs never move the mission's marker, never count towards it and go quiet in a boss fight.
- **One balloon at a time.** The nearest person speaks, and the caption steps out of the way.
- **Additive light on a bright floor turns white.** Mix towards the colour instead, and leave the alpha channel alone if it carries the glow.

## About people who remember

- One flat list of facts about the world, and a table of lines that each name the facts they need. The line that needs the most wins. General lines catch the rest. A new line is a new row, never new code (`skyline/talk.js`).
- Say a line once, ever, and only count it once he has had time to read it. When the good ones run out, say something very short.
- What he did for this very person beats everything they have heard about him. Without that rule the cat's owner talked about the street lamps.
- People give their name before their opinion.
- Two people who answer each other are worth ten who talk to him. One field in the row does it.
- Leave a pause between speakers. Back to back they become noise.
- Show it as well as say it: the rescued cat has kittens the next time, the kite has company.
- A speech bubble needs the speaker in the picture. While somebody talks he turns to them and the camera moves aside so his cape does not hide them.
- Tips belong at the edge as soon as a fight starts. Ours sat on top of the enemies.

## Soft is not blurred
The owner asked for the city to feel soft, like a painting. A brush filter over the old picture came back as "you've just made it vague". When a reference is named, open it, run it and read how it is made before changing anything. Halcyon turned out to be sharp paintings, mist, few colours and still water. The direction that followed, and what made it work, is in `earlier/painting-prototype/README.md`.

## A mirror costs less than it seems
A still-water mirror looked too expensive to keep, but most of its cost was the detailed hero, small trims and a second sky being drawn into it. Hide small things, use the lighter hero and draw the water first, and the flooded city runs about 5% slower than the dry one. Switch parts off one at a time to find the cost before lowering quality.

## Rare is what makes a thing dangerous
Every hut had the red energy: 234 of 284 buildings. Now only towers do, 55 of them, and only a few are in view. The same red means more, and there is somewhere calm to look.

## Anything pinned to a building goes on the building, not on its number
`world.js` sorts the buildings nearest first as he moves. Marks kept by slot number end up on somebody else's wall.

## Progress belongs in the world, not on top of it
Nine small windows with shapes under them, in a corner, were meant to show the whole path. To the owner they looked "erratic and random". If it needs a legend, it does not belong. What replaced them (since removed as well, see *Five corrections in one evening*): one star for each building freed, in an arch with the top stone missing. Nobody has to be told that something is still to come, and at the end it is him.
- Leave a gap in the shape of the answer. Unfinished shapes ask to be finished.
- Fill it from the outside in, so every new one points at the gap.
- Give each step two quiet seconds of its own, looking up, and a note that climbs.
- A thing in the sky needs a place to see it from. The first spot showed four of nine between two towers. Now the map is searched for open water with the whole arch clear, and no wire in front.

# Movement and powers

## About flying low (skimming, 24 December 2026)

- **Reward the dangerous line.** Gliding close above a street now carries him and speeds him up: 49 metres a second against 26 for the same glide high up, after the same 1.8 seconds. A tap of jump throws him out of it. The best place to fly is now the most exciting one.
- **At full speed, what stands still is not seen.** The first dust stayed where it was made, and the camera flew past it in a tenth of a second. It has to travel along with him, only a little slower.
- **Never make an effect once per picture.** Count it by time, or a slow phone gets a quarter of the dust.

## About chases

- **Let the thing that flees use the space nobody else uses.** The truck drives down the middle of the road, between the lanes. It needs no overtaking and hits nobody.
- **The city makes way.** Cars wait at the crossing it is heading for, and people step back or jump clear. That is cheaper than making the truck clever, and it looks better.
- **Keep it near.** It turns towards the player while the chase is on and slows down when they fall behind. Only when the time is up does it really leave.
- **A hit must keep you in the chase.** He bounces up with the truck's own speed, so the next dash is always possible.
- **An attack on a moving target must allow for its movement.** The dash was timed for a target standing still and ended just short. The player would only have felt that the game was unfair.
- **When a simulation reports a problem, print who and why before changing the game.** People were being hit because the test had not passed on the truck's warning. The first repair was made to the wrong thing.
- **Zero is believable once the same counter has caught something.**
- Slow test computers: wait in game time, not in seconds.

## Test the power with the real key
The hero could always glide, but from the ground he never got high enough to do it. Try each ability from where a player first stands, with the key they will press.

## Let powers be earned, and let one be seen
The owner wants a hero who starts as an ordinary person. Take away everything first, clothes and cape included, then give one thing back at a time. A power that can be worn is better than one that is announced: he takes the cape from the enemy who had it.

# Story and staging

## Ask what a scene is for before building it
"The first start playing scene should be like the main version" was read as the opening flight, and a whole flight was written. The owner meant the title screen. When a request can mean two scenes, show one picture of each first.

## The first page sells the game, so it is as loud as the game's best moment
The owner on the quiet title of the painting: "so boring. I want how it was in the original game". It had taken the calm look because the world is calm. The comic at full strength, the big printed name and the hard button came back, and the comic drains into the painting when play begins. Put the new first page beside the old one before calling it done. The last page may be quiet; the first may not.

## A story moment is directed, not just shown
The owner's words about the first cape scene: "needs to be more legendary and well made". It had been two figures where the fight happened to end, one camera, five seconds. What fixed it (`painting/cape-scene.js`):
- Choose the place. Search the map for open ground with the light behind and clear sky on every side, cut there under a short veil.
- One idea per shot, six shots, each with its own lens. Wide for who, close for the face, low for the power.
- Hold back, then let go: music out, wind only, no smile, until the one instant it lands. Then sound, comic colour and a frozen frame together.
- The object is an actor. The cape flies its own path, changes colour as it crosses the sun, and is bigger than real for its one shot.
- End inside play: the last shot is him leaving the ground, and the player already has the new power in the air.

## The moment he becomes a superhero

The owner: the cape "immediately after the fight and not later", "a more legendary scene with the appropriate music". And: "the villain also uses the super hero landing. Fix from there as well".

- **Measure a pose before you argue about it.** `python3 painting/touch.py painting/hero.js`. The landing had been judged by eye three times; one measurement said the shin was inside the chest.
- **When a move is wrong for one character, look for everybody who uses it.** It was fixed on the hero and left on the villain, twice (his entrance and his attack).
- **A villain arrives in the opposite way from the hero.** Vesper bursts open. Umbra does almost nothing: upright, slow, no sound, one hand that closes. The less he does, the more the world breaks when he does it.
- **Give the reward at once, and then let the player use it.** The scene ends in the air, with the music still going and the controls back in the player's hands. A film that ends in a power you can use is worth twice the film.
- **Write the music to the film.** Pick a tempo where a bar is a round number of seconds (96 beats: 2.5 s), put the cuts on bars, and put the landing on the first beat of the loudest bar. Same tune as the whole game: alone and minor before, in major after. It is as quiet as possible until then; that is what makes it loud.
- **Put the light behind him.** One huge moon exactly behind his head, a low camera that backs away as he rises. One picture carries the scene.
- **Nothing may cross the hero or the lens in the great shot.** Give the crowd of things a shape with room inside it, and let them move out of his way.
- `classList.toggle(name, undefined)` flips the class every time. Always give it a real true or false (`!!`). It hid a whole scene behind the curtain, and the scene itself was fine.

## Step back for the big moment
A close camera made the most important act look like a blank wall. Seen from far down the water, level, with the waterline in the frame, the same act became the best picture in the piece.

## A scene needs a near and a far
In the cleansing the building was beautiful and he was a dot. Now the camera is close while it goes into him and while he falls, and steps back only when the lights return. Near for the person, far for what he did.

## A beautiful thing nobody sees is not in the game
The owner wants a game that is also an aesthetic, poetic micro experience. The first murals were perfect in posed pictures and invisible in play: he was thrown clear and the next fight came. Look at pictures from a real run, not staged ones. Then give beauty its own few still seconds, with no hints, no icons, and a key to skip.

## A pretty picture can still be the wrong gesture
Falling backwards into still water looked fine in a photograph. In play, the ninth time, it was a man being beaten. The owner: "isn't visually delightful". The gesture must say what he is doing, and he is mending. So he knelt, laid a palm on the water, and gold cracks ran out from it. (Later replaced by the landing and the birds; the rule stayed.) The hand causes it, the eye follows it outward, and the lights answer.
- For any move that repeats, ask: what does it say, where does the eye go, and is the last time as good as the first?
- Something should grow each time. Here the chaos coming off him does.

## The loud style has to leave when the feeling changes
A red comic stain stayed around him in the calmest shot of the game, because it faded at its normal rate. When a scene turns quiet, end the effect; do not wait for it.

## Words belong off the picture when nobody is playing
Captions over lit windows were hard to read. In every moment the player only watches, they sit in the dark bar below the picture. Anything that is always on the screen ("Sound on") goes away while playing.

## Light a still picture in layers
Judged by the owner as beautiful: *One window* (`art/one-window/`). Render the same view once for each light, save them apart, and add them in the page. Lamps can then flicker, dim and go out live, at the quality of a slow render, on any phone. Blender runs from Python with no window and no graphics card.

## Release needs a build, a held breath and a view
Letting go was a bar filling up while people cheered. What made it a release, in order:
1. **Build.** Voices, one at a time, each more personal. The last one is for him: "Now put it down. We've got you." His body opens with them: bent, floating, arms wide.
2. **A held breath.** Just over a second with no music and nothing moving but him.
3. **Then everything at once,** and the view turns round: we see from behind him what he did.
4. **One quiet line after.** "There you are."
- Promise it early. A few lanterns go up with every home, so hundreds at the end are an answer, not a surprise from nowhere.
- Things that fly past must shrink near the camera. The first lantern filled the whole screen at the best moment.
- Look at the big moment on a phone too. The buttons lay across it, and he stood half outside the picture. Now only one is left, and it says "Let go".
- Something has to be behind the person. Our spot favoured the wall with the painting, which had no windows, so nobody was there.

## The last act turns the first one round
If the whole game is taking, the end is letting go, with the same key. The meaning is in what the hand does, so it needs few words.

# Testing and speed

## About judging

- **The first photo tour found three faults in ten minutes that every test had passed:** street posts in front of the hero, shadow edges like stairs, and cars that all looked purple. See `critic.md`.
- **Things between the camera and the hero step aside.** `aside()` in `look.js` leaves out the part of a post or a bus that would cover him.
- **A shadow edge needs blurring and then cutting.** Average nine samples into a curve, then make it hard again. Sharpening four samples keeps the stairs.
- **Do not paint moving things in the colours of the background.** Violet and indigo cars were picked fairly and still vanished into a purple city.

- **Take the colour away.** `scripts/value.py` puts each picture beside a grey copy and a tiny one. Nine pictures of Vesper, 24 December 2026: whenever he flies, dashes or rolls with buildings behind him, he sinks into their lit windows in grey and is gone at thumbnail size. Against a plain roof or a dark wall he reads well. The windows are the brightest and busiest thing in the frame. Hue alone was holding him up. Fixed the same day: `quiet` in `look.js` drops the detail out of the walls right behind him, the way a comic drops a background out behind a figure. The first patch was too wide and put the whole skyline out. Keep it just wider than he is.
- **Look at what the markers cover.** In the same pictures the target marker sits on his back, one marker lies over the cage counter, and the message box covers his feet. Fixed: `clear` in `job.js` lifts a marker over his head and off the words, and the message box sits in a corner, where comic captions go. A marker that has just appeared must start in the right place, not glide there.

## About testing with human hands

- **A bot that never errs says nothing about difficulty.** `skyline/fair.mjs` plays with late eyes, crooked aim and wrong choices, without drawing, so a mission takes seconds. The first run showed that an average player was hit 0 or 1 times in a whole mission.
- **Check the test before believing it.** Its first results were nonsense, because the game had not started and only the test's clock ran. If an expert hand does badly, suspect the hand first.
- **Then look at where the shots go, not only at the result.** Faster and better aimed shots changed nothing. They missed by 10 metres, because speed itself is the shield of a fast hero. Danger must fit how the hero moves: here shots bend after you, and dashing through one shakes it off.
- **An enemy must not take away the only way to reach it.** The airship emptied the very buildings you launch from. Now you can pull that light back.
- **Six lucky games are not proof.** Six beginners all finished, so it was reported as fixed. The next six did not: three were stuck at the airship. Repeat with other luck before saying "always".
- **The last step of a won fight must be easy.** With every cage broken, players still had to land on a moving ship, and each miss cost 120 metres. Now lightning ties him to it from a distance.
- **Measure sounds inside the game's mix.** `skyline/soundlevels.mjs` found the warning before a shot at -50 while the music sits near -28: practically silent. Blows were nearly as quiet, and landing and explosions vanished on a phone.
- **Measure what the player hears, not the raw file.** The music for keeping the light is 5 dB quieter as a file, but the game already turned it up. Only about 1 dB is left. That warning was wrong.
- **Try a suspected fault before fixing it.** The picture did come back after a phone took the graphics away. What was missing was the pause and the shadows.

- **A test player cannot vouch for a person.** In a [record of thirteen AI-made games](https://github.com/wharton-generative-ai-labs/gamedev-skillset/blob/main/docs/GAME-LESSONS.md), one passed every check and its owner still called it "very very broken". The mouse had never been captured, and no bot noticed, because bots set the aim directly. Ours does that too. So aiming, touch, menus and understanding stay "not checked" until someone plays.
- **Ask what a warning looks like to a stranger.** In that record a deadly thing was taken for a reward while every test passed.
- **Check where things are, not what the variables say,** above all after a restart.
- **About 100 games for a direction, 200 for a verdict.** Six or twelve show only large faults. Near the middle, 100 games are still about 10 points out either way.
- **"Too hard here" means measure everything again.** One shared number moves every stage.
- **Do not blame the test player too fast.** One average player in six stood at the airship for 15 minutes. It looked like a clumsy bot. It was the game: the ship had swallowed the last light of the building he was drinking from, so his charge froze and nothing told him why. Whenever two things feed on the same thing, decide what happens when it runs out.
- **The same luck does not give the same game.** One stuck game finished when it was replayed. Record the path of every game that gets stuck while it happens.

## Test the picture the player gets, at the speed they get it
A jump in time during a test showed nine empty walls: the paint needs its five seconds. Check what a test skips before believing it.

## A test that skips ahead must arrive in the same state
The first photographs of the ending had no stars, because the shortcut to the end jumped over the moments that light them. Set what a player would have by then, or make the ending set it itself.

## Test an ending from its own beginning
A pretend player that must play everything first never reaches the end in a short run. Give it a way to start there, and one run for each ending, the bad one too.

## "The game is lagging. Why?"

Measured part by part before changing anything. Our machine draws without a graphics card, so only the ratios count.

- **The game's own thinking was under a tenth of the time. The rest was painting pixels**: the main picture, then the water's reflection at about half of that again, both multiplied by how sharp the screen is. Look there first, not at the number of triangles.
- **There were two different lags.** Slow all the time (pixels), and sudden freezes (something met for the first time). They need different cures. Umbra's arrival stopped the game for 0.9 s.
- **Loading a look is not enough. Draw it once, unseen, on the first page** (`ready` and `J.warm` in `painting/`). A driver finishes its work only at the first drawing. After that, no freeze was left in any fight we measured.
- **Let the picture adapt from the first page, not from the first step.** Sharpness is now settled about 3 seconds into play instead of 12 or more. A struggling machine also smooths edges more lightly. (It also drew the reflection every second picture. That was a mistake: see *"It's not moving smoothly"*.)
- **Drawing the depth of the city first gave nothing here.** Tried, measured, taken out.
- Compare at a fixed sharpness. The first comparison was wrong because the game had chosen a different sharpness in each run.

## "It's not moving smoothly. And the buttons could be bigger"

Said on 25 December 2026, minutes after the painting went public: the first report from outside our own tests.

- **Never share heavy work out over every second picture.** On phones the reflection was drawn in every other picture to save time. Heavy and light pictures took turns, and that is what stutter is. Draw it small, every time.
- **Even beats fast, and even beats sharp.** Our rule looked at the middle picture, so four late ones in ten counted as fine. Now one late in eight is too many (`painting/sharp.js`). If 60 cannot be held, show a steady 30.
- **Start a phone low and climb.** It used to start at one and a half times and work its way down while somebody was forming an opinion. Now it starts at one.
- **If lowering does not help at once, keep going.** The old rule went back up to full sharpness, because a screen can only show whole beats and the first step often changes nothing.
- **Test the rule on pretend phones** (`painting/sharp-check.mjs`): fast, slow, hot after three minutes, saving power. It takes a second and showed what no picture could.
- **"It still stutters a little bit", said later that day. An average hides a rhythm.** Every fourth picture took nearly twice as long (48 48 48 83): the shadow map was drawn again in one go every 12 metres. Now it is drawn unseen in nine pieces, one in each picture, and then swapped, and squares of the city the sun's map cannot see are skipped. `painting/even.cjs` shows the rhythm. Look for it before looking for anything else.
- **Everything done "every so often" is a hiccup.** The list of buildings was measured, sorted, filled in and sent in one picture in 24. Now each step has its own picture.
- **"It didn't stutter but the quality suffers sharply suddenly", the next answer from a real phone.** We had cured one fault with another: in a heavy moment the picture could lose 40% of its sharpness in one step, and we had even written that softer is forgiven. Soft is, sudden is not. Now: steps of .08, two bad seconds before anything happens, never under .85 while 60 can be held, then a steady 30 before going softer. `painting/sharp-check.mjs` fails on any drop over .1.
- **A screen changes its own pace.** Many phones show 60 on a quiet page and 120 when touched. We learned the pace once, on the quiet page, so pictures came unevenly in play. `sharp.js` now keeps learning it.
- **No small arrays in inner loops.** The camera's question "what is in the way?" got three times quicker and the cape a third quicker, with the same answers to the last digit (compare old and new by numbers).
- **Buttons for thumbs: 108 to 126 points across,** in an arc round the right thumb, words at 24 or more, and a stick of 130 to 158. Ours were 78 to 92 and passed every test, because a pretend finger never misses.

## About speed

- **Count triangles as well as draw calls.** 65 calls looked healthy while 562,000 triangles went by in every frame, whatever the view. Record each draw's size and sort the list; the waste is in the first five lines.
- The hero was drawn twice in full detail, once for himself and once for his outline. The outline never needed it, and in play neither does he. Keep full detail for close-ups.
- Anything repeated across a city needs a distance limit.

- **Slow is not the same as struggling.** Some phones draw 30 pictures a second on purpose to save power. `game.js` read that as trouble, blurred the picture in three steps within about seven seconds, and never sharpened it again. Found by calculation, not on a phone. Fixed in `sharp.js`, tried on pretend phones only. Lower quality only if it makes pictures come faster, put it back if it does not, and change it rarely. (Later replaced for phones: see *"It's not moving smoothly"*.)

## Bugs worth remembering

- **State that outlives a restart.** The light-off effect put the windows out again after they had been given back. Clear effects on restart, and test finishing, replaying and finishing again.
- **Frame-based timing.** The fight music never started on slow machines, because its meter moved per frame. Use elapsed time everywhere: `1 - Math.exp(-rate * dt)`.
- **Invisible things.** The gold sparks you were meant to aim at had never been drawn. If players need to see it, photograph it.
- **A sound in every state.** Measure what leaves the speakers. The code can say "playing" while nothing plays.
- **Effects near the camera.** Lightning, crowds and drones filled the screen up close. Scale or hide anything within about 3 m.
- **`//` inside a long one-line function** comments out the rest of it. Use `/* */`.
- **Mouse capture** makes the browser report one false jump, so ignore the first 200 ms. It also makes a headless browser crawl, so stub it in tests.
- **Waiting for seconds in tests** fails on slow machines. Wait for a state.
- **Counting things in tests.** A check expected four lit buildings and the street had eight. Read the expected number from the game.
- **Placeholder wording.** "0 burned and 0 fell" reads like a form. Leave out zeros and write for one, none and many.

## Close it and come back

The owner asked for it after the game was finished: "make the game continuable if I close it". Plan it from the first day in anything longer than ten minutes. `painting/keep.js` is the small part to copy; `pack` and `unpack` in `painting/shades.js` show what goes in.

- Keep facts, not the running game: which buildings, how many fights, how far the story is, where he last stood on the ground. Work the rest (powers, gold, hour, music) out from those.
- A fight or a film that was cut off starts again. Never wake the player in the middle of a blow or in the air.
- Save by itself, every two seconds and on `pagehide` and when the page is hidden. Phones often close a page without telling it.
- The first page says where he was in one plain line, and offers "Start from the beginning". The old evening is only replaced when the new one has something worth keeping.
- Name things by where they stand, not by their number in a list, and give the record a version. If it does not fit any more, start from the beginning without an error.
- Test by really closing the page, in every stage of the story, and once with storage blocked and once with a broken record.
- It lives in one browser on one device.

# How we work

## What closing the old gaps taught

- **An opening that shows everything** (`skyline/flight.js`). He is flying on the first frame, the player steers, and the loss of the power *is* the story: the street goes dark, and so does he. What it took:
  - Free flight would let a stranger crash or miss the view. A drawn path with room to steer around it feels free and always arrives.
  - A camera straight behind a climbing hero shows two boot soles and empty sky. Sit a little above, and lean towards the landmark.
  - Lights going out cannot be seen from overhead, because roofs have no windows. Look from about 35 degrees, and start only when the player is already looking.
  - Check the whole path against every building by calculation before looking at pictures.
  - The first lesson after the loss is how to get the power back, not the fifth.
  - Panels not drawn yet are pencil frames. An empty page looks broken.
- **What separates big-studio movement is invisible help.** From Insomniac's own slides on Spider-Man (link in the toolbox), then measured here with `skyline/courier.mjs`, 120 trips before and after:
  - People blame the game for a corner they clipped. So he clears roof edges he would just miss, and slips past corners he would just clip. Dead stops fell from 39 to 5.
  - Help only where he is already heading. The first version steered people around the very roof they wanted, and trips got slower. Stop helping when he steers at the wall, brakes or turns away.
  - After a lift over an edge, take the extra upward speed away again, or he sails past.
  - "Do not grab a wall yet" must mean the wall he just left, not every wall. That one rule caused the worst crashes.
  - Players go full speed and only then try to stop. Pulling back must brake hard, in every kind of flight. Roofs flown past fell from 0.56 to 0.34 a trip.
  - One camera rule for all moves beats a special camera for each. Speed widens the view, and a burst leaves the camera behind. Vesper already did this.
- **A crowd fight stays fair when few may attack.** God of War gives out a limited number of turns, and only to enemies the player can see. Vesper already does both (`F.atOnce`, `seen`). Not done yet: knocking a beaten enemy towards the middle of the picture, and an arrow for a threat behind you.
- **Growth the player can see beats numbers.** In Crackdown the city is the ladder: buildings that took a climb become one jump. For Vesper: reach, not percentages. Built on 24 December 2026 (`skyline/star.js`, `flight` and `reach` in `places.js`):
  - Hang the prize where he can see it before he can have it. The first star hung straight over the tower and nobody would have looked up. Now it leans out past the tower, and lit beads run down its chain so the eye follows it.
  - Prove the lock and the key with one test (`reach.mjs`): never without a relit street, yes from the tower with one, yes from home with four.
  - A gift that only just reaches is a gift that fails. Three seconds of flight worked for a perfect launch and failed one time in four otherwise. Four seconds, a wide catch and a gentle pull near the star made it six out of six.
  - Two choices, two kinds of growth. Giving back lends reach. Keeping makes him drink faster and dash more, and never gets him to a star. Neither can buy the other.
  - Test with the limits the player has. The first measurement tilted the view further than a mouse can.
- **Measure a snag, do not guess it.** Half of the first count was couriers braking on purpose. Look at single cases before changing the game.
- Next ideas: a tuning panel so the owner can shape the feel, things the player can build or change in a district, music for each kind of district, addresses that friends can share.
- **Written down is not the same as ready to use.** The owner asked for a floor and got a list of files to borrow from. Trying to start a different game from it showed that the controls, camera and sound could not be lifted without Vesper, and that nothing said where the anatomy came from. Test a handbook by starting something else with it.
- **A pretend player must not know more than a person.** Ours dodged attacks from behind that nobody could have seen, so the numbers said all was well. It now answers only what is on the screen, or what the game tells it.
- **Ask whether it could be seen in time, not whether it was seen.** Every shot is on the screen in its last instant. By that measure no hit came from behind. Counting only what was in sight for a third of a second, more than half did.
- **Let the player make something with the move they already have.** Painting needed no new screen and no brush tool: running paints, jumping changes the colour. Repeating every stroke round the middle makes a careless run look designed.
- **Shapes that cross must merge.** Outlining every stroke gave scribbles. Keep the ink of one colour on a sheet under its paint, and crossing lines become one bold shape with one clean edge.
- **Never wipe the old one until the new one exists.** Starting to repaint and walking off first erased the painting. The old one now stays until the new one has more than thirty steps in it.
- **Label what you store.** After a lot of collecting, nobody could say which guides had helped. Each one now says proven, read or barely used, with the reason.
- **First find out how much luck there is in the measurement.** The same game, measured twice with six beginners, gave 44 hits and then 32. Any change would have looked like a success. Use about twenty games on each side, and count hits per minute in short games.
- **Easing the attacks after two hits did nothing.** Longer warnings and fewer attacks for a while: 156 hits against 150 without, 24 games each. Taken out again.
- **The first shot from out of sight goes wide.** The idea is from BioShock. Beginners were hit from out of sight 28 times instead of 45, twenty games each. All hits together stayed the same, 98 and 95. So it is probably fairer, and not easier.
- **Throw the old place away last.** Every trip to a new district built 21 graphics programs again that the game already had. Keeping the old materials until the new district is ready brought that to none. `node late.mjs` counts it.
- **Make the world move because the player moved.** Wind alone is a screensaver. Washing that whips after Vesper as he passes tells the player how fast he is, without a number on the screen.
- **Never describe a project from its listing.** A search result was written down as a swinging game with its own skill. Opened, it was a quiet walking game with no skill at all.
- **A handbook must travel.** It was only useful inside its own repository until it was packed as a plugin. Pack it from the same files, with no second copy to keep in step, and test it from a folder that knows nothing.
- **Only what moves should pay for moving.** The wind first ran on every house and car and cost about 8% of the speed. Given only to washing, plants, parasols and trees, the cost could no longer be measured. Check that the "before" copy is really the old one: ours was once an older game still running on that port.

## Five corrections in one evening

- **A villain worth looking at is a hero who went wrong.** Umbra was an ink shape with a painted face, and the owner called him weird. Give him the hero's own body, skin and tailoring in other colours, and let the evil be something that happens *to* him: black climbing from hands and feet. Reuse the hero's material with its own numbers.
- **Use the effect the game already has.** "Chaos energy" meant the comic world spreading from him, as in the fights. I had made a new violet flame. Before inventing an effect, ask which existing one the words could mean.
- **A counter needs a reason in the story.** Nine stars were pretty and said nothing about people coming home. Removed. The lit windows already count.
- **How he deals with it needs cause and effect.** Taken in, carried, struck into the ground, gathered, let go, and the lamps light where it arrives. Each step causes the next, so nobody has to explain it.
- **A big landing needs its own low camera.** From above it was a dot.
- **Look at every pose on one sheet, front and side, on a plain ground,** before the owner finds the odd ones. What was wrong: flat on the ground, knees out like a frog in the air, both arms straight out, a twisted neck. What works: one long line, no two limbs doing the same, chest open, chin level. A game brings its own poses with `POSES_FILE`.

## Go back to the shelf
The handbook had been read for the first Vesper and hardly since, and the game had become something else. Going through it again with the new game in mind was quick. What it gave, December 2026:

| From | It says | Became |
|---|---|---|
| `library/game-audio/` | "Silence is a sound"; silence or a sparse bed when a boss is shown | The music stops while Umbra lifts his head, and before the city answers |
| `library/highest-bar/enemies/` | No character is a black silhouette; a boss is alive on every screen | His face, the light in its cracks, his own idle |
| `library/highest-bar/game-feel/` | Effects near the lens are capped; the big moment is rare | Lanterns shrink near the camera; only the ending gets everything |
| `library/highest-bar/quality-bar/` | When polishing stalls, change the method | A new gesture for the cleansing, not a better fall |
| `library/motion/` | Recorded moves we had never opened | The kneel, his walk, his stagger |
| `library/aesthetic/` | One subject; near, middle and far | The view from behind him over the city |

Looked at and left alone: hit markers, killcams, wave controllers, heads-up displays, auto exposure, light pools. They are for shooters or for realistic light, and this is a painting.
Still open from the same reading: nobody has listened to the sound on real speakers.
- Ask of each shelf: does this serve the feeling the game has *now*? Take three things, not thirty.

## Keep every finished version apart
While trying ideas, the original game's own folder was changed, fifteen files of it. A plain merge would have replaced the owner's original without a word. A new version goes in its own folder from the first line. Before any merge, compare the folders that were meant to stay the same.

## "I don't want to figure out the things we have already figured out"

Said on 25 December 2026, about this handbook, for at least the fifth time.

- **We had written down what we found and what went wrong, but not the way.** Every repository was in here, and still a newcomer had no order to follow, no script for an empty machine, and numbers from the older game. Now: `from-zero.md`, `library/setup.sh`, and *The numbers of the painting*.
- **Several tools were not saved at all.** The ones that measured lag and stutter, played on a phone and looked through recordings lived on a machine that gets wiped. A tool used twice goes into the repository the same day.
- **File by subject, not by date.** Asked to tidy up, we found the two longest pages in the order things had happened. The same warning stood in three places and a pack had been called "kept for later" after it was in use. Put each new note beside its neighbours, and take out the one it replaces.
- **Old attempts live in `earlier/`,** so the first page of the repository shows only what matters now.
- **Test a handbook like a game: from a clean copy, with nothing else.** Take a fresh copy, follow only what is written, and compare the result. It takes minutes. Reading it over again proves nothing, because the reader already knows the answers.

## Not solved yet

- The painting, 25 December 2026: every fight and both endings were run by a pretend player, and since then from start to end in one sitting, several times. No person has played it, it has not been on a real phone, and its sounds have not been judged by ear.

- Difficulty is tuned with simulated hands only. No person has been timed yet.
- Not measured on a real phone or graphics card, and never heard by the one who wrote the music.
- **Vesper against the highest bar, 24 December 2026, judged from its own pictures.** Holds up: the city, the comic look, one great verb. Falls short, worst first: (1) the opening was a nearly blank page and then a hero standing still under an instruction (rebuilt the same day, see below); (2) nothing grows, so the second evening plays like the first (built the same day, see below); (3) the player is alone, while four of the five best contest games are shared; (4) large plain roofs right under the camera; (5) distance markers cover the score labels.
