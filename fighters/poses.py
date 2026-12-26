"""Recorded moves as joint places, side view first (forward, up, sideways, in cm), for the shadows on the test page: python3 fighters/poses.py -> poses.json"""
import json, pathlib, numpy as np
from measure import book, places, B, I, CUTS, STRIKES, pair, strike
out = {}
for n, m in book['moves'].items():
    if n in ('swing', 'swung'): continue
    P = places(m, n in CUTS); P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; out[n] = np.round(P[..., [2, 1, 0]] * 100).astype(int).reshape(len(P), -1).tolist()
for n in STRIKES: out[n] = np.round(strike(n)[2]).astype(int).reshape(-1, len(B) * 3).tolist()
# Two people at once, 30 pictures a second: [first picture, the picture where he has hold of the other one, last picture]. Both stand round the middle between them, turned so that the other one is always in front
duo = {}
for n, (c, a, k, z) in dict(tackle=('w-legs', 12, 25, 51), throw=('w-down', 22, 30, 70), lift=('w-lift', 2, 8, 46), clinch=('w-tie', 8, 14, 50), waist=('w-waist', 0, 4, 28), pin=('w-top', 0, 2, 25)).items():
    out2 = [np.round(P).astype(int).reshape(len(P), -1).tolist() for P in pair(c, a, z + 1)]
    duo[n] = dict(hold=k - a, a=out2[0], b=out2[1])
f = pathlib.Path(__file__).parent / 'poses.json'; f.write_text(json.dumps({'bones': B, 'moves': out, 'duo': duo}, separators=(',', ':'))); print(f.stat().st_size // 1024, 'KB')
