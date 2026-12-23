"""Draw every picture on the character sheet: python sheet_parts.py FOLDER"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / ".claude/skills/character-animation-pipeline/scripts")]
import vesper as V
from draw import draw
from PIL import Image
from poses import POSES
out = Path(sys.argv[1])


def put(c, name, tint, *a, **k):
    i, m = draw(c, *a, **k)
    i.save(out / f"{name}.png")
    g = Image.new("RGBA", m.size, tint + (0,))
    g.putalpha(m)
    g.save(out / f"{name}_glow.png")


for side, tint in (("give", (255, 170, 70)), ("keep", (170, 90, 255))):
    c = V.build(V.make_faces(out / "faces", side=side), side=side)
    for n, (k, f, w) in POSES.items():
        c.animate(n, {0: k, 24: k}, 24, True)
    c.use("stand")
    calm = POSES["stand"][2]
    put(c, f"{side}_stand", tint, 0, 1000, "idle" if side == "give" else "skeptical", calm, azimuth=-30, elevation=2, rim=(255, 150, 120) if side == "give" else (190, 130, 255), scale=1.38, at=(0, 0, .60))
    if side == "keep":
        break
    for n, az in (("front", 0), ("side", -90), ("back", 180)):
        put(c, n, tint, 0, 800, "idle", calm, azimuth=az, elevation=2, rim=(255, 150, 120) if side == "give" else (190, 130, 255), scale=1.38, at=(0, 0, .60))
    for f in V.FACES:
        put(c, f"face_{f}", tint, 0, 520, f, calm, line=.75, azimuth=-14, elevation=0, scale=.33, at=(.005, 0, 1.012))
    for n, az, s, z in (("blast", -62, 1.55, .52), ("land", -52, 1.45, .42), ("leap", -62, 1.55, .70)):
        c.use(n)
        put(c, n, tint, 0, 1500 if n == "blast" else 800, POSES[n][1], POSES[n][2], azimuth=az, elevation=2, rim=(255, 150, 120), scale=s, at=(0, 0, z))
