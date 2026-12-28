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
- The cheaper body used at normal distance had been cutting across colour edges, so clothes looked torn in play and perfect in close-up. `painting/making/lite.mjs` keeps the seams. Always judge the version the player gets.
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
- **A villain worth looking at is a hero who went wrong.** Umbra was an ink shape with a painted face, and the owner called him weird. Give him the hero's own body, skin and tailoring in other colours, and let the evil be something that happens *to* him: black climbing from hands and feet. Reuse the hero's material with its own numbers.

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
- **A test that tested nothing must say so.** `duel.mjs` printed clean zeros for a rival who never came.
- **Rerun every check after the last change, pictures included,** also from behind.
- **He learns how you fight, he does not get tougher.** After two hits with the same dash he slips the next one, so the player tries something else. More health only makes a fight longer.
- **Every trick he learns needs an answer the player can see,** and nobody is left without a move. Let him learn slower at the first meeting: with simulated beginners they then won 7 games of 20 instead of 2, too few games to be sure.
- **Decide what counts as the same move.** The glide after the dash passed as something new, and he never learned at all until a test caught it.
- **Measure cost by switching the thing on and off in the same view.** Two separate moments compared two different views: it said 2,000 triangles, the truth was 78,000.
- **Time can run backwards for one frame** after a page has been busy. Never let a time step be less than zero.

## Other people, whole and moving

- **Start from a real body of that age and build, never from the hero made smaller or wider.** `hero/folk.py` makes a woman, a child, an old man and a heavy man, and a new one is one entry and one function that dresses them.
- **Give each their own recorded walk and wait.** Filled in black, all four could be told apart at once. That matters more than their faces.
- **Actors who play "old" overdo it.** The stoop was taken back by 30 degrees (`upright`), and he became somebody with dignity.
- **Hair and hat are the outline.** With close-cropped hair the woman read as a man; a round cloud of hair and a band made her somebody.
- **Brows decide the mood.** Sloping in by a few degrees, everybody looked cross, the child too. Level, or raised in the middle, is kind.
- **Nostrils print as a black bar, bare toes show through shoes, a belt floats when he bends.** Smooth the first, cap the second, and let the third follow the skin under it (`worn`).
- **Two people touching:** use two who were recorded together, then make the hand arrive. Bodies of another size miss by 10 to 30 cm. `library/parts/touch.js` brings hand to hand, arm or back, turns the palm, closes the fingers, and moves whoever is too far away. `library/motion/folk.json` knows which hand rests where: it was measured, not guessed.
- **Every pair can touch, if one of them makes room.** `library/parts/touch.js` does it, whatever their size: *Two people who touch* in `../bodies-and-fights.md`.
- **Put other people beside the hero, in the same light, before calling them done.** Alone they looked fine to us; the owner saw "messy and shabby and not real". Beside Vesper the reasons were plain: a mouth painted on the nostrils, gaps between top and skirt, belts that floated. `painting/check/lineup.cjs` makes that picture. How `hero/folk.py` does it now:
  - *One map for every face.* All bodies from this data have the same points in the same order. Vesper's face says where brows, lips, beard and hairline go (`his()`), on any head. The joint called "mouth" is not the mouth.
  - *All clothes from one smooth cloth* (`fabric()`): no gaps, no creases. A skirt begins exactly on the edge it hangs from (`fall()`), and an apron follows the thigh, or the knee comes through when he walks.
  - *Black specks and dotted seams are not dirt but holes.* Divide neighbouring triangles together (`finer()`), and give a turned edge only to a real edge (`rim()`): a painted line is not one.
  - *Ink goes round people, never over a face or in a hollow*, where it prints as a crease.
- **A recording has a posture, and it may be a caricature.** Ours were actors playing "gangly teen" and "strong man": hips tipped back 20 to 30 degrees, chin up, arms held off. The owner: "Why are their postures weird." Measure the average lean first (0 is straight). Keep the movement, put your own stance under it (`STAND` in `hero/folk.py`), calm the sway of somebody who waits, and close the fingers a little: nobody recorded them.

## Things that went wrong with people in the second game (27 December 2026)

- **Too dark in a shader of your own.** `hero/folk.py` writes colours in linear light. three.js corrects that by itself, a raw shader does not: `pow(colour, vec3(1. / 2.2))` first. `skin` in `by-heart/cloth.js` is the example.
- **Her back hid the face that mattered.** A camera behind the shoulder is wrong for two people who touch. Stand square to the line between their heads and try both sides (`between` in `library/parts/film.js`). With a cape or a shawl, move towards the one who has none.
- **A sad person on a chair floated beside it.** Recorded pairs do not know our furniture. Read where the hips end up and move the pair until they are on the seat (`together` in `by-heart/game.js`).

## "The heroine could be way more attractive and look like a heroine" (27 December 2026)

The first Noor had a large head, short legs, a loose tunic, flat shoes and hair like a cap: a kind neighbour. What changed her, in order of effect (`noor` in `hero/folk.py`):

- **The outline.** 1.76 m tall with a head of .95, longer legs, a narrow waist in a cut jacket, two long tails of cloth behind, high boots. She must be a heroine as a black shape first.
- **Hair with a direction.** Swept back from a hairline that dips in the middle, two thin locks lying along the cheeks, and a long braid that swings (`library/parts/braid.js`). Thick locks standing off the head look like horns.
- **A face with bones.** Higher cheeks, a narrower chin, fuller lips, eyes lifted at the outer corner with one short drawn stroke. A long stroke looks like a scratch.
- **Something of her story on her.** Her grandmother's red thread ties the braid.
- **No cape on her, and a shawl must be a shawl** (the owner, 28 December 2026: "It doesn't suit her", then "If it's a shawl it should look like a shawl"). What she wore was a cape painted as one, and it hid her waist, coat and braid. A real one lies round the shoulders, comes to a point behind, meets at a pin on the chest, is open above and below it, and has a border and a fringe: `b.shawl` in `hero/folk.py`. Closed in front it is a poncho. Cut away what is under it, or it pokes through when an arm goes up. Whatever the story calls a thing, its outline must say so without the words.
- **Attractive means striking and sure of herself,** fully dressed. Never by showing more skin.
