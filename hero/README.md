# Vesper

An original hero for a small superhero game, made for free from code. `vesper-sheet.jpg` is the character sheet.

- `vesper.py` body, outfit, hair and faces, in two looks: `give` and `keep`
- `poses.py` poses; `draw.py` ink lines and glow
- `sheet_parts.py FOLDER` draws every picture; `sheet.html` lays them out from that folder; `sheet_shot.js` saves the page

Needs Python 3.13 with a few packages: `bash library/setup.sh WORK` makes it, and prints the command that packs the hero.
The page's fonts are Big Shoulders Display and Barlow (npm: @fontsource/big-shoulders-display, @fontsource/barlow), unpacked in `FOLDER/f/`.

## The live 3D Vesper

- `human.py` shaped `body.npz` (kept here, so it need not be run again). `vesper3.py` cuts the costume, hair and eyes. `face3.py` draws the face. The beard is a thin layer cut from the face, and the hoops hang from the ears: `beard()` and `rings()` in `vesper3.py`. `splat.py` helps with quick pictures.
- `export3d.py` puts the body, the recorded moves and our own poses into one file:

```bash
python hero/export3d.py hero/body.npz OUT/hero.glb library/motion/universal-1.glb library/motion/universal-2.glb
```

`../skyline/pack.sh` does that and then packs the result for the game. 
**How large his head is** is one number, set at the very end: `HEAD=.91 bash painting/making/pack-hero.sh ...` (`head.py`). .91 makes him 7 heads tall, which is what the owner chose.

## His evening suit

`body-heroic.npz` is the body the painting uses: wider shoulders and back, narrower hips, stronger arms. `BUILD=heroic` before the `human.py` command makes it, and `SMOOTH=60` before the export irons the coat over it. `pack-hero.sh` sets that itself. `body.npz` is the first Vesper and stays.

`evening.py` is the same body, face, hair and golden arm in other clothes: an ivory tailcoat, dark trousers, tall boots. `SUIT=evening` before the command above chooses it. `../painting/making/pack-hero.sh` packs it for the painting. It is also the shortest example of dressing him again.

## A different hero

Copy this folder to a new one beside it (the scripts look for `.claude/` and `library/` next to their own folder), and work there. Vesper stays Vesper.

1. **Body.** `human.py` mixes real human shapes. The lists at its top set age, build, height and features. It needs the free MakeHuman data (CC0, 107 MB, so not kept here):

   ```bash
   pip download --no-deps anny==0.6.2 -d WORK && cd WORK && python3 -m zipfile -e anny-*.whl x && cd -
   python hero/human.py WORK/x/anny/data/mpfb2 WORK/x/anny/data/faceunits01/targets/faceunits WORK/body.npz
   ```

   The shapes to choose from are the file names in `mpfb2/targets/`. Unchanged, this makes exactly the `body.npz` kept here (checked 24 December 2026).
2. **Clothes and hair:** a copy of `vesper3.py`. **Face:** a copy of `face3.py`.
3. **Moves:** `export3d.py` lists the recorded ones it keeps, and adds poses nobody recorded. `MOVES="kneel:1:Fixing_Kneeling walk:1:Walk_Formal_Loop"` before the command adds more for one game only (name, library 1 or 2, clip); `../painting/making/pack-hero.sh` is the example.
4. **Look at the face** close up and tiny before anything else. What went wrong with Vesper's is in the game floor: `craft.md`, *Hero*, and `lessons/people.md`.

**Somebody who also runs, flies and fights:** add `acts` to their entry in `folk.py` (`noor` is the example). `python3 library/motion/clips.py` lists every recorded move.

**Other people are far quicker:** `folk.py` makes a woman, a child, an old man and a heavy man, dressed and with every move, with a face that feels. **They are ready in `library/people/`**, about 2 MB each. To change one or add somebody, without Blender: `python hero/folk.py WORK/x/anny/data/mpfb2 WORK/x/anny/data/faceunits01/targets/faceunits library/people woman`. A new person is one entry in `WHO` (body, face, skin), one in `STAND` (how they stand) and one short function that dresses them; `grandmother` is the shortest example. `bash hero/person.sh WORK grandmother` fetches what is missing, builds, and makes two pictures beside Vesper. Tried from a fresh copy on 27 December 2026: 69 seconds, most of it the pictures. Paint them with `folkMaterial` from `painting/look.js`, and look at them with `painting/check/folk.cjs`, which also fails when a hand does not arrive.

Vesper's own clothes do not fit another body: his shoulder guard did not. Most of the difference people see is clothes, hair and face, so expect the work to be in step 2.

A creature or an animal is not covered: this body is human.
