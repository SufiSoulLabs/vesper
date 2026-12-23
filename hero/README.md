# Vesper

An original hero for a small superhero game, made for free from code. `vesper-sheet.jpg` is the character sheet.

- `vesper.py` body, outfit, hair and faces, in two looks: `give` and `keep`
- `poses.py` poses; `draw.py` ink lines and glow
- `sheet_parts.py FOLDER` draws every picture; `sheet.html` lays them out from that folder; `sheet_shot.js` saves the page

Needs Python 3.13 with the packages in `.claude/skills/character-animation-pipeline/scripts/requirements.txt`.
The page's fonts are Big Shoulders Display and Barlow (npm: @fontsource/big-shoulders-display, @fontsource/barlow), unpacked in `FOLDER/f/`.
`../wanderer` is an earlier character, kept as someone to meet in the city.

## The live 3D Vesper

- `human.py` shaped `body.npz` (kept here, so it need not be run again). `vesper3.py` cuts the costume, hair and eyes. `face3.py` draws the face. The beard is a thin layer cut from the face, and the hoops hang from the ears: `beard()` and `rings()` in `vesper3.py`. `splat.py` helps with quick pictures.
- `export3d.py` puts the body, the recorded moves and our own poses into one file:

```bash
python hero/export3d.py hero/body.npz OUT/hero.glb library/motion/universal-1.glb library/motion/universal-2.glb
```

`../skyline/pack.sh` does that and then packs the result for the game. For a new hero, copy `vesper3.py` and `face3.py` and change the clothes, hair and face there.
