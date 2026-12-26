"""styles.txt and the book -> styles.json: python3 fighters/styles.py. Stops if a line is wrong, a name is used twice or two styles are the same fighter.
A style gets: its nine traits, three favourites (blows the book names for it come first), aka = other names,
names = what the style itself calls a favourite, stand = favourites that only stand in for something the ring cannot do yet, lacks = what the book has and the ring has not."""
import json, pathlib, itertools, re, unicodedata
h = pathlib.Path(__file__).parent; T = 'aggression distance combos counter guard trick temper weight size'.split(); M = [n for n in json.loads((h / 'moves.json').read_text()) if n not in ('block', 'duck')]; out, aka = {}, {}
BOOK = json.loads((h / 'book/styles-book.json').read_text()); CLIP = json.loads((h / 'book/matched.json').read_text())
BLOW = {k: v.split() for k, v in (x.split('=') for x in 'jab=straight,cross=cross,bodycross=body,hook=hook,bodyhook=body,uppercut=upper rise,backfist=lash,round=arc round high,roundbody=low round,side=side,front=boot,push=boot,spinback=spun,axe=axe,crescent=crescent,spincrescent=crescent,wheel=wheel,handkick=wheel,jumpkick=kick scythe,k-front=boot,k-round=round arc,k-side=side,k-lunge=straight,w-elbow=elbow,knee=knee,w-knee=knee,w-low=legkick,g-chop=chop,g-axe=hammer,g-ridge=ridge,g-spear=spear,t-push=push,t-press=push'.split(','))}      # a movement in the book -> the blows in the ring that are it, the best first
HOLD = {'w-legs': 'tackle', 'w-down': 'throw', 'w-lift': 'lift', 'w-tie': 'clinch', 'w-waist': 'waist', 'w-top': 'pin', 'd-hip': 'hip', 'd-uchi': 'hip', 'd-osoto': 'reap', 'd-seoi': 'shoulder', 'd-fire': 'lift', 'd-lift': 'lift', 'd-inside': 'trip', 'd-single': 'tackle', 'd-snap': 'snap', 'd-spin': 'throw', 'd-choke': 'choke', 'd-ground': 'choke', 'd-guillotine': 'guillotine', 'd-armbar': 'armbar', 'd-triangle': 'triangle', 'd-armtri': 'triangle', 'd-kimura': 'armlock', 'd-kneebar': 'leglock', 'd-heel': 'leglock', 'd-toe': 'leglock', 'd-mount': 'pin', 'd-scarf': 'pin'}     # the same for throws and holds. Those without a movement go by their words, to the nearest thing the ring can do
GROUND = ('pin', 'guillotine', 'armbar', 'triangle', 'armlock', 'leglock'); HOLDING = (*GROUND, 'clinch', 'waist', 'choke')
NEAR = [(k, re.compile(p, re.I), re.compile(r)) for k, p, r in (('choke', 'hold', r'chok|strangl|round the (neck|throat)|rear naked'), ('leglock', 'hold', r'(leg|knee|ankle|foot|heel|toe) ?(lock|bar|hook|hold)|(twist|stretch|bend|turn)\w* (the|his) (leg|knee|ankle|foot|heel)'), ('armlock', 'hold', r'(arm|shoulder|elbow|wrist)\w* ?(lock|bar)|kimura|(twist|bend|turn)\w* (the|his) (arm|shoulder|elbow)'), ('shoulder', 'throw', r'over (the|his|one|a) shoulder|shoulder throw|seoi'), ('hip', 'throw', r'\bhips?\b'), ('reap', 'throw', r'reap|behind (the|his) (leg|knee|heel)'), ('sweep', 'throw', r'sweep|trip|reap|rasteira|sapuan|scissors|(hook|kick|heel|foot|crook|inner|outer).*(leg|heel|ankle|foot|feet|thigh)'), ('tackle', 'throw', r'(both|one|on the|to the|the|his|and) legs?\b|leg (or|grab)|double.leg'), ('lift', 'throw', r'lift|suplex|heave|off (his|the) feet|slam|pick|upside|over the (shoulder|back)'),
    ('pin', 'hold', r'ground|\bpin|mount|holds down|shoulders down|side control|sits|scarf|submission|leg ?lock|kneebar|foot|arm ?bar|across the body|face down|crab'), ('waist', 'throw|hold', r'waist|belt|round the (chest|body)|body lock'), ('throw', 'throw', ''), ('clinch', 'hold', ''))]
