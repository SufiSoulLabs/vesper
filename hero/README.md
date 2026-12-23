# Vesper

An original hero for a small superhero game, made for free from code. `vesper-sheet.jpg` is the character sheet.

- `vesper.py` body, outfit, hair and faces, in two looks: `give` and `keep`
- `poses.py` poses; `draw.py` ink lines and glow
- `sheet_parts.py FOLDER` draws every picture; `sheet.html` lays them out from that folder; `sheet_shot.js` saves the page

Needs Python 3.13 with the packages in `.claude/skills/character-animation-pipeline/scripts/requirements.txt`.
The page's fonts are Big Shoulders Display and Barlow (npm: @fontsource/big-shoulders-display, @fontsource/barlow), unpacked in `FOLDER/f/`.
`../wanderer` is an earlier character, kept as someone to meet in the city.
