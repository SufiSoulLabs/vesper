"""Which recorded movement goes with each move in the book: python fighters/book/match.py RECORDINGS   (folder with raw/*.npz and osu/*.npz)
Reads clips.txt and match.txt. Writes clips.json (the movements, 30 pictures a second, 16 points, in centimetres) and matched.json:
own = done by a person of that style, same = the same move by another fighter, drawn = the same move, drawn by hand after a teacher, built = not recorded: a recorded body moved by us the way research measured it (../science.md), like = only an example. Not in the list: no recording."""
import collections, json, pathlib, re, sys, numpy as np
here = pathlib.Path(__file__).parent; B = json.loads((here / 'styles-book.json').read_text())
BONES = "pelvis spine_01 spine_02 spine_03 neck_01 Head clavicle_l upperarm_l lowerarm_l hand_l clavicle_r upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split()
KEEP = "pelvis spine_03 neck_01 Head upperarm_l lowerarm_l hand_l upperarm_r lowerarm_r hand_r thigh_l calf_l foot_l ball_l thigh_r calf_r foot_r ball_r".split(); K = [BONES.index(b) for b in KEEP]
rows = lambda f: [l for l in (here / f).read_text().splitlines() if l.strip() and l[0] != '#']
C = {c[0]: c for c in ([x.strip() for x in l.split('|')] for l in rows('clips.txt'))}; R = []
for l in rows('match.txt'):
    a, to = l.rsplit(' > ', 1); kind, pat = a.split(': ', 1); to = to.strip(); assert to == '-' or to.strip('~') in C, l; R.append([kind, re.compile(pat), to, l, 0])
OWN = {'shotokan': 'k-', 'taijiquan': 't-'}      # who really is of the style. Nobody else says so of himself
M, say = {}, collections.defaultdict(list)
for s, b in B.items():
    for i, m in enumerate(b['moves']):
        t = f"{m['name']}: {m['what']}"; r = next((r for r in R if r[0] == m['kind'] and r[1].search(t)), None)
        if r: r[4] += 1
        if not r or r[2] == '-': say['none ' + m['kind']].append(f'{s}>{t}'); continue
        c = r[2].strip('~'); how = 'own' if c.startswith(OWN.get(s, '?')) else 'like' if r[2][0] == '~' else 'drawn' if C[c][2].startswith('map:') else 'built' if c.startswith('s-') else 'same'; M.setdefault(s, {})[i] = [c, how]; say[f'{c} {how}'].append(f'{s}>{t}')
for r in R:
    if not r[4]: print('fits nothing:', r[3])
n = sum(len(b['moves']) for b in B.values()); H = collections.Counter(h for v in M.values() for _, h in v.values()); print(dict(H), 'of', n, 'moves;', len(M), 'of', len(B), 'styles have at least one; recordings unused:', set(C) - {c for v in M.values() for c, _ in v.values()})
(here / 'matched.json').write_text(json.dumps(M, ensure_ascii=False, indent=0) + '\n')
if '-v' in sys.argv: [print(f'## {k} {len(v)}:', '; '.join(v)) for k, v in sorted(say.items())]
def headbutt(S, fps=30):
    """Nobody recorded one. A man who stands ready, and on him: a little back, then hips forward and trunk and neck folding together, a short movement without a run-up (Adamec 2011). x is forward"""
    k = lambda t, at, v: np.interp(t, at, v); n = 40; S = S[np.minimum(np.arange(n), len(S) - 1)].copy(); t = np.arange(n) / fps; f = S[0, [KEEP.index('ball_l'), KEEP.index('ball_r')]].mean(0) - S[0, [KEEP.index('foot_l'), KEEP.index('foot_r')]].mean(0); y = np.arctan2(f[2], f[0]); w = np.array([np.cos(y), 0, np.sin(y)])
    smooth = lambda a: np.convolve(np.pad(a, 1, 'edge'), [.25, .5, .25], 'valid'); T = [0, .3, .5, .64, .74, 1.1, 1.3]; trunk, neck, go = (smooth(k(t, T, v)) for v in ([0, 0, -9, 30, 30, 2, 0], [0, 0, -14, 30, 28, 2, 0], [0, 0, -3, 18, 18, 2, 0]))
    def turn(P, c, deg): r = np.radians(deg)[:, None]; d = P - c; a, h = d @ w, d[..., 1]; side = d - a[..., None] * w - h[..., None] * [0, 1, 0]; return c + side + (a * np.cos(r) + h * np.sin(r))[..., None] * w + (h * np.cos(r) - a * np.sin(r))[..., None] * np.array([0, 1, 0])
    up = [KEEP.index(b) for b in KEEP[1:10]]; hd = KEEP.index('Head'); nk = KEEP.index('neck_01'); S[:, up] = turn(S[:, up], S[:, :1], trunk); S[:, [hd]] = turn(S[:, [hd]], S[:, [nk]], neck)
    for b, m in [(b, 1.) for b in KEEP[:10]] + [('thigh_l', 1.), ('thigh_r', 1.), ('calf_l', .55), ('calf_r', .55)]: S[:, KEEP.index(b)] += (go * m)[:, None] * w
    v = np.linalg.norm(np.diff(S[:, hd], axis=0), axis=1).max() * fps / 100; print(f'headbutt: the head reaches {v:.1f} m/s'); return S
