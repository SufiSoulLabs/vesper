"""Recorded moves as joint places, side view first (forward, up, sideways, in cm), for the shadows on the test page: python3 fighters/poses.py -> poses.json"""
import json, pathlib, numpy as np
from measure import book, places, B, I, CUTS, STRIKES, pair, strike
out = {}
for n, m in book['moves'].items():
    if n in ('swing', 'swung'): continue
    P = places(m, n in CUTS); P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; out[n] = np.round(P[..., [2, 1, 0]] * 100).astype(int).reshape(len(P), -1).tolist()
for n in STRIKES: out[n] = np.round(strike(n)[2]).astype(int).reshape(-1, len(B) * 3).tolist()
# Two defences: the shin raised against a low kick (recorded), the legs thrown back against a takedown (drawn)
for n, c, a, k in (('shin', 'w-check', None, 5), ('sprawl', 'd-sprawl', 9, 9)):
    P = pair(c)[0]; P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; a = a or int(P[:, [I['calf_l'], I['calf_r']], 1].max(1).argmax()); t = np.clip(np.r_[a - k * np.array([1, 2 / 3, 1 / 3, 0]), a + np.arange(1, 10) * 1.25], 0, len(P) - 1).round().astype(int); out[n] = np.round(P[t]).astype(int).reshape(-1, len(B) * 3).tolist()
# Two people at once, 30 pictures a second: [first picture, the picture where he has hold of the other one, last picture]. Both stand round the middle between them, turned so that the other one is always in front
duo = {}
for n, (c, a, k, z) in dict(tackle=('w-legs', 12, 25, 51), throw=('w-down', 22, 30, 70), lift=('w-lift', 2, 8, 46), clinch=('w-tie', 8, 14, 50), waist=('w-waist', 0, 4, 28), pin=('w-top', 0, 2, 25),
    hip=('d-hip', 0, 9, 42), reap=('d-osoto', 6, 20, 60), shoulder=('d-seoi', 7, 20, 66), trip=('d-inside', 0, 14, 72), snap=('d-snap', 0, 2, 12), choke=('d-choke', 0, 6, 60), guillotine=('d-guillotine', 0, 6, 30), armbar=('d-armbar', 10, 26, 70), triangle=('d-triangle', 0, 14, 62), armlock=('d-kimura', 0, 9, 60), leglock=('d-kneebar', 0, 6, 40)).items():
    out2 = [np.round(P).astype(int).reshape(len(P), -1).tolist() for P in pair(c, a, z + 1)]
    duo[n] = dict(hold=k - a, a=out2[0], b=out2[1])
f = pathlib.Path(__file__).parent / 'poses.json'; f.write_text(json.dumps({'bones': B, 'moves': out, 'duo': duo}, separators=(',', ':'))); print(f.stat().st_size // 1024, 'KB')
