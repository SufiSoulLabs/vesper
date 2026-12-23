"""Quick look at Vesper: python look.py OUT.png"""
import sys
import tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / ".claude/skills/character-animation-pipeline/scripts")]
import vesper as V
from draw import draw, shine
from PIL import Image
from poses import POSES
tmp = Path(tempfile.mkdtemp())
S = 640
im, mk = Image.new("RGB", (S * 4, S * 2 + S // 2), "#2a2f5c"), Image.new("L", (S * 4, S * 2 + S // 2))
c = V.build(V.make_faces(tmp))
for n, (k, f, w) in POSES.items():
    c.animate(n, {0: k, 24: k}, 24, True)
def put(x, y, *a, **k):
    i, m = draw(c, *a, **k); im.paste(i, (x, y), i); mk.paste(m, (x, y), m)
c.use("stand")
for i, az in enumerate((-30, 0, -90, 180)):
    put(i * S, 0, 0, S, "idle", POSES["stand"][2], azimuth=az, elevation=2, scale=1.32, at=(0, 0, .57))
for i, f in enumerate(V.FACES):
    put(i * S // 2, S, 0, S // 2, f, POSES["stand"][2], line=.7, azimuth=-22 if i % 2 else 0, elevation=0, scale=.34, at=(.01, 0, .985))
for i, n in enumerate(("blast", "land", "leap")):
    c.use(n)
    put(i * S, S + S // 2, 0, S, POSES[n][1], POSES[n][2], azimuth=-62 if n != "land" else -52, elevation=2, scale=1.5, at=(0, 0, .55 if n != "leap" else .72))
c = V.build(V.make_faces(tmp, side="keep"), side="keep")
k = POSES["stand"][0]; c.animate("s", {0: k, 24: k}, 24, True); c.use("s")
im2, mk2 = Image.new("RGB", (S, S), "#2a2f5c"), None
i, m = draw(c, 0, S, "skeptical", POSES["stand"][2], azimuth=-30, elevation=2, scale=1.32, at=(0, 0, .57)); im2.paste(i, (0, 0), i)
im = shine(im, mk, (255, 170, 70)); im.paste(shine(im2, m, (170, 90, 255)), (3 * S, S + S // 2)); im.save(sys.argv[1])
