"""Throws, locks and chokes between two people, drawn by hand after named teachers: GrappleMap.

  python -I moves/drawn.py OUT.npz 1982 1142+1144+1143     each word becomes one movement, joined from the pieces it names

GrappleMap (Eelis van der Weegen and contributors) is in the public domain. It is NOT a recording: somebody set two stick
figures by hand, five pictures a second, after instruction videos and books (the source stands beside each piece).
So the shapes are right and the timing is a guess. A piece is a number: its place in the file, at the commit below.
Pieces that follow each other are turned, mirrored or swapped until the first picture fits the last one (within 5 cm).
Out: pictures (30 a second) x 2 people x 23 points x (x, y, z), metres, y up. Points: see JOINTS. Needs numpy.
"""
import re, sys, urllib.request
import numpy as np

HOME = 'https://raw.githubusercontent.com/Eelis/GrappleMap/032c8f9/GrappleMap.txt'
JOINTS = 'toe_l toe_r heel_l heel_r ankle_l ankle_r knee_l knee_r hip_l hip_r shoulder_l shoulder_r elbow_l elbow_r wrist_l wrist_r hand_l hand_r fingers_l fingers_r core neck head'.split()
OTHER = [1, 0, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14, 17, 16, 19, 18, 20, 21, 22]
SIGNS = {c: i for i, c in enumerate('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')}


def read(text):
    """[(name, tags and sources, pictures x 2 x 23 x 3)], positions and transitions in the order of the file."""
    out, head, code = [], [], ''
    for l in text.splitlines() + ['']:
        if l.startswith('    '): code += l.strip(); continue
        if code:
            n = np.array([SIGNS[c] for c in code]); v = ((n[0::2] * 62 + n[1::2]) / 1000).reshape(-1, 2, 23, 3) - [2, 0, 2]
            out.append((head[0].replace('\\n', ' ') if head else '', head[1:], v)); head, code = [], ''
        if l: head.append(l)
    return out


def onto(A, B):
    """How to turn and shift B so that it lies on A, and how far off the worst point then is."""
    a, b = A.reshape(-1, 3), B.reshape(-1, 3); ca, cb = a.mean(0) * [1, 0, 1], b.mean(0) * [1, 0, 1]; p, q = a - ca, b - cb
    y = np.arctan2((p[:, 0] * q[:, 2] - p[:, 2] * q[:, 0]).sum(), (p[:, 0] * q[:, 0] + p[:, 2] * q[:, 2]).sum()); c, s = np.cos(y), np.sin(y)
    f = lambda x: np.stack([(x - cb)[..., 0] * c + (x - cb)[..., 2] * s, x[..., 1], (x - cb)[..., 2] * c - (x - cb)[..., 0] * s], -1) + ca
    return f, np.abs(f(B) - A).max()


def join(G, ids):
    X = G[ids[0]][2]
    for i in ids[1:]:
        best = None
        for swap in (0, 1):
            for mirror in (0, 1):
                z = G[i][2]; z = z[:, ::-1] if swap else z; z = (z * [-1, 1, 1])[:, :, OTHER] if mirror else z
                f, e = onto(X[-1], z[0]); best = min(best or (9, 0), (e, f(z)), key=lambda b: b[0])
        assert best[0] < .05, (ids, i, best[0]); X = np.concatenate([X, best[1][1:]])
    return X


def smooth(X, to=6):
    """5 pictures a second -> 30, a soft curve through every drawn picture."""
    P = np.concatenate([X[:1], X, X[-1:]]); out = []
    for k in range(1, len(P) - 2):
        a, b, c, d = P[k - 1:k + 3]
        for u in np.arange(to) / to: out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    X = np.array(out + [X[-1]]); X[..., 1] = np.maximum(X[..., 1], .01); return X


if __name__ == '__main__':
    G = read(urllib.request.urlopen(HOME, timeout=60).read().decode())
    np.savez_compressed(sys.argv[1], **{w: smooth(join(G, [int(i) for i in w.split('+')])).astype(np.float32) for w in sys.argv[2:]})
    for w in sys.argv[2:]: print(w, '|', ' > '.join(G[int(i)][0] for i in w.split('+')), '|', next((h for i in w.split('+') for h in G[int(i)][1] if h.startswith('ref:')), ''))
