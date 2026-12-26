"""styles.txt -> styles.json: python3 fighters/styles.py. Stops if a line is wrong or two styles are the same fighter"""
import json, pathlib, itertools
h = pathlib.Path(__file__).parent; T = 'aggression distance combos counter guard trick temper weight size'.split(); M = [n for n in json.loads((h / 'moves.json').read_text()) if n not in ('block', 'duck')]; out = {}
for l in (h / 'styles.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    n, d, f = l.split('|'); f = f.split(); assert len(d) == 9 and set(d) <= set('012345678') and len(set(f)) == 3 and all(x in M for x in f) and n not in out, l
    out[n] = {t: int(c) / 8 if i < 6 else int(c) / 4 - 1 for i, (t, c) in enumerate(zip(T, d))} | {'favourites': f}
v = lambda c: [c[t] * (1 if i < 6 else .5) for i, t in enumerate(T)]; far = lambda a, b: sum((x - y) ** 2 for x, y in zip(v(a), v(b))) ** .5 + .15 * (3 - len({*a['favourites']} & {*b['favourites']}))
P = sorted((far(out[a], out[b]), a, b) for a, b in itertools.combinations(out, 2)); print(len(out), 'styles. Closest pairs:', [(round(d, 2), a, b) for d, a, b in P[:6]]); assert P[0][0] > 0
(h / 'styles.json').write_text(json.dumps(out, separators=(',', ':')))
