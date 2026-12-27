"""How different people walk and wait, and two people who touch: python3 folk.py WORK_FOLDER > writes folk.json beside this file. Same free recordings and skeleton as recordings.py.
Unlike the fights, the way they go over the ground is kept ("go": metres, y up), and two who were recorded together keep their places to each other, so hands meet by themselves on bodies of that size."""
import json, os, re, sys, urllib.request
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(here, 'recordings.py')).read().split('PARC_TAKES=')[0])   # its bone list B and its load()
I = {b: i for i, b in enumerate(B)}; R = lambda x: (lambda u: u[0] @ u[2])(np.linalg.svd(x[..., :3, :3]))
WALK = {   # name: recording, first and last frame to look in (60 a second). The best single round of steps in there is found by itself: where it ends exactly as it began, walking straight
    "walk_elder": ("137_33-old-man-walk", 120, 1500), "walk_child": ("142_01-childish", 200, 2600), "walk_woman": ("137_24-graceful-lady-walk", 60, 1500), "walk_heavy": ("137_42-strong-man-walk", 60, 1500),
    "walk_sad": ("142_05-depressed", 200, 2600), "walk_glad": ("142_08-happy", 200, 2600)}
WAIT = {"wait_elder": ("137_32-old-man-wait", 400, 2300), "wait_child": ("137_19-gangly-teen-wait", 200, 2200), "wait_woman": ("137_23-graceful-lady-wait", 200, 2200), "wait_heavy": ("137_41-strong-man-wait", 200, 2200)}   # four seconds that end nearly where they began
PAIR = {   # name: whose, with whom, first frame, last frame. Two names from the same two recordings belong together
    "raise": ("22_01", "23_01", 110, 330), "raised": ("23_01", "22_01", 110, 330),              # gives his hand to somebody who sits, and pulls them up
    "comfort": ("23_03", "22_03", 0, 300), "grieve": ("22_03", "23_03", 0, 300),                # goes down on a knee before somebody who sits with their face in their hands
    "shelter": ("22_10", "23_10", 20, 180), "sheltered": ("23_10", "22_10", 20, 180),            # pulls a child in, and stands before it with an arm out
    "lead": ("22_08", "23_08", 0, 112), "led": ("23_08", "22_08", 0, 112)}                       # hand in hand
TOUCH = {   # which hand rests on what, from and to which second: measured, by looking which places of the two came nearest to each other. A hand on a hand is a clasp, and both give way
    "raise": [["hand_r", "hand_r", .1, 2.9]], "comfort": [["hand_r", "upperarm_l", .7, 5.0]], "shelter": [["hand_r", "spine_02", 0, .55]], "lead": [["hand_r", "hand_l", 0, 9]]}
def got(w, n):
    if len(n) == 5:
        f = f'{w}/names.txt'
        if not os.path.exists(f):
            u, a = 'https://huggingface.co/api/datasets/codepawl/cmu-mocap-glb/tree/main/engine?limit=1000', []
            while u: r = urllib.request.urlopen(u); a += [x['path'].split('/')[-1] for x in json.load(r)]; q = re.search(r'<([^>]+)>; rel="next"', r.headers.get('Link') or ''); u = q and q.group(1)
            open(f, 'w').write('\n'.join(a))
        n = next(x for x in open(f).read().split() if x.startswith(n + '-'))
    o = f'{w}/{n}.npz'
    if not os.path.exists(o): g = o[:-4] + '.glb'; urllib.request.urlretrieve(f'https://huggingface.co/datasets/codepawl/cmu-mocap-glb/resolve/main/engine/{n}/{n}.glb', g); load(g, o); os.remove(g)
    return np.load(o)
