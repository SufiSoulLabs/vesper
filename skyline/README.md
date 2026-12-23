# Vesper, the 3D test

One question: does moving feel incredible? Run, climb any building, glide, ride cables, pull the light out of a tower and launch.

- `game.js` movement, camera, input and effects. Every number that decides the feel is in `T`, at the top.
- `world.js` the city. `look.js` the sunset, ink and flat colour. `sound.js` all sound, made as it plays.
- `hero.js` Vesper as a skinned 3D model with ten moves, from `../hero/export3d.py`. `face.webp` is the face.
- `props.js` street and roof things, from `props.py`.
- `playtest.js` plays it with real keys and touches: `node playtest.js glide|climb|drain|wall|rail|phone|phoneside FOLDER`, with the folder served on port 8124.

Made with [three.js](https://threejs.org) (MIT) and [KayKit City Builder Bits](https://kaylousberg.com) by Kay Lousberg (CC0). Licences are in `vendor/` and `fonts-LICENSE.txt`.
