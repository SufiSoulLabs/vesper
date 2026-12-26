"""Measures every recorded blow, so the model learns from what real bodies did and not from invented numbers.
python3 fighters/measure.py  ->  fighters/moves.json. Needs numpy."""
import json, re, pathlib, numpy as np
here = pathlib.Path(__file__).parent; lib = here.parent / 'library/motion'
book = json.loads((lib / 'fights.json').read_text()); B = book['bones']; I = {b: i for i, b in enumerate(B)}; rest = np.array(book['rest'])
src = (lib / 'recordings.py').read_text(); cuts = {}; exec(src[src.index('CUTS={'):src.index('WHOLE={')], cuts); CUTS = cuts['CUTS']
PAR = {}
for s in 'lr':
    PAR |= {f'clavicle_{s}': 'spine_03', f'upperarm_{s}': f'clavicle_{s}', f'lowerarm_{s}': f'upperarm_{s}', f'hand_{s}': f'lowerarm_{s}', f'thigh_{s}': 'pelvis', f'calf_{s}': f'thigh_{s}', f'foot_{s}': f'calf_{s}', f'ball_{s}': f'foot_{s}'}
PAR |= {'spine_01': 'pelvis', 'spine_02': 'spine_01', 'spine_03': 'spine_02', 'neck_01': 'spine_03', 'Head': 'neck_01'}
FEET = [I[b] for b in ('foot_l', 'foot_r', 'ball_l', 'ball_r')]
def places(move, ground=False):
    """ground: the cut blows are stored with the hips at rest height when they land, so set their lowest foot on the floor"""
    T = np.array(move['turn']).reshape(-1, len(B), 3, 3); P = np.zeros((len(T), len(B), 3)); P[:, 0] = rest[0]; P[:, 0, 1] += np.array(move['up'])
    for b in B[1:]: p = I[PAR[b]]; P[:, I[b]] = P[:, p] + T[:, p] @ (rest[I[b]] - rest[p])
    if ground: P[..., 1] -= P[:, FEET, 1].min() - rest[FEET, 1].min()
    return P
# Throws and holds. The movement is recorded (book/clips.json); these numbers are chosen by us for a fair game, not measured. dmg = harm, down = seconds on the ground, hold = seconds held, if nobody struggles, floor = only on somebody who lies down, lock = a choke or joint lock, he can give up, hips = a sprawl stops it. d- clips are drawn by hand after a teacher, the others are recorded
GRABS = {n: dict(zip('limb reach height windup speed recover cost dmg down hold floor lock hips clip'.split(), v)) for n, v in dict(
    tackle=('grab', .95, .6, .33, 3, .6, 14, 6, 1.1, 0, 0, 0, 1, 'w-legs'), throw=('grab', .7, 1.5, .2, 3, .5, 14, 10, 1.4, 0, 0, 0, 0, 'w-down'), lift=('grab', .66, 1.5, .3, 3, .6, 18, 14, 1.6, 0, 0, 0, 1, 'w-lift'),
    clinch=('grab', .75, 1.5, .15, 3, .35, 9, 5, 0, 1., 0, 0, 0, 'w-tie'), waist=('grab', .7, 1.1, .22, 3, .45, 10, 7, 0, 1.2, 0, 0, 1, 'w-waist'), pin=('grab', 1.05, .5, .13, 3, .4, 10, 9, 0, 1.6, 1, 0, 0, 'w-top'),
    hip=('grab', .7, 1., .27, 3, .55, 16, 12, 1.5, 0, 0, 0, 1, 'd-hip'), reap=('grab', .75, 1.3, .22, 3, .5, 14, 10, 1.3, 0, 0, 0, 0, 'd-osoto'), shoulder=('grab', .7, 1.4, .33, 3, .6, 18, 14, 1.6, 0, 0, 0, 1, 'd-seoi'),
    trip=('grab', .8, .8, .25, 3, .5, 12, 7, 1.2, 0, 0, 0, 1, 'd-inside'), snap=('grab', .85, 1.5, .15, 3, .4, 9, 4, .9, 0, 0, 0, 0, 'd-snap'),
    choke=('grab', .65, 1.5, .28, 3, .6, 15, 13, 0, 2., 0, 1, 0, 'd-choke'), guillotine=('grab', .95, .5, .15, 3, .5, 12, 11, 0, 1.8, 1, 1, 0, 'd-guillotine'), armbar=('grab', 1., .5, .2, 3, .6, 14, 14, 0, 1.8, 1, 1, 0, 'd-armbar'),
    triangle=('grab', .95, .5, .22, 3, .6, 14, 14, 0, 2.2, 1, 1, 0, 'd-triangle'), armlock=('grab', 1., .5, .17, 3, .5, 12, 12, 0, 1.8, 1, 1, 0, 'd-kimura'), leglock=('grab', 1.15, .5, .2, 3, .6, 13, 13, 0, 1.6, 1, 1, 0, 'd-kneebar')).items()}