def yaw(m): d = np.cross(m[I['thigh_l'], :3, 3] - m[I['thigh_r'], :3, 3], [0, 1, 0]); return np.arctan2(d[0], d[2])
def spin(a): c, s = np.cos(-a), np.sin(-a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def told(m, rest, frames, Y, zero): return {"turn": [np.round((Y @ R(m[f]) @ np.swapaxes(R(rest), 1, 2)).reshape(len(B), 9), 3).tolist() for f in frames], "go": [np.round(Y @ (m[f][0, :3, 3] - zero), 4).tolist() for f in frames]}
def round_(m, a, z, short, long, still):
    """The stretch that joins up with itself best."""
    z = min(z, len(m) - long - 2); P = m[a:z + long + 1, :, :3, 3]; Y = np.array([yaw(x) for x in m[a:z + long + 1]]); rel = np.stack([(p - p[0]) @ spin(y).T for p, y in zip(P, Y)]); best = (1e9,)
    for L in range(short, long, 2):
        d = np.linalg.norm(rel[:-L] - rel[L:], axis=2).mean(1)[:z - a]; v = np.linalg.norm((rel[1:-L] - rel[:-L - 1]) - (rel[L + 1:] - rel[L:-1]), axis=2).mean(1)[:z - a]; t = np.abs((Y[L:] - Y[:-L] + np.pi) % (2 * np.pi) - np.pi)[:z - a]; w = np.linalg.norm(P[L:, 0] - P[:-L, 0], axis=1)[:z - a]; n = min(map(len, (d, v, t, w))); e = d[:n] + v[:n] * 6 + t[:n] * .25 + (0 if still else 9 * (w[:n] < .25))
        k = int(np.argmin(e)); best = min(best, (float(e[k]), a + k, L))
    return best
if __name__ == '__main__':
    w = sys.argv[1]; os.makedirs(w, exist_ok=True); made = {"bones": B, "moves": {}}
    for name, (c, a, z) in {**WALK, **WAIT}.items():
        q = got(w, c); m = q['m']; still = name in WAIT; e, s, L = round_(m, a, z, 200 if still else 46, 300 if still else 130, still); fs = [round(s + L * k / round(L / 2.5)) for k in range(round(L / 2.5) + 1)]
        d = m[s + L, 0, :3, 3] - m[s, 0, :3, 3]; Y = spin(yaw(m[s]) if still else np.arctan2(d[0], d[2])); made["rest"] = np.round(q["rest"][:, :3, 3], 4).tolist(); k = told(m, q["rest"], fs, Y, m[s][0, :3, 3] * [1, 0, 1]); print(name, 'frames', s, L, 'seam', round(e, 3), 'metres a second', round(float(np.hypot(d[0], d[2])) / (L / 60), 2), file=sys.stderr)
        T = np.array(k["turn"]).reshape(len(fs), -1, 3, 3); G = np.array(k["go"]); n = len(fs) - 1; end = np.einsum('bij,bkj->bik', T[0], T[-1])                # what is missing at the end is given back a little in every picture
        for f in range(n + 1): u = f / n; T[f] = R(np.eye(3) * (1 - u) + end * u) @ T[f]; G[f, 1] += (G[0, 1] - G[n, 1]) * u; G[f, 0] -= G[n, 0] * u if f < n else 0
        G[n, 0] = 0
        if still: G[:, 2] -= G[n, 2] * np.arange(n + 1) / n
        made["moves"][name] = {"turn": np.round(T.reshape(n + 1, len(B), 9), 3).tolist(), "go": np.round(G, 4).tolist(), "fps": 24, "loop": 1}
    for name, (c, o, a, z) in PAIR.items():
        q, p = got(w, c), got(w, o); first, second = (q, p) if c < o else (p, q); f0, s0 = first['m'], second['m']; mid = (f0[a][0, :3, 3] + s0[a][0, :3, 3]) / 2 * [1, 0, 1]; d = s0[a][0, :3, 3] - f0[a][0, :3, 3]; Y = spin(np.arctan2(d[0], d[2]))    # the lower number stands at the back and looks along z at the other one
        fs = [round(a + (z - a) * k / round((z - a) / 2.5)) for k in range(round((z - a) / 2.5) + 1)]; made["moves"][name] = {**told(q['m'], q['rest'], fs, Y, mid), "fps": 24, "with": next(x for x, y in PAIR.items() if y[0] == o and y[1] == c), **({"touch": TOUCH[name]} if name in TOUCH else {})}
    json.dump(made, open(f'{here}/folk.json', 'w'), separators=(',', ':'))
