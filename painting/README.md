# Vesper, the painting

Playable from beginning to end, and after it. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** The first page is the comic at full strength, as in the main game. Then a short film (`why.js`, half a minute, any key skips it) says who he is and why he can do it. He lit the city's lamps every evening, until the light stayed in his hands. A darkness put out every window, and his own building was the last. He put his hand on the wall; the darkness went into him, and the light in his hands held it there. Now its strength is his. He goes, knowing that it will fight him for control. After that the city is flooded and empty; far out, where it is worst, it burns red. The water shows the city as it was.

**What he has to do.** Nine buildings, in three groups of three, and then Umbra. Nothing counts them but the city: more windows lit, more people home. At the end he becomes the evening star.

**The darkness has a will** (`will.js`, all numbers in `WILL`). It calls in a fight from the fifth on, and from the sixth building near lit windows. The first four fights are his own. This is not a choice between good and evil: wanting control is what the darkness is, he knows the price, and the struggle comes with the power. Hold E to keep control. Do nothing for two seconds and it takes over: he hits twice as hard and nothing hurts him, and afterwards it drinks light from a saved building. Every time it takes over, keeping control gets harder; every time he holds, he wins a step back; and holding on always wins. Buildings 1 to 3 are held; 4 to 6 it escapes as a flock and is chased; 7 to 9 it holds him, and he has to let go in time.

**What it costs when it takes over.** The rooms stay dark until he lights them again by holding E there. What he owes is shown by the city, in dark windows and a dead painting, and not by a second sign on his body. The painting on that home dies (`W.wither`) only if the player does nothing: one press while he drinks, or letting go at the wall, saves it (`g.spared`). From the first time on, a thin line of red fire runs round him (`J.aura`, `uGlow`), and it stays thin. Once, when it has won again and again (`GAZE.yes`; holding on takes one back), he looks down and sees his reflection become Umbra (`uTwin`). Before that the water shows nothing wrong.

**Two last acts** (`asked` and `ending` in `shades.js`). With less than a third of the light drunk (`S.owes`), the people help him let go. With more, the darkness tells him to let go of E, once to three times. Keep holding and he gives every light back. Let go and he becomes Umbra in red (`uUmbra`), until one window lights, then the street, and the people call him home (`RESCUE`, `J.back`). Holding E brings him back in about four seconds; doing nothing brings him back too, only slower. Nobody can lose him. The last page counts the buildings it never touched.

**Cleansing.** Only towers hold the dark; low houses are simply dark or lit. Far out, where the darkness has won, their windows burn red, and freeing one of those brings a stronger enemy. He holds his hand on one until all of it is in him, and what comes off him is the comic itself: the inked red world spreads from him over the painting, wider with every building (`J.flow` in `shades.js`). He falls with it burning round him, sets his feet on the water, closes round it, and then it takes him (`surge.js`): the light goes out, a black lotus opens under him and folds shut over him, and a red sun comes up behind the closed flower. At the first building it reaches his chest, at the ninth it covers his face. Every time, the dark closes over all of him and for a moment he is gone. Then gold comes through the cracks, he bursts it from within, the red sun turns to dawn, and all of it shrinks into his hands. He opens them, and it leaves as swallows of light (`swallows.js`) that circle him once and fly home. Where they arrive, the lamps come on, from the water upwards. The painting is back.

**What his clothes say.** Ivory: only a man. Black: the darkness he has consumed to save people. Gold: the darkness he has mastered; it fills his boots and stops there, and after that every win makes the seams of his coat burn brighter. Red: the darkness winning over him, and nothing else. A fight or a hard blow never colours him. Only when the darkness takes hold of him do his clothes turn red from the hands and feet inwards and his eyes glow, and they turn back when it is over; his face and neck stay his own (`uRed` in `look.js`; `check/red.cjs` counts that he is never red without it). Afterwards a thin line of fire stays round him. All red for good is only the fall at the end. Only the water, when he empties a building, swallows him whole in black. So for most of the game he is black above gold boots, close to the suit he ends in. The night sky: free. One meaning for each colour, and nothing else may use it. His golden right arm, the lamplighter's, is the one thing that never changes colour, not even inside the lotus.