def palm(S):
    """The same straight way as a punch, but the hand bends back 65 degrees while the elbow opens, so that its heel lands: one more point, the fingertips"""
    a, e, h = (S[:, KEEP.index(b)] for b in ('upperarm_r', 'lowerarm_r', 'hand_r')); f = h - e; f = f / np.linalg.norm(f, axis=1)[:, None]; out = np.linalg.norm(h - a, axis=1); out = (out - out.min()) / (out.max() - out.min()); r = np.radians(65 * np.clip(out * 1.4, 0, 1))[:, None]; u = np.array([0, 1, 0]) - f * f[:, 1:2]; u = u / np.linalg.norm(u, axis=1)[:, None]
    return dict(tip=np.round(h + 17 * (f * np.cos(r) + u * np.sin(r))).astype(int).tolist())
if len(sys.argv) > 1 and sys.argv[1] != '-v':
    w = pathlib.Path(sys.argv[1]); out = {}
    for c, what, take, fr, cam in C.values():
        a, z = map(int, fr.split()); P2 = None
        if take[:4] == 'map:':     # 23 points drawn by hand, y up, already 30 pictures a second. The line the two move along goes across the page, the one who does it starts on the left
            take, who = take[4:].split(); Q = np.load(w / 'map.npz')[take].astype(float)[a:z + 1]; me = int(who) - 1; g = lambda i: Q[:, :, i]; hip, core, neck = (g(8) + g(9)) / 2, g(20), g(21)
            S = np.stack([hip, core * .4 + neck * .6, neck, g(22), *map(g, (10, 12, 16, 11, 13, 17, 8, 6, 4, 0, 9, 7, 5, 1))], 2); q = Q[..., (0, 2)].reshape(-1, 2); v = np.linalg.svd(q - q.mean(0), full_matrices=False)[2][0]; o = Q[0].mean(1)[:, (0, 2)] @ v; v = -v if o[me] > o[1 - me] else v
            X, Z = S[..., 0] * v[0] + S[..., 2] * v[1], S[..., 2] * v[0] - S[..., 0] * v[1]; k = .85 / np.mean(np.linalg.norm(Q[0, me, 8] - Q[0, me, 6]) + np.linalg.norm(Q[0, me, 6] - Q[0, me, 4])); S = np.stack([X - X[0].mean(), S[..., 1], Z - Z[0].mean()], -1) * k
            out[c] = {k: np.round(S[:, m] * 100).astype(int).reshape(len(S), -1).tolist() for k, m in (('f', me), ('g', 1 - me))} | dict(what=what, drawn=1); continue
        if take[:3] == 'g1:':      # turned so that the arm of the blow goes across the page
            f, s = take[3:].split(); Q = np.load(w / 'g1' / f'{f}.npz'); n = list(Q['n']); g = lambda b: Q['X'][a:z + 1, n.index(b)].astype(float); S = np.stack([g(b) for b in 'Hips Spine1 Neck Head LeftArm LeftForeArm LeftHand RightArm RightForeArm RightHand LeftUpLeg LeftLeg LeftFoot LeftToeBase RightUpLeg RightLeg RightFoot RightToeBase'.split()], 1)
            h = S[int(cam) - a, 6 if s == 'L' else 9] - S[int(cam) - a, 0]; y = np.arctan2(h[2], h[0]); co, si = np.cos(y), np.sin(y); S = S - S[:1, :1] * [1, 0, 1]; S = np.stack([S[..., 0] * co + S[..., 2] * si, S[..., 1] - S[..., [12, 13, 16, 17], 1].min() + .02, S[..., 2] * co - S[..., 0] * si], -1); k = 85 / (np.linalg.norm(S[0, 10] - S[0, 11]) + np.linalg.norm(S[0, 11] - S[0, 12]))
            out[c] = dict(what=what, f=np.round(S * k).astype(int).reshape(len(S), -1).tolist()); continue
        if take[:4] == 'two:':     # 17 points of a photo reader: nose eyes ears shoulders elbows wrists hips knees ankles, z up. Put on our points, 20 -> 30 pictures a second
            take, who = take[4:].split(); f, k = take.split('/'); Q = np.load(w / 'two' / f'{f}.npz')[k].astype(float); at = np.arange(a, min(z, len(Q) - 1) + 1e-6, 2 / 3); i = at.astype(int); j = np.minimum(i + 1, len(Q) - 1); u = (at - i)[:, None, None, None]
            Q = Q[i] * (1 - u) + Q[j] * u; n = np.ones(5) / 5; Q = np.apply_along_axis(lambda c: np.convolve(np.pad(c, 2, 'edge'), n, 'valid'), 0, Q); Q = np.stack([Q[..., 0], Q[..., 2], -Q[..., 1]], -1)
            sh, hip, hd = Q[:, :, 5:7].mean(2), Q[:, :, 11:13].mean(2), Q[:, :, 0:5].mean(2); g = lambda i: Q[:, :, i]; S = np.stack([hip, hip * .25 + sh * .75, sh * .85 + hd * .15, hd, *map(g, (5, 7, 9, 6, 8, 10, 11, 13, 15, 15, 12, 14, 16, 16))], 2); me = int(who) - 1
            d = S[0, 1 - me, 0] - S[0, me, 0]; far = S[..., 0, :][:, 1 - me] - S[..., 0, :][:, me]; d = far[np.argmax(np.hypot(far[:, 0], far[:, 2]))]; y = np.arctan2(d[2], d[0]); co, si = np.cos(y), np.sin(y); X, Z = S[..., 0] * co + S[..., 2] * si, S[..., 2] * co - S[..., 0] * si; S = np.stack([X - X[:1, me:me + 1, :1], S[..., 1] - np.percentile(S[..., 12, 1], 5) + .07, Z - Z[:1, me:me + 1, :1]], -1)
            out[c] = {k: np.round(S[:, m] * 100).astype(int).reshape(len(S), -1).tolist() for k, m in (('f', me), ('g', 1 - me))} | dict(what=what); continue
        P = np.load(w / ('osu' if take[:4] == 'osu:' else 'raw') / (take.replace('osu:', '') + '.npz'))['m'][..., :3, 3].astype(float); z = min(z, len(P) - 1)
        P = P[a:z + 1:2]; h = P[0, 14] - P[0, 18]; y = np.arctan2(-h[2], h[0]) - np.radians(float(cam)); co, si = np.cos(y), np.sin(y)
        X = P[..., 0] * co - P[..., 2] * si; Z = P[..., 0] * si + P[..., 2] * co; X -= X[:1, :1]; Z -= Z[:1, :1]; Y = P[..., 1] - P[..., [16, 17, 20, 21, 9, 13], 1].min()
        tall = np.linalg.norm(P[0, 15] - P[0, 16]) + np.linalg.norm(P[0, 14] - P[0, 15]); q = 85 / tall; S = np.stack([X, Y, Z], -1)[:, K] * q; more = {}
        if c == 's-head': S = headbutt(S)
        if c == 's-palm': more = palm(S)
        out[c] = dict(what=what, f=np.round(S).astype(int).reshape(len(S), -1).tolist(), **more, **(dict(built=1) if c[:2] == 's-' else {}))
    (here / 'clips.json').write_text(json.dumps(dict(points=KEEP, rate=30, clips=out), separators=(',', ':')) + '\n'); print(len(out), 'clips', (here / 'clips.json').stat().st_size, 'bytes')