GUARDS = {'blockhigh', 'blockmid', 'cover', 'slip', 'duck', 'k-down', 'k-rise', 'k-shuto', 'w-check', 'd-sprawl'}     # defences the ring has: block, duck, shin, sprawl
LACK = dict(throw='throws', hold='holds', weapon='weapons', thrust='weapons', elbow='elbows', knee='knees', head='headbutts')
plain = lambda s: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()
for l in (h / 'styles.txt').read_text().splitlines():
    if not l or l[0] == '#': continue
    n, d, f = l.split('|'); n, *a = [x.strip() for x in n.replace(' = ', ',').split(',')]; f = f.split(); assert len(d) == 9 and set(d) <= set('012345678') and len(set(f)) == 3 and all(x in M for x in f) and n not in out, l
    for x in {plain(x) for x in (n, *a)}: assert x not in aka, f'{x}: both {n} and {aka[x]}'; aka[x] = n
    s = out[n] = {t: int(c) / 8 if i < 6 else int(c) / 4 - 1 for i, (t, c) in enumerate(zip(T, d))}; own, sure, near = {}, set(), []
    for i, m in enumerate(BOOK[n]['moves'] if n in BOOK else []):
        c, how = CLIP.get(n, {}).get(str(i), (None, '')); b = BLOW.get(c, [])
        for x in b: own.setdefault(x, m['name'])
        if b and how != 'like' and not set(b) & set(f): sure.add(b[0])
        elif b and not set(b) & {*f, *near}: near.append(b[0])     # only an example, but closer to the style than a blow the book does not name
    grab, real, K = {}, set(), [m['kind'] for m in BOOK[n]['moves']] if n in BOOK else []
    for i, m in enumerate(BOOK[n]['moves'] if n in BOOK else []):
        c, how = CLIP.get(n, {}).get(str(i), (None, '')); x = HOLD.get(c); real |= {x} if how != 'like' else set(); x = x or next((k for k, p, r in NEAR if re.fullmatch(p, m['kind']) and r.search(f"{m['name']}: {m['what']}".lower())), None)
        if x: grab.setdefault(x, []).append(m['name'])
    pairs, blows = K.count('throw') + K.count('hold'), sum(K.count(k) for k in ('hand', 'kick', 'elbow', 'knee', 'head')); slots = min(len(grab), round(3 * pairs / max(1, pairs + blows)), 1 if blows > 1 else 3) if K else 0     # a style of blows keeps at most one grab
    best = sorted(grab, key=lambda x: -len(grab[x])); up = [x for x in best if x not in HOLDING]; best = list(dict.fromkeys([*up[:1], *best]))[:slots]     # somebody has to go down before he can be pinned
    if pairs and not blows and len(best) < 3: best = (best + [x for x in ('throw', 'clinch', 'tackle') if x not in best])[:3]
    s['favourites'] = ([x for x in f if x in own] + [x for x in own if x in sure and x not in f] + near + [x for x in f if x not in own])
    s['favourites'] = list(dict.fromkeys(best + s['favourites']))[:3]; own |= {x: grab[x][0] for x in best if x in grab}
    if n in BOOK: s |= {'names': {x: own[x] for x in s['favourites'] if x in own}, 'stand': [x for x in s['favourites'] if x not in own or x in best and x not in real], 'lacks': list(dict.fromkeys(LACK[m['kind']] for i, m in enumerate(BOOK[n]['moves']) if m['kind'] in LACK and CLIP.get(n, {}).get(str(i), ' ')[0] not in HOLD | BLOW))}
    if a: s['aka'] = a
assert set(BOOK) <= set(out), set(BOOK) - set(out)
v = lambda c: [c[t] * (1 if i < 6 else .5) for i, t in enumerate(T)]; far = lambda a, b: sum((x - y) ** 2 for x, y in zip(v(a), v(b))) ** .5 + .15 * (3 - len({*a['favourites']} & {*b['favourites']}))
P = sorted((far(out[a], out[b]), a, b) for a, b in itertools.combinations(out, 2)); print(len(out), 'fighters,', len(BOOK), 'of them styles of the book. Closest pairs:', [(round(d, 2), a, b) for d, a, b in P[:8]]); assert P[0][0] > 0
k = [len(out[n]['names']) for n in BOOK]; print('styles with 3, 2, 1, 0 favourites out of the book:', [k.count(i) for i in (3, 2, 1, 0)])
does = {how: sum(h2 == how and (c in BLOW or c in HOLD or c in GUARDS) for d in CLIP.values() for c, h2 in d.values()) for how in ('own', 'same', 'drawn', 'like')}; all_ = sum(len(b['moves']) for b in BOOK.values()); print(f"how complete: the ring can do {sum(does.values())} of the {all_} moves in the book ({sum(does.values()) / all_:.0%})", does)
(h / 'styles.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