**He grows.** He begins lean, and every black lotus leaves his muscles 5% bigger: chest, shoulders, arms and thighs, not head, hands or boots. After five he has the body he was first made with, after nine he is a giant beside the man who started (`bulk` in `game.js`, `check/grow.cjs`).

**What it does to him.** At the start he is only a man: he walks, runs and jumps, in an ivory tailcoat (`hero/evening.py`), with no cape. The dark he draws in strengthens him and tries to corrupt him. The black climbs him fast; the gold, which is what he has mastered, follows slowly from his feet to the top of his boots. Every blow he lands turns more of his hair white, and that never goes back.

**His powers come slowly.** The first building gives him the dash: a long low stride on a roof, one turn and thrown open in the air, fist back at an enemy. Then running up walls, and a second dash in the air. After the first three he can glide, on what he carries; there is no cape yet. Low and fast over the water the same glide stops sinking, and a tap of jump hops off it; that is part of the glide, not a gift of its own. The one line about it comes when a player finds it. After the fifth win he can fall through the water into the city it remembers, after the seventh his landing hits everybody near him, and the cape brings flying. With every win he also runs faster and jumps higher; his blows never get harder, except for the few seconds in which the darkness fights for him. `S.has` and `S.able` are the lists.

**How it ends.** With every building, more people come back to their windows. Umbra wears a cape. When Umbra is beaten he is full, and the black starts to close over him. If he goes to somebody he freed and lets go, they talk him through it, one line at a time, and lanterns rise past him as his body opens. When the last of it is out, the music and everything else stops for a breath. Then every light in the city comes on, everybody sends up a lantern (`lanterns.js`), and we see it from behind him. If he keeps it, he becomes one of the shadows, until somebody remembers who turned the lights on. What he let go of stands up in front of him and gives him the cape. He leaves the water and does not come down: we watch until he is too small to see, and then there is a star, the tenth, and gold runs down both sides of the arch. Vesper is the old name of the evening star. The cheering is made in `crowd.js`, without recordings.

**The lamp that calls him** (`calls.js`). In the dark building nearest to him one person still holds a lamp to the glass; the first is a child with a bear. It fills one real window of the drawn grid, breathes in gold, and two soft notes come from its side, on the score's own bar and chord, 8 dB under the music. When a corner hides it and he runs the wrong way or stands lost, a few small lights slip past him along the real way through the streets; when he goes right, he sees nothing. As he walks, the lamp goes with him from building to building, always to a window ahead of him. Nothing in fights, films or talks. `check/calls.cjs` sends strangers after it, to one building or through all nine; `check/tower.cjs` chases the darkness up the tallest tower.

**The walls.** After each of the nine fights the game goes still for a few seconds: paint arrives on the wall of the building he freed, and candle boats go out over the water. Nine paintings that say nothing about the game: flowers, fish, a feather, a moth, birds, and more. Any key moves on. `making/graffiti.py` makes them, `seat` in `shades.js` picks the wall you can best stand back from.

**It remembers.** From the first building on, the evening is kept in the browser (`keep.js`), and the first page offers to continue. A fight or film that was cut off begins again. When he becomes the star, the story's record is cleared and his city is kept.

**The star comes home** (`home.js`). After the ending the first page shows the evening star, and calling him brings him down in his last suit over the finished city: no enemies, no tasks. Every real day has its own weather and one lantern on another roof, with one sentence from the person who lit it. Each lantern he finds stays in his sky. The record is `vesper-star`, separate from the story, so starting again never costs it. `check/home.cjs` plays three visits.

**Through the water** (`deep.js`), from the fifth win on, for fun and never in a fight, on no key at all. He falls into the water from high up while he moves, goes through his own reflection, and is for a breath in the city it remembers: upside down, every home lit, himself in his first clothes. It turns over, he is high above the real one about a hundred metres on, and the lights go out from him outwards. `dives`, `dive` and `under` in `game.js`; `outlet` finds open water with nothing above it. That city costs nothing extra: `uMem` in `look.js` was there for the reflection, and `uDeep` says from how many metres on it holds. `check/deep.cjs` plays it and, with a name for a picture, draws one dive.

