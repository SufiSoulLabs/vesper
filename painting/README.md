# Vesper, the painting

One small part of the city, playable. The world is a painting while he moves; a fight makes the comic spread from the blow, then the painting returns. Buildings lose their light, the water still shows them lit. The enemies are his own shadows, and each one makes him more solid gold.

It holds only the files that differ from `skyline/`. The main game is untouched.

    bash build.sh OUT_FOLDER       # lays these files over a copy of the rest
    cd OUT_FOLDER && python3 -m http.server 8171
    node play.cjs 60 300           # a pretend player with real keys; the first lines of the file explain the options

- `world.js` the flooded district, `look.js` painting, water, gold and spreading comic, `shades.js` the five shadows and every number that sets how hard they are, `game.js` movement and camera.
- `calm.jpg` and `heat.jpg` are from Halcyon (MIT, `paintings-LICENSE.txt`). The lettering is Cormorant Garamond (OFL, `calm-font-LICENSE.txt`).
- It ends at his peak. There is no ending yet.
