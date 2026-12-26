"""Finds every punch and kick in the fetched recordings, measures and names it: python3 moves/find.py WORK OUT.json"""
import sys, json, pathlib, numpy as np
B = "pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split(); I = {b: i for i, b in enumerate(B)}; FPS = 60
smooth = lambda x, n=5: np.apply_along_axis(lambda c: np.convolve(np.pad(c, n // 2, 'edge'), np.ones(n) / n, 'valid'), 0, x)
def yaw(P): h = P[:, I['thigh_l']] - P[:, I['thigh_r']]; return np.unwrap(np.arctan2(-h[:, 2], h[:, 0]))      # which way the hips face
def find(name, m):
    P = m[..., :3, 3].astype(float); T = len(P); floor = np.percentile(P[:, [I[b] for b in ('ball_l', 'ball_r')], 1], 8); P[..., 1] -= floor; tall = np.percentile(P[:, I['Head'], 1], 90) + .15; Y = yaw(P); out = []
    for limb, root, mid in (('hand_l', 'upperarm_l', 'lowerarm_l'), ('hand_r', 'upperarm_r', 'lowerarm_r'), ('foot_l', 'thigh_l', 'calf_l'), ('foot_r', 'thigh_r', 'calf_r')):
        leg = limb[0] == 'f'; e, r, k = P[:, I[limb]], P[:, I[root]], P[:, I[mid]]; whole = np.median(np.linalg.norm(e - k, axis=1) + np.linalg.norm(k - r, axis=1)); ext = np.linalg.norm(e - r, axis=1) / whole
        rel = smooth(e - P[:, 0]); v = np.gradient(rel, 1 / FPS, axis=0); sp = np.linalg.norm(v, axis=1); fast = 5. if leg else 3.4; last = -99
        for t in range(12, T - 12):
            a = max(0, t - 18)                                   # the blow lands where the limb is longest, just after it was fastest
            if ext[t] < ext[max(0, t - 8):t + 9].max() - 1e-9 or ext[t] < (.86 if leg else .8) or t - last < 15: continue
            top = sp[a:t + 1].max(); w = e[t] - P[t, 0]; out_ = np.hypot(w[0], w[2])
            if top < fast or e[t, 1] < (.24 if leg else .55) * tall or out_ < (.45 if leg else .38) or ext[t] - ext[t:t + 30].min() < .12 or ext[t] - ext[max(0, t - 30):t + 1].min() < .15: continue
            if not leg and (w[1] > .62 * tall): continue        # an arm thrown up is not a punch
            s = a + int(np.argmax(sp[a:t + 1])); begin = s
            while begin > max(0, t - 66) and not (sp[begin] < .16 * top and begin < s - 6): begin -= 1
            end = t + 8
            while end < min(T - 1, t + 72) and not (sp[end] < .16 * top and ext[end] < ext[t] - .1): end += 1
            d = v[s] / sp[s]; face = w * [1, 0, 1]; face /= np.linalg.norm(face); straight = float(d @ face); up = float(d[1]); spin = float(np.degrees(abs(Y[t] - Y[max(0, t - 45)]))); air = float(P[max(0, t - 6):t + 7, [I['ball_l'], I['ball_r']], 1].min(1).max() if not leg else P[max(0, t - 6):t + 7, I['ball_' + ('r' if limb[-1] == 'l' else 'l')], 1].max())
            h = e[t, 1] / tall; other = I['foot_' + ('r' if limb[-1] == 'l' else 'l')]; st = P[t - 3:t + 4, other][:, [0, 2]]; slide = float(np.linalg.norm(st[-1] - st[0])); jerk = float(np.abs(np.diff(P[begin:end + 1], 3, axis=0)).max())
            band = 'high' if h > (.68 if leg else .8) else 'middle' if h > (.42 if leg else .66) else 'low'
            if leg: kind = 'jump kick' if air > .2 else 'spinning kick' if spin > 170 else 'axe kick' if up < -.6 else 'front kick' if straight > .62 else 'round kick'
            else: kind = 'spinning punch' if spin > 170 else 'uppercut' if up > .62 else 'straight punch' if straight > .72 else 'overhand' if up < -.55 else 'hook'
            last = t; out.append(dict(take=name, kind=kind, height=band, side='left' if limb[-1] == 'l' else 'right', limb=limb, start=int(begin), hit=int(t), end=int(end), speed=round(float(top), 1), reach=round(float(out_ / tall), 3), at=round(float(h), 3), spin=round(spin), air=round(air, 2), slide=round(slide, 3), jerk=round(jerk, 3), wind=round((t - begin) / FPS, 2), back=round((end - t) / FPS, 2)))
    return sorted(out, key=lambda x: x['hit'])
if __name__ == '__main__':
    import collections; L = []
    for f in sorted(pathlib.Path(sys.argv[1]).glob('*.npz')): L += find(f.stem, np.load(f)['m'])
    json.dump(L, open(sys.argv[2], 'w'), indent=0); print(len(L), 'blows in', len({x['take'] for x in L}), 'recordings'); [print(' ', n, k) for k, n in collections.Counter(x['kind'] for x in L).most_common()]
