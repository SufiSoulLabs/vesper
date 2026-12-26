"""model.npz -> model.json, the small file games load: python3 fighters/pack.py model.npz"""
import sys, json, base64, pathlib, numpy as np
here = pathlib.Path(__file__).parent; d = np.load(sys.argv[1]); L = []; e = here / 'edges.json'; E = json.loads(e.read_text()) if e.exists() else {}; M = json.loads((here / 'moves.json').read_text())
for i in range(3):
    w, b = d[f'w{i}'], d[f'b{i}']; s = float(np.abs(w).max() / 32767)
    L.append({'in': w.shape[0], 'out': w.shape[1], 'scale': s, 'bias': [round(float(x), 6) for x in b], 'data': base64.b64encode(np.round(w / s).astype('<i2').tobytes()).decode()})
(here / 'model.json').write_text(json.dumps({'moves': {k: v for k, v in M.items() if k not in ('block', 'duck')}, 'styles': {k: v | {'edge': E.get(k, 1)} for k, v in json.loads((here / 'styles.json').read_text()).items()}, 'layers': L}, separators=(',', ':'))); print((here / 'model.json').stat().st_size // 1024, 'KB')
