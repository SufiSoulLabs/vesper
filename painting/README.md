# Vesper, the painting

A concept, not a finished game: one small part of a city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** The first page is the comic at full strength, as in the main game. Then a short film (`why.js`, half a minute, any key skips it) says why he does it: every window had somebody in it, something dark got into the walls, the lamps went out street by street, and his own building was the last. He put his hand on the wall to hold it back, and it went into him instead. The lights came back on. So he goes to find the next one. After that the city is flooded and empty; far out, where it is worst, it burns red. The water shows the city as it was.

**What he has to do.** Nine buildings, in three groups of three, and then Umbra. Nothing counts them but the city: more windows lit, more people home. At the end he becomes the evening star.

**The darkness has a will** (`will.js`). It calls in a fight and, from the fifth building, near lit windows. Hold E to hold it back, or let it fight: twice as hard, unhurt, and afterwards it drinks light from a saved building until he is pulled away. Dark rooms can be lit again by holding E there. Buildings 1 to 3 are held, 4 to 6 the darkness escapes as a flock and is chased, 7 to 9 he has to let go in time. The last page counts the buildings it never touched.

**What a yes costs before the end.** The painting on a drunk home dies (`W.wither`) only if the player does nothing: one press while he drinks, or letting go at the wall that holds him, saves it (`g.spared`). The lights are lost either way, and relighting the home brings back both. The black stays on his body for as long as homes are dark (`J.mark`). Every yes makes the next no harder to hold (`w.yes`), but it always asks, and holding on always wins; every no wins a step back.

**What you see of it.** `J.sway` (0 to 1, from the yeses and the drunk light, and 0 until the first yes) draws a thin line of fire round his whole body (`uGlow`, the `glow` skin in `look.js`) and changes the man in the water (`uTwin`): his reflection becomes Umbra. Once, after the first yes, he looks down and watches it happen (`GAZE`). `uUmbra` dresses him in red when he falls.

**Two last acts** (`asked` and `ending` in `shades.js`). With less than a third of the light drunk, the people help him let go. With more, the darkness asks him to let go of E, once to three times (`S.owes`, `S.asks`, `S.yes`). Keep holding and he gives every light back. Let go and he becomes red Umbra over a dark city, until one window lights, then the street, and the people call him home (`RESCUE`, `J.back`). Holding E brings him back in about four seconds; doing nothing brings him back too, only slower. Nobody can lose him.

**Cleansing.** Only towers hold the dark; low houses are simply dark or lit. He holds his hand on one until all of it is in him, and what comes off him is the comic itself: the inked red world spreads from him over the painting, wider with every building (`J.flow` in `shades.js`). He falls with it burning round him, sets his feet on the water, closes round it, and then it takes him (`surge.js`): the light goes out, a black lotus opens under him and folds shut over him, and a red sun comes up behind the closed flower. At the first building it reaches his chest, at the ninth it covers his face. Every time, the dark closes over all of him and for a moment he is gone. Then gold comes through the cracks, he bursts it from within, the red sun turns to dawn, and all of it shrinks into his hands. He opens them, and it leaves as swallows of light (`swallows.js`) that circle him once and fly home. Where they arrive, the lamps come on, from the water upwards. The painting is back.

**What it does to him.** At the start he is only a man: he walks, runs and jumps, in an ivory tailcoat (`hero/evening.py`), with no cape. The dark he draws in strengthens him and tries to corrupt him. The black climbs him fast; the gold, which is what he has mastered, follows slowly from his feet, and takes all of him only when Umbra falls. The seams of the coat stay gold in the black. Every blow he lands turns more of his hair white, and that never goes back.

**His powers come slowly.** The first building gives him the dash: a long low stride on a roof, one turn and thrown open in the air, fist back at an enemy. Then running up walls, and a second dash in the air. After the first three he can glide, on what he carries; there is no cape yet. Later come riding low over the water, and a landing that hits. `S.has` and `S.able` are the lists.

**How it ends.** With every building, more people come back to their windows. Umbra wears a cape. When Umbra is beaten he is full, and the black starts to close over him. If he goes to somebody he freed and lets go, they talk him through it, one line at a time, and lanterns rise past him as his body opens. When the last of it is out, the music and everything else stops for a breath. Then every light in the city comes on, everybody sends up a lantern (`lanterns.js`), and we see it from behind him. If he keeps it, he becomes one of the shadows, until somebody remembers who turned the lights on. What he let go of stands up in front of him and gives him the cape. He leaves the water and does not come down: we watch until he is too small to see, and then there is a star, the tenth, and gold runs down both sides of the arch. Vesper is the old name of the evening star. The cheering is made in `crowd.js`, without recordings.

