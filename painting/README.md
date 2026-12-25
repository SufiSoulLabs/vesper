# Vesper, the painting

A concept, not a finished game: one small part of a city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** Chaos got into the city. That is why it is flooded and nobody is home. Tall buildings are black glass with the sky lying in it; far out, where it is worst, they burn red. The water shows the city as it was: lamplight, and the people who lived there. He draws the chaos out of a building and its lights come back on, floor by floor, until the wall matches the water again.

**What he has to do.** Nine buildings, in three groups of three, and then Umbra. The small windows at the top left are the whole path. What comes out of him climbs as he does: first bats, then hounds, then rogues that look like him. The third pack of the bats and of the hounds is led by a rogue. Umbra comes last and alone, down out of the sky, and calls the others back while it fights. `S.packs` in `shades.js` is the list; `beasts.js` makes the bats and the hounds.

**What it does to him.** At the start he is only a man: he walks, runs and jumps, in dull clothes, with no cape. The chaos he draws in strengthens him and tries to corrupt him. The black climbs him fast; the gold, which is what he has mastered, follows slowly from his feet, and takes all of him only when Umbra falls. Every blow he lands turns more of his hair white, and that never goes back.

**His powers come slowly.** The first chaos gives him the dash. Then running up walls, and a second dash in the air. The first rogue he meets wears a cape: he takes it off its shoulders, and with it he can glide. Later come riding low over the water, and a landing that hits. `S.has` and `S.able` are the lists.

**How it ends.** With every building, more people come back to their windows. When he is full, the black starts to close over him. Somebody he freed calls out. If he goes to them and lets go, with the same key he always took with, they cheer it out of him, every light in the city comes on, and his real colours show for the first time: now he is a superhero. If he keeps it, he becomes one of the shadows, until somebody remembers who turned the lights on. The cheering is made in `crowd.js`, without recordings; the two pieces of music were already in the main game's score.

**The poem.** After each of the nine fights the game goes still for a few seconds: paint arrives on the wall of the building he freed, and candle boats go out over the water. Nine walls, nine lines, one poem. The first is painted upside down, because only the water can read it. Any key moves on. `murals.py` and `murals_nine.py` make the paintings, `seat` in `shades.js` picks the wall you can best stand back from.

**The cape** is one short film in six shots, `cape-scene.js`: two of him in front of a low sun, its face, his open hand, the cape crossing the sky, the cape landing, and the take-off, which hands straight back to the player. `CUT` holds every time in it. Any key after the first shot jumps to the landing.

**The people** are shadows on lamplit glass, never models: `shadows.py` poses real bodies, dresses them and keeps the outline; `shadows_who.py` says who they are. A room can be empty while the water still shows who lived there.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the packs of shadows, the order his powers come in, and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).

The hound's body and moves: "Fox" from the Khronos glTF sample assets. Model by PixelMannen, CC0 1.0. Rigging and animation by @tomkranis, CC BY 4.0. Conversion to glTF by @AsoboStudio and @scurest, CC BY 4.0. Changed here: picture removed, points merged, drawn as a shadow.

The people and the painted figures start from [MakeHuman](https://www.makehumancommunity.org) body data (CC0). The lettering on the walls is Sedgwick Ave Display (OFL, `mural-font-LICENSE.txt`).
