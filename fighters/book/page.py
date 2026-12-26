"""Makes the page's data from styles-book.json and matched.json (run match.py first), and the picture on top from a recorded kick: python fighters/book/page.py   writes book.json and index.html"""
import json, pathlib
here = pathlib.Path(__file__).parent; B = json.loads((here / 'styles-book.json').read_text()); M = json.loads((here / 'matched.json').read_text())
FAM = {'boxing and its ways': 'Boxing', 'kickboxing': 'Kickboxing', 'Japan and Okinawa': 'Japan', 'Korea': 'Korea', 'China': 'China', 'South-East Asia': 'South-East Asia', 'South Asia': 'South Asia', 'Central and West Asia': 'Central and West Asia', 'Africa': 'Africa', 'Europe': 'Europe', 'The Americas and the Pacific': 'Americas and Pacific'}
LATE = {'muay chaiya': 'Kickboxing', 'lerdrit': 'Kickboxing', 'kuntao': 'South-East Asia', 'combat hopak': 'Europe', 'hanbojutsu': 'Japan', 'shurikenjutsu': 'Japan', 'moringue': 'Africa'}
of, now = {}, None
for l in open(here / 'sources.txt'):
    if l.startswith('# --'): now = FAM.get(l[4:].strip(), 'Americas and Pacific')
    elif '|' in l and l[0] != '#': n = l.split('|')[0]; of[n] = LATE.get(n, now)
order = list(FAM.values()); rows = [dict(n=n, f=of[n], p=b['place'], m=[[m['kind'], m['name'], m['what'], int(m['proof'] == 'named')] + M.get(n, {}).get(str(i), []) for i, m in enumerate(b['moves'])], s=[[s['page'], s['revision']] for s in b['sources']]) for n, b in B.items()]
rows.sort(key=lambda r: order.index(r['f'])); (here / 'book.json').write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows) + '\n]\n')
P = json.loads((here.parent / 'poses.json').read_text()); I = {b: i for i, b in enumerate(P['bones'])}
def body(pose, ox):
    p = lambda b: (round(ox + pose[I[b] * 3], 1), round(196 - pose[I[b] * 3 + 1], 1)); o = ''
    def limb(a, b, w): (x, y), (u, v) = p(a), p(b); return f'<path d="M{x} {y}L{u} {v}" stroke-width="{w}"/>'
    for s in 'lr':
        for a, b, w in (('thigh', 'calf', 17), ('calf', 'foot', 12), ('foot', 'ball', 8), ('upperarm', 'lowerarm', 11), ('lowerarm', 'hand', 9), ('clavicle', 'upperarm', 14)): o += limb(f'{a}_{s}', f'{b}_{s}', w)
    for a, b, w in (('pelvis', 'spine_02', 25), ('spine_02', 'spine_03', 28), ('spine_03', 'neck_01', 22), ('neck_01', 'Head', 11), ('thigh_l', 'thigh_r', 20)): o += limb(a, b, w)
    x, y = p('Head'); return o + f'<circle cx="{x}" cy="{y - 7}" r="11.5" stroke="none" fill="currentColor"/>'
import sys
name = sys.argv[1] if len(sys.argv) > 1 else 'high'; Q = P['moves'][name]; k = [int(i * (len(Q) - 1) / 6) for i in range(1, 7)]
kick = ('<svg viewBox="0 0 860 214" role="img" aria-label="A recorded high kick in six moments, from the hit back to the stance" fill="none" stroke="currentColor" stroke-linecap="round">' + ''.join(f'<g opacity="{1 - .14 * i:.2f}">{body(Q[f], 70 + i * 140)}</g>' for i, f in enumerate(k)) + '</svg>')
print(len(rows), {f: sum(r['f'] == f for r in rows) for f in order}, (here / 'book.json').stat().st_size, list(P['moves']))
n = {h: sum(len(m) > 4 and m[5] == h for r in rows for m in r['m']) for h in ('own', 'same', 'drawn', 'built', 'like')}; total = sum(len(r['m']) for r in rows); pair = sum(m[0] in ('throw', 'hold') for r in rows for m in r['m'])
two = sum(m[0] in ('throw', 'hold') and len(m) > 4 for r in rows for m in r['m']); watch = f"{sum(n.values())} of the {total} moves can be watched: {n['own']} are done by a person who practises that style (Shotokan karate and tai chi), {n['same']} are the same move by another fighter, {n['drawn']} are the same move drawn by hand after a teacher, {n['built']} are built by us from research because nobody recorded them, and {n['like']} are only a close example. The rest have nothing to watch yet. Of the {pair} throws and holds, {two} can be watched."
(here / 'index.html').write_text((here / 'page.html').read_text().replace('KICK', kick).replace('WATCH', watch))
