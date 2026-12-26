"""Reads one BVH motion file into points: python -I moves/bvh.py IN.bvh OUT.npz [every]

Out: X = pictures x joints x (x, y, z), names n, parents p, dt. Needs numpy. Used for G1 Moves (Experiential Technologies, CC BY 4.0):
27 karate recordings by Mike Gassaway, 60 pictures a second. The hands turn, but the fingers in it never move,
so nothing there proves that a hand is open; the turn of the hand shows which side of it leads.
"""
import sys
import numpy as np


def load(path, step=1):
    T = open(path).read().split(); names, par, off, ch, st, i, cur = [], [], [], [], [], 0, -1
    def new(n):
        nonlocal cur
        names.append(n); par.append(cur); off.append(None); ch.append([]); cur = len(names) - 1; st.append(cur)
    while T[i] != 'MOTION':
        t = T[i]
        if t in ('ROOT', 'JOINT'): new(T[i + 1]); i += 2
        elif t == 'End': new(names[cur] + '_end'); i += 2
        elif t == 'OFFSET': off[cur] = [float(v) for v in T[i + 1:i + 4]]; i += 4
        elif t == 'CHANNELS': n = int(T[i + 1]); ch[cur] = T[i + 2:i + 2 + n]; i += 2 + n
        else:
            if t == '}': st.pop(); cur = st[-1] if st else -1
            i += 1
    n, dt = int(T[i + 2]), float(T[i + 5]); D = np.array(T[i + 6:], np.float32).reshape(n, -1)[::step]; F = len(D); R, X, k = [], [], 0
    o, e = np.zeros(F), np.ones(F)
    for j in range(len(names)):
        t = np.tile(np.array(off[j], np.float32), (F, 1)); r = np.tile(np.eye(3), (F, 1, 1))
        for c in ch[j]:
            v = D[:, k]; k += 1
            if c.endswith('position'): t[:, 'XYZ'.index(c[0])] = v; continue
            a, b = np.cos(np.radians(v)), np.sin(np.radians(v))
            r = r @ np.stack(dict(X=[e, o, o, o, a, -b, o, b, a], Y=[a, o, b, o, e, o, -b, o, a], Z=[a, -b, o, b, a, o, o, o, e])[c[0]], -1).reshape(F, 3, 3)
        q = par[j]; R.append(r if q < 0 else R[q] @ r); X.append(t if q < 0 else X[q] + np.einsum('fij,fj->fi', R[q], t))
    return names, par, np.stack(X, 1), dt * step


if __name__ == '__main__':
    n, p, X, dt = load(sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 1); np.savez_compressed(sys.argv[2], X=X.astype(np.float32), n=n, p=p, dt=dt)
