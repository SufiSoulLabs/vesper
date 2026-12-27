# The hero and the villain

How real bodies and faces are built, with numbers: `library/anatomy/README.md`. This page is what went wrong here and what cured it.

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
- **A test that tested nothing must say so.** A later change delayed his entrance, and `duel.mjs` went on printing clean zeros for a rival who never came. It now fails when he does not arrive.
- **Rerun every check after the last change, pictures included.** Three faults in his clothes were only visible in new photographs, and one only from behind.
- **He learns how you fight, he does not get tougher.** After two hits with the same dash he slips the next one. More health would only make the fight longer. This makes the player try something else.
- **Every trick he learns needs an answer the player can see.** He lands badly, so a second dash finds him. A dive from above works too, and so does catching him in mid-leap. The sign over his head says "knows your dash", then "off balance". And the dash he slipped is given back, so nobody is left without a move.
- **Let him learn slower at the first meeting.** Learning after two dashes, simulated beginners beat him in 2 games of 20, against 5 before. With three dashes until he has been beaten once, and a longer stumble, it was 7 of 20. Average players: 10 of 20 before, 2 of 10 after. That is too few games to be sure either way, so watch it with real people.
- **Decide what counts as the same move.** Only the dash itself counted at first, so the glide right after it passed as something new and made him forget. He never learned at all until a test caught it.
- **Measure cost by switching the thing on and off in the same view.** Two separate moments compared two different views: it said 2,000 triangles, the truth was 78,000.
- **Time can run backwards for one frame** after a page has been busy. Never let a time step be less than zero.
