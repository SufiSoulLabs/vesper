"""styles.txt and the book -> styles.json: python3 fighters/styles.py. Stops if a line is wrong, a name is used twice or two styles are the same fighter.
A style gets: its nine traits, three favourites (blows the book names for it come first), aka = other names,
names = what the style itself calls a favourite, stand = favourites that only stand in for something the ring cannot do yet, lacks = what the book has and the ring has not."""
import json, pathlib, itertools, re, unicodedata
h = pathlib.Path(__file__).parent; T = 'aggression distance combos counter guard trick temper weight size'.split(); M = [n for n in json.loads((h / 'moves.json').read_text()) if n not in ('block', 'duck')]; out, aka = {}, {}
BOOK = json.loads((h / 'book/styles-book.json').read_text()); CLIP = json.loads((h / 'book/matched.json').read_text())
BLOW = {k: v.split() for k, v in (x.split('=') for x in 'jab=straight,cross=cross,bodycross=body,hook=hook,bodyhook=body,uppercut=upper rise,backfist=lash,round=arc round high,roundbody=low round,side=side,front=boot,push=boot,spinback=spun,axe=axe,crescent=crescent,spincrescent=crescent,wheel=wheel,handkick=wheel,jumpkick=kick scythe,k-front=boot,k-round=round arc,k-side=side,k-lunge=straight'.split(','))}      # a movement in the book -> the blows in the ring that are it, the best first
LACK = dict(throw='throws', hold='holds', weapon='weapons', thrust='weapons', elbow='elbows', knee='knees', head='headbutts')
plain = lambda s: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()
for l in (h / 'styles.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    n, d, f = l.split('|'); n, *a = [x.strip() for x in n.replace(' = ', ',').split(',')]; f = f.split(); assert len(d) == 9 and set(d) <= set('012345678') and len(set(f)) == 3 and all(x in M for x in f) and n not in out, l
    for x in {plain(x) for x in (n, *a)}: assert x not in aka, f'{x}: both {n} and {aka[x]}'; aka[x] = n
    s = out[n] = {t: int(c) / 8 if i < 6 else int(c) / 4 - 1 for i, (t, c) in enumerate(zip(T, d))}; own, sure = {}, set()
    for i, m in enumerate(BOOK[n]['moves'] if n in BOOK else []):
        c, how = CLIP.get(n, {}).get(str(i), (None, '')); b = BLOW.get(c, [])
        for x in b: own.setdefault(x, m['name'])
        if b and how != 'like' and not set(b) & set(f): sure.add(b[0])
    s['favourites'] = ([x for x in f if x in own] + [x for x in own if x in sure and x not in f] + [x for x in f if x not in own])[:3]
    if n in BOOK: s |= {'names': {x: own[x] for x in s['favourites'] if x in own}, 'stand': [x for x in s['favourites'] if x not in own], 'lacks': list(dict.fromkeys(LACK[m['kind']] for m in BOOK[n]['moves'] if m['kind'] in LACK))}
    if a: s['aka'] = a
assert set(BOOK) <= set(out), set(BOOK) - set(out)
v = lambda c: [c[t] * (1 if i < 6 else .5) for i, t in enumerate(T)]; far = lambda a, b: sum((x - y) ** 2 for x, y in zip(v(a), v(b))) ** .5 + .15 * (3 - len({*a['favourites']} & {*b['favourites']}))
P = sorted((far(out[a], out[b]), a, b) for a, b in itertools.combinations(out, 2)); print(len(out), 'fighters,', len(BOOK), 'of them styles of the book. Closest pairs:', [(round(d, 2), a, b) for d, a, b in P[:8]]); assert P[0][0] > 0
k = [len(out[n]['names']) for n in BOOK]; print('styles with 3, 2, 1, 0 favourites out of the book:', [k.count(i) for i in (3, 2, 1, 0)])
(h / 'styles.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
