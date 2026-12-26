"""Fetches the Wikipedia pages named in sources.txt into a folder outside the repository: python fighters/book/fetch.py OUTDIR
Forty pages in one request, one request at a time, and it waits as long as the site asks."""
import sys, json, time, pathlib, urllib.request, urllib.parse, urllib.error
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); f = out / 'pages.json'; R = json.loads(f.read_text()) if f.exists() else {}
T = sorted({t.strip() for l in open(pathlib.Path(__file__).parent / 'sources.txt') if '|' in l and l[0] != '#' for t in l.split('|')[1].split(';')} - set(R))
def ask(q):
    for _ in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php', urllib.parse.urlencode(q).encode(), {'User-Agent': 'fight-style-book/1.0'}), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(int(e.headers.get('retry-after') or 20) + 1)
for i in range(0, len(T), 40):
    part = T[i:i + 40]; q = dict(action='query', format='json', formatversion=2, prop='revisions', rvprop='ids|content', rvslots='main', redirects=1, titles='|'.join(part)); pages, to, more = {}, {}, {}
    while True:
        d = ask({**q, **more}); 
        for k in ('normalized', 'redirects'): to.update({r['from']: r['to'] for r in d['query'].get(k, [])})
        for p in d['query']['pages']:
            if p.get('revisions'): pages[p['title']] = p
        if 'continue' not in d: break
        more = d['continue']; time.sleep(1)
    for t in part:
        n = t
        for _ in range(3): n = to.get(n, n)
        r = pages.get(n, {}).get('revisions'); R[t] = {'title': n, 'rev': r[0]['revid'], 'text': r[0]['slots']['main']['content']} if r else {'title': n, 'missing': True, 'text': ''}
    f.write_text(json.dumps(R)); time.sleep(1.5)
print(len(R), 'pages; missing:', '; '.join(t for t, d in R.items() if d.get('missing'))); print('renamed:', '; '.join(f"{t} -> {d['title']}" for t, d in R.items() if not d.get('missing') and d['title'] != t)); print('short:', '; '.join(f"{t} {len(d['text'])}" for t, d in R.items() if not d.get('missing') and len(d['text']) < 3000))
