# Vesper, the painting

A concept, not a finished game: one small part of a city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns.

**The story it tells.** Chaos got into the city. That is why it is flooded and nobody is home. The walls of the tall buildings show the chaos: black glass with the sky lying in it (B or the button shows the other idea, red light). The water shows the city as it was: lamplight, and the people who lived there. He draws the chaos out of a building and keeps it in himself. It strengthens him and tries to corrupt him, so each time a shadow of himself stands up. What he has just taken is black glass on him. When he beats the shadow it becomes gold, and he is faster and stronger. A hit lets the black spread through the gold. Every blow he lands turns more of his hair white, and that never goes back.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the five shadows and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).
- It ends at his peak. There is no ending yet.
