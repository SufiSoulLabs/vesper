# Vesper, the 3D test

One question: does moving feel incredible? Run, climb any building, glide, ride cables, pull the light out of a tower and launch.

- `game.js` movement, camera, input and effects. Every number that decides the feel is in `T`, at the top.
- `world.js` the city and the sparks. `look.js` the light, shadows, rooms behind windows and the printed-comic finish. `cape.js` the cloth. `sound.js` all sound, made as it plays.
- `hero.js` Vesper as a skinned 3D model with eighteen moves, from `../hero/export3d.py`. Rebuild with `pack.sh`. The person is built in `../hero`: `human.py` shapes the body, `vesper3.py` cuts the costume, hair and eyes, `face3.py` draws the face. `studio.html` shows Vesper on a turntable, up close (`#close`), or any moves as a strip (`#moves=sprint,roll`).
- `props.js` street and roof things, from `props.py`. `face.webp` is the face, `thief.webp` the wanted poster.
- `playtest.js` plays it with real keys and touches: `node playtest.js SCENE FOLDER`, with the folder served on port 8124. Scenes: glide, climb, drain, wall, rail, dash, roll, along, phone, phoneside.

The look has rules: tones meet in printed dots and never blend, far things misprint and never blur, speed leaves crisp copies, poses are held between drawings (`T.twos`), and sounds are lettered into the city.

Made with [three.js](https://threejs.org) (MIT), [KayKit City Builder Bits](https://kaylousberg.com) by Kay Lousberg (CC0) and recorded moves from the [Universal Animation Library 1 and 2](https://quaternius.com) by Quaternius (CC0). Vesper's anatomy starts from [MakeHuman](https://www.makehumancommunity.org) data (CC0). The comic rules were learned from [creative-skills](https://github.com/IshaanKalra2103/creative-skills) and [spiderverse-3d](https://github.com/ishuagrawal/spiderverse-3d) (both MIT). The cape follows the cloth method written up in [claude-mods](https://github.com/0xDarkMatter/claude-mods) `threejs-ops` (MIT). Licences are in `vendor/` and `fonts-LICENSE.txt`.
