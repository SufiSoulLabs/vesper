# Vesper, the painting

A concept, not a finished game: one small part of a city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** Chaos got into the city. That is why it is flooded and nobody is home. Tall buildings are black glass with the sky lying in it; far out, where it is worst, they burn red. The water shows the city as it was: lamplight, and the people who lived there. He draws the chaos out of a building and its lights come back on, floor by floor, until the wall matches the water again.

**What it does to him.** He keeps the chaos in himself. It strengthens him and tries to corrupt him: a pack of his own shadows stands up out of his reflection, two at first, four with Umbra at the end, one more if the building was red. New chaos is black glass on him. Beating the shadows turns it to gold; a hit lets the black spread back. Every blow he lands turns more of his hair white, and that never goes back. Some chaos always stays: his hands remain black, and his dash keeps its colours.

**His powers come from it.** At the start he runs, jumps and glides (hold jump and the wind lifts him). The first chaos gives him the dash. Each pack he beats gives one more: running up walls, a second dash in the air, riding low over the water, a landing that hits. `S.has` in `shades.js` is the list.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the packs of shadows, the order his powers come in, and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).
- It ends at his peak. There is no ending yet.