**The second star.** When the seventh lantern has gone up, another star lights, silver and small, opposite the sunset, and it stays (`DAWN` and `twin` in `home.js`, `other` in `game.js`). It grows a little with every lantern, flickers when Vesper is called, and answers when somebody looks at it for a moment. The game never says who it is. It is Umbra, and the door to the next story. `check/second.cjs` plays it.

**The night moves on.** Three homes in the last of the sun, three in the rain, three in the hour before dawn, and the ending under a low moon. One number, `uHour`, turns the colours (`hour()` in `look.js`); `hours.js` holds the clock, the rain and its sound.

**Umbra was a hero too.** The same body and skin as Vesper, in black and crimson with silver, and the dark he took in is climbing his arms and legs. His face is handsome, sure of himself, heavy-lidded, with one fine scar of fire (`making/umbra_face.py` draws `umbra-face.svg`, `umbra-face.webp` and `umbra-break.webp`). In `look.js` he is Vesper's material with his own numbers (`DARK`). **He is exactly Vesper's size, and better.** He aims sooner, comes faster and hits harder. When Vesper comes at him he either steps aside or takes the blow on his forearm and answers at once, and in a chain he still turns away the first blow. The way through is the counter: dash into him while he attacks. `lord(F)` in `shades.js` marks every number that is his alone. **He fights with Vesper's own powers.** First the dash. After three blows also the jump: a ring on the water shows where he will land. After six he puts his hand on a freed building and takes the lights back, until he is hit. Every blow opens his face further; `umbra-break.webp` holds where and in what order. When he comes down the music stops and we look at it once, close. In the last scene the cracks heal to gold. He also has his own way of moving; none of the hero's moves are borrowed for standing, warning or tiring.

**The throw.** Now and then a chain ends with him taking the man by the wrist, swinging him round and letting go, into another shadow or a wall if there is one to aim at (`swing` in `game.js`, `hold`, `strike` and `flung` in `shades.js`).

**The last suit.** When he lets go, the gold runs down out of him and leaves the night sky with its stars; the boots stay gold (`SPACE` in `look.js`, `uSpace`).

**Weight.** `library/parts/alive.js` lays over every recorded move what no recording has: his chest carries on when he brakes, a hit body shudders, and everybody looks at whoever matters.

**Fights without repeats.** He has over thirty blows on the ground. `plan` in `game.js` builds every chain from an opener, a middle and an end, always the ones not used for longest, and throws are rare. `check/repeats.cjs` plays whole fights and counts what comes back; `check/blows.cjs` draws any blow, wound up and landed.

**Leaps.** From a run he jumps straight on, and the leg that is in front stays in front; every third time with both feet together (`leaps` in `game.js`). `check/straight.cjs` measures it, `check/leaps.cjs` draws them from the side.

**Round a post.** Every rope hangs between posts. At the end of a ride, or with jump beside one, he takes it in both hands, pulls his knees in, kicks out level like a flag and flies round it. Point somewhere and he lets go that way. Point nowhere and he goes up and stands on the golden hand until you do. Running off a high roof at full strength he goes over in a flip (`seize`, `round`, `hang` in `game.js`). `check/poles.cjs` tests and draws all three.

**Footwork.** `footwork` in `game.js`: he falls into a run, skids out of it side on, and pushes off the other way when you pull back. `check/moves.cjs` films it.

**Contact.** `library/parts/meet.js` bends the arm or the leg (or brings the knee or the elbow) in the last twelfth of a second so that the blow lands on the body it was meant for, his and theirs, and holds the foot he runs on where it came down. `check/contact.cjs` counts the centimetres.

**When he is hit.** On the ground he stays on it: a light blow makes him stumble back (`reel`), a heavy one or a second one soon after takes him over his hand (`spill`). `check/hurt.cjs` plays it and counts, `WALL=1` with his back to a wall.

