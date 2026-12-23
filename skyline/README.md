# Vesper, the 3D test

One question: does moving feel incredible? Run, climb any building, glide, ride cables, pull the light out of a tower and launch.

- `game.js` movement, camera, input and effects. Every number that decides the feel is in `T`, at the top.
- `world.js` the city and the sparks. `look.js` the light, shadows, rooms behind windows and the printed-comic finish. `cape.js` the cloth. `sound.js` all sound, made as it plays.
- `hero.js` Vesper as a skinned 3D model with eighteen moves, from `../hero/export3d.py`. Rebuild with `pack.sh`. `sheet.html#sprint,roll` shows any moves as a strip.
- `props.js` street and roof things, from `props.py`. `face.webp` is the face.
- `playtest.js` plays it with real keys and touches: `node playtest.js SCENE FOLDER`, with the folder served on port 8124. Scenes: glide, climb, drain, wall, rail, dash, roll, along, phone, phoneside.

Made with [three.js](https://threejs.org) (MIT), [KayKit City Builder Bits](https://kaylousberg.com) by Kay Lousberg (CC0) and recorded moves from the [Universal Animation Library 1 and 2](https://quaternius.com) by Quaternius (CC0). The cape follows the cloth method written up in [claude-mods](https://github.com/0xDarkMatter/claude-mods) `threejs-ops` (MIT). Licences are in `vendor/` and `fonts-LICENSE.txt`.
