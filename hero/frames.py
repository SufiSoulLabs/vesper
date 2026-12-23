"""Draw and pack every game move: python frames.py give|keep OUTFOLDER"""
import json
import math
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / ".claude/skills/character-animation-pipeline/scripts")]
import vesper as V
from actions import make_gait
from draw import draw
from PIL import Image, ImageFilter
from poses import POSES

side, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
SIZE, SCALE, AT, AZ = 460, 1.95, .62, -64
TINT, RIM = ((255, 170, 70), (255, 150, 120)) if side == "give" else ((170, 90, 255), (190, 130, 255))
F = lambda x, y, z, r=0: (x, y, z, r)  # noqa: E731
KEYS = {
    "jump": (dict(hip=(.0, 0, .02), lean=8, curl=-4, hips=(0, -8), chest=(0, -18), head=(-16, 6, 0), foot_r=F(.10, -.05, .27, -20), foot_l=F(-.12, .05, .02, -60),
                  hand_r=(.09, -.05, .150), hand_l=(-.06, .10, -.11), elbows=.5), "angry", 62),
    "fall": (dict(hip=(0, 0, .02), lean=10, curl=4, hips=(0, 8), chest=(0, 14), head=(6, 0, 0), foot_r=F(.13, -.05, .17, 5), foot_l=F(-.12, .06, .15, -40),
                  hand_r=(-.02, -.160, .070), hand_l=(-.03, .165, .060), elbows=.7), "idle", 118),
    "glide": (dict(hip=(0, 0, .04), lean=40, curl=-6, hips=(0, 0), chest=(0, -8), head=(-40, 6, 0), foot_r=F(-.27, -.05, .17, -50), foot_l=F(-.36, .055, .24, -58),
                   hand_r=(-.050, -.125, -.110), hand_l=(-.020, .150, -.080), elbows=.3), "skeptical", 74),
    "grind": (dict(hip=(-.02, 0, -.15), lean=16, curl=4, hips=(0, -40), chest=(0, -52), head=(-8, 40, 0), foot_r=F(-.14, -.06, .06, 0), foot_l=F(.17, .04, .06, 0),
                   hand_r=(-.150, -.070, .060), hand_l=(.150, .040, .050), elbows=.5), "skeptical", 70),
    "drain": (dict(hip=(-.01, 0, -.05), lean=-10, curl=-6, hips=(0, 14), chest=(0, 26), head=(-20, -10, 0), foot_r=F(.12, -.06, .06, 0), foot_l=F(-.13, .09, .06, 0),
                   hand_r=(.110, -.010, .140), hand_l=(-.09, .10, -.10), elbows=.6), "blink", 40),
    "blast": (POSES["blast"][0], "angry", 58),
    "land": (POSES["land"][0], "angry", 60),
    "hurt": (dict(hip=(-.06, 0, -.03), lean=-22, curl=-10, head=(14, 0, 0), foot_r=F(.16, -.06, .10, 25), foot_l=F(-.03, .06, .06, 0),
                  hand_r=(.12, -.10, .05), hand_l=(.13, .09, .02), elbows=.8), "sad", 20),
}


def scarf(wind, t, flap):
    """The two tails ripple: a wave that travels down the cloth."""
    r = {}
    for k, lag, more in (("A", 0, 0), ("B", 1.1, 7)):
        r[f"Sc{k}1"] = wind + more + flap * .5 * math.sin(t - lag)
        r[f"Sc{k}2"] = flap * 1.1 * math.sin(t - lag - 1.2) + 5
        r[f"Sc{k}3"] = flap * 1.7 * math.sin(t - lag - 2.4) - 4
    return r


c = V.build(V.make_faces(out / "faces", side=side), side=side)
jobs = []                                                             # name, action, frame, face, scarf
run = make_gait(24, .165, .34, lift=.115, knee=30, lean=17, push=62, bounce=.030, sway=.004, roll=2, twist=7, chest=11, tilt=1,
                arm=(-58, 34), out=12, bend=(72, 100), inward=12, shoulder=10, wrist=10, palm=20, grip=.6)
c.animate("run", run["keys"], 24, True, run["layer"])
for i in range(12):
    jobs.append(("run", "run", i * 2, "angry", scarf(68, i / 12 * 4 * math.pi, 13)))
k = POSES["stand"][0]
c.animate("idle", {0: k, 24: {**k, "hip": (0, .010, -.012), "curl": 3, "head": (6, 2, -3)}, 48: k}, 48, True)
for i in range(6):
    jobs.append(("idle", "idle", i * 8, "blink" if i == 5 and False else "idle", scarf(22, i / 6 * 2 * math.pi, 7)))
for n, (key, face, wind) in KEYS.items():
    c.animate(n, {0: key, 24: key}, 24, True)
    for i in range({"land": 1, "hurt": 1}.get(n, 3)):
        jobs.append((n, n, 0, face, scarf(wind, i / 3 * 2 * math.pi, 5 if n == "drain" else 12)))

cells, glows, meta = [], [], {}
for name, action, f, face, turns in jobs:
    c.use(action)
    im, m = draw(c, f, SIZE, face, turns, line=1.25, rim=RIM, azimuth=AZ, elevation=2, scale=SCALE, at=(0, 0, AT))
    h = c.arm.pose.bones["R_Hand"].tail
    a = math.radians(AZ)
    hx, hy = (-math.sin(a) * h.x + math.cos(a) * h.y) / SCALE * SIZE, -h.z / SCALE * SIZE
    box = im.getbbox()
    g = Image.new("RGBA", (SIZE, SIZE), TINT + (0,))
    a1 = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * .9)))
    a2 = m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(255, int(v * 1.3)))
    from PIL import ImageChops
    g.putalpha(ImageChops.add(a1, a2))
    glows.append(g.resize((128, 128), Image.LANCZOS))
    cells.append((im.crop(box), box))
    meta.setdefault(name, []).append({"hand": [round(hx, 1), round(hy, 1)]})

W, x, y, row = 2048, 0, 0, 0
place = []
for im, box in cells:
    if x + im.width + 3 > W:
        x, y, row = 0, y + row + 3, 0
    place.append((x, y))
    x, row = x + im.width + 3, max(row, im.height)
sheet = Image.new("RGBA", (W, y + row))
gs = Image.new("RGBA", (128 * 8, 128 * -(-len(glows) // 8)))
flat = [q for n in meta for q in meta[n]]
order = [q for n in dict.fromkeys(j[0] for j in jobs) for q in meta[n]]
for i, ((im, box), (px, py), q) in enumerate(zip(cells, place, order)):
    sheet.paste(im, (px, py))
    gs.paste(glows[i], (i % 8 * 128, i // 8 * 128))
    q.update(x=px, y=py, w=im.width, h=im.height, ox=box[0], oy=box[1], g=i)
sheet.save(out / f"{side}.webp", quality=88, method=6)
gs.save(out / f"{side}_glow.webp", quality=70, method=6)
(out / f"{side}.json").write_text(json.dumps({"size": SIZE, "scale": SCALE, "foot": round(SIZE / 2 + AT / SCALE * SIZE, 1), "moves": meta}, separators=(",", ":")))
print(side, sheet.size, len(cells), (out / f"{side}.webp").stat().st_size, (out / f"{side}_glow.webp").stat().st_size)
