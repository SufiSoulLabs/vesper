"""Quick look: python look.py OUT.png"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / ".claude/skills/character-animation-pipeline/scripts")]
import tempfile
import wanderer as W
from PIL import Image
tmp = Path(tempfile.mkdtemp())
c = W.build(W.make_faces(tmp))
stand = dict(hand_l=(.02, .10, -.155), hand_r=(.03, -.10, -.15), elbows=.6)
c.animate("stand", {0: stand, 24: stand}, 24, True)
c.use("stand")
S = 620
im = Image.new("RGB", (S * 4, S * 2), "#17505a")
for i, az in enumerate((-32, 0, -90, 180)):
    c.view(azimuth=az, elevation=4, scale=1.5, at=(0, 0, .68), size=S)
    c.shot(0, tmp / "a.png", "idle"); a = Image.open(tmp / "a.png"); im.paste(a, (i * S, 0), a)
for i, f in enumerate(("idle", "curious", "surprised", "happy", "sad", "skeptical", "blink")):
    c.view(azimuth=-14 if i % 2 else 0, elevation=0, scale=.44, at=(0, 0, .90), size=S // 2)
    c.shot(0, tmp / "a.png", f); a = Image.open(tmp / "a.png"); im.paste(a, ((i % 8) * S // 2, S), a)
im.save(sys.argv[1])