**The walls.** After each of the nine fights the game goes still for a few seconds: paint arrives on the wall of the building he freed, and candle boats go out over the water. Nine paintings that say nothing about the game: flowers, fish, a feather, a moth, birds, and more. Any key moves on. `graffiti.py` makes them, `seat` in `shades.js` picks the wall you can best stand back from.

**It remembers.** From the first building on, the evening is kept in the browser (`keep.js`), and the first page offers to continue. A fight or film that was cut off begins again. The record is cleared when he becomes the star.

**The night moves on.** Three homes in the last of the sun, three in the rain, three in the hour before dawn, and the ending under a low moon. One number, `uHour`, turns the colours (`hour()` in `look.js`); `hours.js` holds the clock, the rain and its sound.

**Umbra was a hero too.** The same body and skin as Vesper, in black and crimson with silver, and the dark he took in is climbing his arms and legs. His face is handsome, sure of himself, heavy-lidded, with one fine scar of fire (`umbra_face.py` draws `umbra-face.svg`, `umbra-face.webp` and `umbra-break.webp`). In `look.js` he is Vesper's material with his own numbers (`DARK`). **He is exactly Vesper's size, and better.** He aims sooner, comes faster and hits harder. When Vesper comes at him he either steps aside or takes the blow on his forearm and answers at once, and in a chain he still turns away the first blow. The way through is the counter: dash into him while he attacks. `lord(F)` in `shades.js` marks every number that is his alone. **He fights with Vesper's own powers.** First the dash. After three blows also the jump: a ring on the water shows where he will land. After six he puts his hand on a freed building and takes the lights back, until he is hit. Every blow opens his face further; `umbra-break.webp` holds where and in what order. When he comes down the music stops and we look at it once, close. In the last scene the cracks heal to gold. He also has his own way of moving; none of the hero's moves are borrowed for standing, warning or tiring.

**The throw.** Now and then a chain ends with him taking the man by the wrist, swinging him round and letting go, into another shadow or a wall if there is one to aim at (`swing` in `game.js`, `hold`, `strike` and `flung` in `shades.js`).

**The last suit.** When he lets go, the gold runs down out of him and leaves the night sky with its stars; the boots stay gold (`SPACE` in `look.js`, `uSpace`).

**Weight.** `alive.js` lays over every recorded move what no recording has: his chest carries on when he brakes, a hit body shudders, and everybody looks at whoever matters.

**The cape** is crimson with a gold hem, one pleated piece (`cape.js`). It comes straight after the last blow. `cape-scene.js` holds two films with one table of times, `CUT`. In the first Umbra kneels, the cape crosses the sky and lands on him, he rises in front of the moon, and the player has him back in the air, flying (hold Jump to climb). It is cut to its own music, `cape-music.mjs`, which makes `cape.mp3`. Any key jumps to the landing, and later to the end. Then the weight comes, and he has to let go. In the last film he looks up and leaves: up through two threads of lanterns that make way for him, until he is the evening star (`SKY`).

**The people** are shadows on lamplit glass, never models. There are 48: 30 at home, 14 cheering, 4 rooms where somebody has just gone out. A rule in `look.js` sets them out so that the same one is never within eighteen metres of itself on a wall. `shadows.py` poses real bodies, dresses them and keeps the outline; `shadows_who.py` says who they are.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    bash check.sh OUT              # before a change goes out: builds it and runs the whole set, about two minutes
    node shades-check.cjs 8171     # do the enemies hang, jump, spin or flicker between poses? stuck, jumps and spins should be 0
    node cape-check.cjs 8171       # does the cape stay on his back when he leaves for the sky?
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `hero.js` and `hero-lite.js` are him in his evening suit; `pack-hero.sh` makes both, with the poses in `poses.py`. `pose-sheet.cjs` shows any of them from several angles on one sheet, and `touch.py` names every limb that passes through another.
- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the packs of shadows, the order his powers come in, and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).

The hound's body and moves: "Fox" from the Khronos glTF sample assets. Model by PixelMannen, CC0 1.0. Rigging and animation by @tomkranis, CC BY 4.0. Conversion to glTF by @AsoboStudio and @scurest, CC BY 4.0. Changed here: picture removed, points merged, drawn as a shadow.

The people and the painted figures start from [MakeHuman](https://www.makehumancommunity.org) body data (CC0).