CLIPS = json.loads((here / 'book/clips.json').read_text()); Q = CLIPS['points']
def pair(c, a=0, z=None):
    """Two people in one recording (book/clips.json, 30 pictures a second), on our bones, in cm: forward, up, sideways. Both stand round the middle between them, turned so that the other one is always in front"""
    P = np.stack([np.array(CLIPS['clips'][c][w], float).reshape(-1, len(Q), 3) for w in 'fg'], 1)[a:z]; hip = P[:, :, 0][..., [0, 2]]; way = hip[:, 1] - hip[:, 0]; r = np.exp(-.5 * (np.arange(-16, 17) / 7) ** 2); way = np.stack([np.convolve(np.pad(way[:, i], 16, 'edge'), r / r.sum(), 'valid') for i in (0, 1)], 1)
    y = np.arctan2(way[:, 1], way[:, 0])[:, None, None]; mid = hip.mean(1)[:, None, None]; X, Z = P[..., 0] - mid[..., 0], P[..., 2] - mid[..., 1]; X, Z = X * np.cos(y) + Z * np.sin(y), Z * np.cos(y) - X * np.sin(y); out = []
    for w, s in ((0, 1), (1, -1)):
        G = {b: np.stack([s * X[:, w, i], P[:, w, i, 1], s * Z[:, w, i]], -1) for i, b in enumerate(Q)}; lerp = lambda a, b, k: G[a] * (1 - k) + G[b] * k; G['spine_01'], G['spine_02'] = lerp('pelvis', 'spine_03', .25), lerp('pelvis', 'spine_03', .55)
        for q in 'lr': G['clavicle_' + q] = lerp('neck_01', 'upperarm_' + q, .3); G['ball_' + q] = G['foot_' + q] + np.array([13., -5, 0])     # feet were not recorded: they point forward
        out.append(np.stack([G[b] for b in B], 1))
    return out
# Blows out of those recordings: the joint that strikes, and how long before it lands the blow begins
# In sparring they only touch, so the recorded speed says little: dmg (harm) and cost (breath) are chosen by us, next to the other blows.
# With one person alone: the picture where it lands, and how many times faster than recorded (tai chi is practised slowly)
STRIKES = dict(elbow=('w-elbow', 'lowerarm', .2), knee=('w-knee', 'calf', .3), legkick=('w-low', 'foot', .27),
    chop=('g-chop', 'hand', .2, 20), hammer=('g-axe', 'hand', .27, 21), ridge=('g-ridge', 'hand', .23, 20), spear=('g-spear', 'hand', .17, 21), push=('t-push', 'hand', .3, 52, 4)); HARM = dict(elbow=(6.5, 10), knee=(7, 11), legkick=(5.5, 11), chop=(6, 10), hammer=(7.5, 12), ridge=(6.5, 11), spear=(5, 9), push=(3, 8))
