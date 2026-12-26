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
if __name__ == '__main__':
    out = {}
    for n, (take, at, limb, before) in CUTS.items():
        P = places(book['moves'][n], True); L = P[:, I[limb]]; rel = L - P[:, 0]
        reach = float(np.hypot(rel[3, 0], rel[3, 2])); path = np.linalg.norm(np.diff(rel[:4], axis=0), axis=1).sum()
        back = np.linalg.norm(rel - rel[-1], axis=1); done = next((f for f in range(5, len(P)) if back[f] < .35 * back[3]), len(P) - 1)
        out[n] = dict(limb=limb, reach=round(reach, 3), height=round(float(L[3, 1]), 3), windup=before, speed=round(float(path / before), 2), recover=round((done - 3) / 24, 3))
    (here / 'moves.json').write_text(json.dumps(out, indent=1))
    for n, v in out.items(): print(f'{n:9}', *v.values(), sep='\t')
