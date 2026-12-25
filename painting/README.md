# Vesper, the painting

A concept, not a finished game: one small part of a city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** Chaos got into the city. That is why it is flooded and nobody is home. Tall buildings are black glass with the sky lying in it; far out, where it is worst, they burn red. The water shows the city as it was: lamplight, and the people who lived there. He draws the chaos out of a building and its lights come back on, floor by floor, until the wall matches the water again.

**What it does to him.** At the start he is only a man: he walks, runs and jumps, in dull clothes, with no cape. He draws the chaos into himself. It strengthens him and tries to corrupt him: a pack of his own shadows stands up out of his reflection, two at first, four with Umbra at the end, one more if the building was red. The black climbs him fast; the gold, which is what he has mastered, follows slowly from his feet, and takes all of him only when Umbra falls. Every blow he lands turns more of his hair white, and that never goes back.

**His powers come slowly.** The first chaos gives him the dash. The shadows wear a cape and he does not: when the last of the first pack is on its knee he takes it off its shoulders, and with it he can glide. Then running up walls, a second dash in the air, and last riding low over the water and a landing that hits. `S.has` and `S.able` in `shades.js` are the lists.

**How it ends.** With every building, more people come back to their windows. When he is full, the black starts to close over him. Somebody he freed calls out. If he goes to them and lets go, with the same key he always took with, they cheer it out of him, every light in the city comes on, and his real colours show for the first time: now he is a superhero. If he keeps it, he becomes one of the shadows, until somebody remembers who turned the lights on. The cheering is made in `crowd.js`, without recordings; the two pieces of music were already in the main game's score.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the packs of shadows, the order his powers come in, and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).
- It ends at his peak. There is no ending yet.