def alone(c, j, at):
    """One person: the same, turned so that the limb that strikes points forward when it lands (at)"""
    P = np.array(CLIPS['clips'][c]['f'], float).reshape(-1, len(Q), 3); h = P[at, [Q.index(f'{j}_{q}') for q in 'lr']] - P[at, 0]; h = h.mean(0) if c[0] == 't' else h[np.argmax(np.hypot(h[:, 0], h[:, 2]))]; y = np.arctan2(h[2], h[0]); X, Z = P[..., 0] * np.cos(y) + P[..., 2] * np.sin(y), P[..., 2] * np.cos(y) - P[..., 0] * np.sin(y)
    G = {b: np.stack([X[:, i], P[:, i, 1], Z[:, i]], -1) for i, b in enumerate(Q)}; lerp = lambda a, b, k: G[a] * (1 - k) + G[b] * k; G['spine_01'], G['spine_02'] = lerp('pelvis', 'spine_03', .25), lerp('pelvis', 'spine_03', .55)
    for q in 'lr': G['clavicle_' + q] = lerp('neck_01', 'upperarm_' + q, .3)
    return np.stack([G[b] for b in B], 1)
def strike(n):
    """-> the limb, its time, and the pictures as poses.py stores every blow: 0 to 3 up to the moment it lands, then 24 a second"""
    c, j, before, *mark = STRIKES[n]; fast = mark[1] if len(mark) > 1 else 1; P = alone(c, j, mark[0]) if mark else pair(c)[0]; P[..., [0, 2]] -= P[:, :1][..., [0, 2]]; far = {f'{j}_{q}': P[8:-6, I[f'{j}_{q}'], 0] for q in 'lr'}; limb = max(far, key=lambda k: P[mark[0], I[k], 0] if mark else far[k].max()); at = mark[0] if mark else 8 + int(np.argmax(far[limb] > .95 * far[limb].max()))
    t = np.clip(np.r_[at - before * 30 * fast * np.array([1, 2 / 3, 1 / 3, 0]), at + np.arange(1, 14) * 1.25 * fast], 0, len(P) - 1); i = t.astype(int); u = (t - i)[:, None, None]; return limb, before, P[i] * (1 - u) + P[np.minimum(i + 1, len(P) - 1)] * u
if __name__ == '__main__':
    out = {}
    for n, (take, at, limb, before) in CUTS.items():
        P = places(book['moves'][n], True); L = P[:, I[limb]]; rel = L - P[:, 0]
        reach = float(np.hypot(rel[3, 0], rel[3, 2])); path = np.linalg.norm(np.diff(rel[:4], axis=0), axis=1).sum()
        back = np.linalg.norm(rel - rel[-1], axis=1); done = next((f for f in range(5, len(P)) if back[f] < .35 * back[3]), len(P) - 1)
        out[n] = dict(limb=limb, reach=round(reach, 3), height=round(float(L[3, 1]), 3), windup=before, speed=round(float(path / before), 2), recover=round((done - 3) / 24, 3))
    for n in STRIKES:
        limb, before, P = strike(n); rel = P[:, I[limb]] / 100 - [0, P[3, 0, 1] / 100, 0]; path = np.linalg.norm(np.diff(rel[:4], axis=0), axis=1).sum(); back = np.linalg.norm(rel - rel[-1], axis=1); done = next((f for f in range(5, len(P)) if back[f] < .35 * back[3]), len(P) - 1)
        out[n] = dict(limb=limb, reach=round(float(rel[3, 0]), 3), height=round(float(P[3, I[limb], 1]) / 100, 3), windup=before, speed=round(float(path / before), 2), recover=round(max(.25, (done - 3) / 24), 3), dmg=HARM[n][0], cost=HARM[n][1])
    out['sweep']['down'] = .8; out |= GRABS     # a leg sweep takes somebody off his feet: chosen, too
    (here / 'moves.json').write_text(json.dumps(out, indent=1))
    for n, v in out.items(): print(f'{n:9}', *v.values(), sep='\t')
