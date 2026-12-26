"""model.npz -> model.json, the small file games load: python3 fighters/pack.py model.npz"""
import sys, json, base64, pathlib, numpy as np
here = pathlib.Path(__file__).parent; d = np.load(sys.argv[1]); L = []; o = here / 'odds.json'; O = {'odds': json.loads(o.read_text())} if o.exists() else {}; M = json.loads((here / 'moves.json').read_text())
if O:      # every style's edge, for training: the same sum as `even` in fighter.js
    S = json.loads((here / 'styles.json').read_text()); K = 'aggression distance combos counter guard trick temper weight size'.split(); B = [k for k in M if k not in ('block', 'duck')]; v = np.array([[s[t] for t in K] + [float(b in s['favourites']) for b in B] + [0.] for s in S.values()])
    for j, l in enumerate(O['odds']['net']): v = v @ np.array(l['w']) + np.array(l['b']); v = np.tanh(v) if j < len(O['odds']['net']) - 1 else v
    (here / 'edges.json').write_text(json.dumps({n: round(float(e), 3) for n, e in zip(S, np.clip(np.exp(-v[:, 0] / O['odds']['k']), .15, 6))}, ensure_ascii=False, separators=(',', ':')))
for i in range(3):
    w, b = d[f'w{i}'], d[f'b{i}']; s = float(np.abs(w).max() / 32767)
    L.append({'in': w.shape[0], 'out': w.shape[1], 'scale': s, 'bias': [round(float(x), 6) for x in b], 'data': base64.b64encode(np.round(w / s).astype('<i2').tobytes()).decode()})
(here / 'model.json').write_text(json.dumps({'moves': {k: v for k, v in M.items() if k not in ('block', 'duck')}, 'styles': json.loads((here / 'styles.json').read_text()), **O, 'own': [round(float(x), 4) for x in d['f2']], 'layers': L}, ensure_ascii=False, separators=(',', ':'))); print((here / 'model.json').stat().st_size // 1024, 'KB')
