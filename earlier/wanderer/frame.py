"""One picture of the wanderer for the game: python frame.py OUT.webp"""
import sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "hero"), str(HERE.parents[1] / ".claude/skills/character-animation-pipeline/scripts")]
import wanderer as W
from draw import draw
c = W.build(W.make_faces(Path(tempfile.mkdtemp())))
k = dict(hand_l=(.02, .10, -.155), hand_r=(.03, -.10, -.15), elbows=.6, head=(-14, 0, 0))
c.animate("s", {0: k, 24: k}, 24, True); c.use("s")
im, m = draw(c, 0, 380, "curious", None, line=1.3, rim=(255, 170, 130), azimuth=-50, elevation=2, scale=1.5, at=(0, 0, .70))
print(im.getbbox(), im.size); im.save(sys.argv[1], quality=88)
