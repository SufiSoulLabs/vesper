"""Is every named move really on the page of its style? python fighters/book/check.py PAGESDIR [-v]   writes styles-book.json
A move counts as found when its name, in one of the spellings given, stands in the text of a page listed for that style in sources.txt."""
import sys, json, re, pathlib, unicodedata
here = pathlib.Path(__file__).parent; P = json.loads((pathlib.Path(sys.argv[1]) / 'pages.json').read_text()); v = '-v' in sys.argv
KIND = dict(x='stance', p='hand', e='elbow', k='kick', n='knee', h='head', s='body', t='throw', g='hold', w='weapon', v='thrust', b='defence', m='movement')
def flat(t): t = re.sub(r'\[\[(?:[^\[\]|]*\|)?([^\[\]|]*)\]\]', r'\1', t).replace('ð', 'd').replace('Ð', 'd').replace('æ', 'ae').replace('ß', 'ss'); t = re.sub(r'<ref[^>/]*/>|<ref.*?</ref>', ' ', t, flags=re.S); t = re.split(r'==+ *(?:See also|References|External links|Further reading) *==+', t)[0]; t = unicodedata.normalize('NFKD', t).replace('ı', 'i'); t = ''.join(c for c in t if not unicodedata.combining(c)).lower(); return ' ' + re.sub(r"[^\w]+", ' ', re.sub(r"['’ʻ`]|\[\[[^\]|]*\||'''?", ' ', t)) + ' '
flat_page = {k: flat(p['text']) for k, p in P.items()}
GENERAL = set('low long short high back body leg legs arm arms hand hands head face hip hips knee knees elbow elbows kick kicks punch punches fist fists throw throws hold holds lock locks grip grab stance stances guard step steps block blocks palm palms finger fingers strike strikes striking stick staff sword knife weapon weapons shield belt jacket form forms ground jump jumps turn circle circular two five six eight twelve open close stand standing left right wide straight animal footwork footworks point cut cuts cutting thrust throwing pin pins fall feet foot'.split())
def same(hit, first):   # another spelling of the same name proves it; an everyday word does not
    return flat(hit) == flat(first) or (flat(hit).strip() not in GENERAL and flat(hit).strip()[:-1] not in GENERAL)
S = {l.split('|')[0]: l.strip().split('|')[1].split(';') for l in open(here / 'sources.txt') if '|' in l and l[0] != '#'}; book, bad = {}, []
for f in ('1.txt', '2.txt', '3.txt'):
    for l in open(here / f):
        name, place, moves = l.rstrip('\n').split('|'); assert name not in book, name; src = [t for t in S.get(name, []) if P.get(t, {}).get('text')]; M = []
        if not src: bad.append(f'{name}: NO SOURCE')
        for m in moves.split(';'):
            assert re.match(r'^[a-z] [^:]+: .+', m) and m[0] in KIND, (name, m); terms, what = m[2:].split(': ', 1); T = terms.split('/')
            hit = next(((t, s) for t in T for s in src if flat(t) in flat_page[s] or flat(t).rstrip() + 's ' in flat_page[s]), None); M.append(dict(kind=KIND[m[0]], name=T[0], what=what, proof='named' if hit and same(hit[0], T[0]) else 'word' if hit else 'none', page=hit and P[hit[1]]['title']))
            if not hit: bad.append(f'{name}: {terms}')
        book[name] = dict(place=place, sources=[dict(page=P[t]['title'], revision=P[t]['rev']) for t in src], moves=M)
n = sum(len(b['moves']) for b in book.values()); C = {k: sum(m['proof'] == k for b in book.values() for m in b['moves']) for k in ('named', 'word', 'none')}
print(len(book), 'styles', n, 'moves:', ', '.join(f'{k} {c} ({c / n:.0%})' for k, c in C.items())); (here / 'styles-book.json').write_text(json.dumps(book, ensure_ascii=False, indent=0))
if v: print('\n'.join(bad)); print('sources without a style:', [s for s in S if s not in book])
