"""Recorded moves as joint places, side view first (forward, up, sideways, in cm), for the shadows on the test page: python3 fighters/poses.py -> poses.json"""
import json, pathlib, numpy as np
from measure import book, places, B, I, CUTS
out = {}
for n, m in book['moves'].items():
    if n in ('swing', 'swung'): continue
    P = places(m, n in CUTS); P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; out[n] = np.round(P[..., [2, 1, 0]] * 100).astype(int).reshape(len(P), -1).tolist()
# Two people at once, 30 pictures a second: [first picture, the picture where he has hold of the other one, last picture]. Both stand round the middle between them, turned so that the other one is always in front
CLIPS = json.loads((pathlib.Path(__file__).parent / 'book/clips.json').read_text()); Q = CLIPS['points']; duo = {}
for n, (c, a, k, z) in dict(tackle=('w-legs', 12, 25, 51), throw=('w-down', 22, 30, 70), lift=('w-lift', 2, 8, 46), clinch=('w-tie', 8, 14, 50), waist=('w-waist', 0, 4, 28), pin=('w-top', 0, 2, 25)).items():
    P = np.stack([np.array(CLIPS['clips'][c][w], float).reshape(-1, len(Q), 3) for w in 'fg'], 1)[a:z + 1]; hip = P[:, :, 0][..., [0, 2]]; way = hip[:, 1] - hip[:, 0]; r = np.exp(-.5 * (np.arange(-16, 17) / 7) ** 2); way = np.stack([np.convolve(np.pad(way[:, i], 16, 'edge'), r / r.sum(), 'valid') for i in (0, 1)], 1)
    y = np.arctan2(way[:, 1], way[:, 0])[:, None, None]; mid = hip.mean(1)[:, None, None]; X, Z = P[..., 0] - mid[..., 0], P[..., 2] - mid[..., 1]; X, Z = X * np.cos(y) + Z * np.sin(y), Z * np.cos(y) - X * np.sin(y); out2 = []
    for w, s in ((0, 1), (1, -1)):
        G = {b: np.stack([s * X[:, w, i], P[:, w, i, 1], s * Z[:, w, i]], -1) for i, b in enumerate(Q)}; lerp = lambda a, b, k: G[a] * (1 - k) + G[b] * k; G['spine_01'], G['spine_02'] = lerp('pelvis', 'spine_03', .25), lerp('pelvis', 'spine_03', .55)
        for q in 'lr': G['clavicle_' + q] = lerp('neck_01', 'upperarm_' + q, .3); G['ball_' + q] = G['foot_' + q] + np.array([13., -5, 0])     # feet were not recorded: they point forward
        out2.append(np.round(np.stack([G[b] for b in B], 1)).astype(int).reshape(len(P), -1).tolist())
    duo[n] = dict(hold=k - a, a=out2[0], b=out2[1])
f = pathlib.Path(__file__).parent / 'poses.json'; f.write_text(json.dumps({'bones': B, 'moves': out, 'duo': duo}, separators=(',', ':'))); print(f.stat().st_size // 1024, 'KB')
