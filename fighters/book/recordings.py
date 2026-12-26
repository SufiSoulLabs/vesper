"""Gets the recordings that clips.txt names: python fighters/book/recordings.py WORK   then match.py WORK, then page.py. Needs numpy.
Ohio State's fighter goes to WORK/osu, Carnegie Mellon to WORK/raw, both on our skeleton by the readers in library/motion/recordings.py."""
import io, os, pathlib, sys, urllib.request, zipfile, numpy as np
here = pathlib.Path(__file__).resolve().parent; ns = {}; exec((here.parents[1] / 'library/motion/recordings.py').read_text().split("if __name__=='__main__'")[0], ns)
w = pathlib.Path(sys.argv[1]); [(w / d).mkdir(parents=True, exist_ok=True) for d in ('raw', 'osu', 'bvh')]
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
def cmu(n):
    o = w / 'raw' / f'{n}.npz'
    if not o.exists(): g = w / 'raw' / f'{n}.glb'; g.write_bytes(get(f'https://huggingface.co/datasets/codepawl/cmu-mocap-glb/resolve/main/engine/{n}/{n}.glb')); ns['load'](g, o); g.unlink()
    return o
rest = np.load(cmu('13_17-boxing'))['rest']; takes = {l.split('|')[2].strip() for l in open(here / 'clips.txt') if '|' in l and l[0] != '#'}
if not list((w / 'bvh').glob('*.bvh')):
    Z = zipfile.ZipFile(io.BytesIO(get('https://accad.osu.edu/sites/accad.osu.edu/files/Male2_bvh.zip')))
    for i in Z.namelist():
        if i.endswith('.bvh'): (w / 'bvh' / os.path.basename(i)).write_bytes(Z.read(i))
import subprocess
for f in sorted({t[4:].split('/')[0] for t in takes if t[:4] == 'two:'}):
    o = w / 'two' / f'{f}.npz'; o.parent.mkdir(exist_ok=True)
    if not o.exists(): subprocess.run([sys.executable, '-I', str(here.parents[1] / 'moves/two.py'), f.replace('-', '/', 1) + '.zip', str(o)], check=True)
subprocess.run([sys.executable, '-I', str(here.parents[1] / 'moves/drawn.py'), str(w / 'map.npz'), *sorted({t[4:].split()[0] for t in takes if t[:4] == 'map:'})], check=True)
for f in sorted({t[3:].split()[0] for t in takes if t[:3] == 'g1:'}):
    o = w / 'g1' / f'{f}.npz'; o.parent.mkdir(exist_ok=True); b = o.with_suffix('.bvh')
    if not o.exists(): b.write_bytes(get(f'https://huggingface.co/datasets/exptech/g1-moves/resolve/main/karate/{f}/capture/{f}.bvh')); subprocess.run([sys.executable, '-I', str(here.parents[1] / 'moves/bvh.py'), str(b), str(o), '2'], check=True); b.unlink()
takes = {t for t in takes if t[:4] not in ('two:', 'map:') and t[:3] != 'g1:'}
for t in sorted(takes):
    if t[:4] != 'osu:': cmu(t)
    elif not (w / 'osu' / f'{t[4:]}.npz').exists(): ns['fit'](str(w / 'bvh'), t[4:], rest, w / 'osu' / f'{t[4:]}.npz')
print(len(takes), 'recordings')
