"""Gets the free fight recordings: python3 moves/fetch.py WORK   (Carnegie Mellon, as repacked at huggingface.co/datasets/codepawl/cmu-mocap-glb)
Each becomes WORK/name.npz: every bone, 60 times a second, by the reader in library/motion/recordings.py. Already fetched ones are skipped."""
import sys, json, re, urllib.request, pathlib, concurrent.futures as cf
here = pathlib.Path(__file__).resolve().parent; src = (here.parent / 'library/motion/recordings.py').read_text(); ns = {}; exec(src.split('CUTS={')[0], ns); load = ns['load']
DS = 'https://huggingface.co/%sdatasets/codepawl/cmu-mocap-glb/'
YES = re.compile(r'punch|kick|\d-boxing|karate|geri|bassai|empi|heian|attack|strike|fight|martial', re.I)
def names():
    out, u = [], DS % 'api/' + 'tree/main/engine?limit=1000'
    while u: r = urllib.request.urlopen(u, timeout=60); out += [x['path'].split('/')[-1] for x in json.load(r)]; m = re.search(r'<([^>]+)>; rel="next"', r.headers.get('Link') or ''); u = m and m[1]
    return sorted(n for n in out if YES.search(n))
def get(a):
    n, work = a; o = work / f'{n}.npz'
    if o.exists(): return n, 'kept'
    g = work / f'{n}.glb'
    try: urllib.request.urlretrieve(DS % '' + f'resolve/main/engine/{n}/{n}.glb', g); k = load(g, o); return n, f'{k / 60:.0f} s'
    except Exception as e: return n, f'FAILED {e}'
    finally: g.unlink(missing_ok=True)
if __name__ == '__main__':
    work = pathlib.Path(sys.argv[1]); work.mkdir(exist_ok=True); L = names(); print(len(L), 'recordings')
    with cf.ProcessPoolExecutor(3) as p:
        for n, s in p.map(get, [(n, work) for n in L]): print(n, s, flush=True)