**The cape** is crimson with a gold hem, one pleated piece (`library/parts/cape.js`). It comes straight after the last blow. `cape-scene.js` holds two films with one table of times, `CUT`. In the first Umbra kneels, the cape crosses the sky and lands on him, he rises in front of the moon, and the player has him back in the air, flying (hold Jump to climb). It is cut to its own music, `making/cape-music.mjs`, which makes `cape.mp3`. Any key jumps to the landing, and later to the end. Then the weight comes, and he has to let go. In the last film he looks up and leaves: up through two threads of lanterns that make way for him, until he is the evening star (`SKY`).

**The people** are shadows on lamplit glass, never models. There are 48: 30 at home, 14 cheering, 4 rooms where somebody has just gone out. A rule in `look.js` sets them out so that the same one is never within eighteen metres of itself on a wall. `making/shadows.py` poses real bodies, dresses them and keeps the outline; `making/shadows_who.py` says who they are.

The public page, https://sufisoullabs.github.io/vesper/, is made from this folder by `.github/workflows/play.yml` whenever the main branch changes. `card.webp` is its picture on the website's home page, `share.jpg` the one shown when the link is shared.

This folder holds the game: only what differs from `skyline/`, which is untouched. `check/` tests it, `making/` is the workshop that draws, poses and composes what the game loads.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    bash check.sh OUT              # before a change goes out: builds it and runs the whole set, about six minutes
    node check/shades-check.cjs 8171     # do the enemies hang, jump, spin or flicker between poses? stuck, jumps and spins should be 0
    node check/will-check.cjs 8171       # what it costs when the darkness takes over, and that one tap saves the painting
    node check/alone.cjs 8171 OUT        # does he come alive when left alone, and stop when he is needed? faces.cjs: do face and eyes change?
    node check/words.cjs 8171            # does every line fit on every screen, phones upright too?
    node check/cape-air.cjs 8171 30      # and does it stay there when he flies, dives and flips, on a slow phone too?
    node check/waste.cjs 8171            # how much memory each picture throws away, and where
    node check/cape-check.cjs 8171       # does the cape stay on his back when he leaves for the sky?
    node check/play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

One thing at a time, all in `check/`:

| About | Which |
|---|---|
| His moves | `straight` jumps straight, `snap` limbs that jump between pictures, `slide` a standing foot that slides, `leaps` and `blows` pictures of every one, `tower` the chase up the tallest tower, `catch` one press of dash at what flies, `deep` through the water |
| Fights | `contact` blows that miss the body, `repeats` the same blow twice, `hits`, `hurt` how he takes a blow and bodies inside each other, `duel` whole fights with Umbra, `red` red only while the darkness has him |
| The story | `calls` a stranger finds the way, `border` no guide leads over the edge, `cleanse`, `moments` the big scenes from close by, `home` coming back on other days, `second` the second star, `phone` a finger on a phone |
| Pictures and pretend phones | `folk` the other people, `lineup`, `pose-wall` every pose at once, `roam`, `sharp-check` the sharpness rule |
| Speed | `smooth` uneven movement, `even` one heavy picture every so often, `scene-cost` one big scene |

`play.cjs` takes a time limit first: a whole game needs 700, from Umbra to the end (`0 9` last) 200. "NOT FINISHED" near your own limit is the limit, not a fault.

- `hero.js` and `hero-lite.js` are him in his evening suit; `making/pack-hero.sh` makes both, with the poses in `making/poses.py`. `check/pose-sheet.cjs` shows any of them from several angles on one sheet, and `check/touch.py` names every limb that passes through another.
- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the packs of shadows, the order his powers come in, and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).

The hound's body and moves: "Fox" from the Khronos glTF sample assets. Model by PixelMannen, CC0 1.0. Rigging and animation by @tomkranis, CC BY 4.0. Conversion to glTF by @AsoboStudio and @scurest, CC BY 4.0. Changed here: picture removed, points merged, drawn as a shadow.

The people and the painted figures start from [MakeHuman](https://www.makehumancommunity.org) body data (CC0).
