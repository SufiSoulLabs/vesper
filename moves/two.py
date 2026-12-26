"""Two people fighting: the movement out of Harmony4D, without its photos.

  python -I moves/two.py test/03_grappling2.zip OUT.npz      every take, every picture

Harmony4D (Khirodkar, Song, Cao, Luo, Kitani, 2024; MIT) is about 350 GB of photos. The movement inside is a few MB,
so this reads only those bytes. Each take becomes an array: pictures x 2 people x 17 points x (x, y, z), in metres,
z up. The 17 points are COCO's (nose, eyes, ears, shoulders, elbows, wrists, hips, knees, ankles): no hands, no feet.
The files are pickles, which can carry code, so only plain numpy arrays are let through. Needs numpy.
"""
import concurrent.futures as cf, io, pickle, re, struct, sys, urllib.request, zipfile, zlib
import numpy as np

HOME = 'https://huggingface.co/datasets/Jyun-Ting/Harmony4D/resolve/main/'


def part(url, a, b):
    for go in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'Range': f'bytes={a}-{b}'}), timeout=40).read()
        except OSError:
            if go == 3: raise


class Far(io.RawIOBase):
    """A file on the web that is read in pieces."""
    def __init__(s, url):
        r = urllib.request.urlopen(urllib.request.Request(url, headers={'Range': 'bytes=0-0'}), timeout=40)
        s.p, s.url, s.n = 0, r.geturl(), int(r.headers['Content-Range'].split('/')[1])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = (0, s.p, s.n)[w] + o; return s.p
    def readinto(s, b):
        e = min(s.p + len(b), s.n)
        if e <= s.p: return 0
        d = part(s.url, s.p, e - 1); b[:len(d)] = d; s.p += len(d); return len(d)


class Safe(pickle.Unpickler):
    def find_class(s, module, name):
        if module in ('numpy.core.multiarray', 'numpy._core.multiarray') and name in ('_reconstruct', 'scalar') or module == 'numpy' and name in ('ndarray', 'dtype'):
            return super().find_class(module, name)
        raise ValueError(f'refused {module}.{name}')


def array(b):
    f = io.BytesIO(b); v = np.lib.format.read_magic(f)
    head = (np.lib.format.read_array_header_1_0 if v == (1, 0) else np.lib.format.read_array_header_2_0)(f)
    return Safe(f).load() if head[2].hasobject else np.load(io.BytesIO(b), allow_pickle=False)


def main(name, out):
    far = Far(HOME + name); z = zipfile.ZipFile(io.BufferedReader(far, 1 << 20))
    todo = sorted((i for i in z.infolist() if '/poses3d/' in i.filename and i.file_size), key=lambda i: i.filename)
    def get(i):
        d = part(far.url, i.header_offset, i.header_offset + 30 + len(i.filename) + 300 + i.compress_size)
        a, b = struct.unpack('<HH', d[26:30]); c = d[30 + a + b:30 + a + b + i.compress_size]
        p = array(zlib.decompress(c, -15) if i.compress_type == 8 else c); p = p.item() if getattr(p, 'shape', 1) == () else p
        return i.filename.split('/')[1], int(re.search(r'(\d+)\.npy', i.filename)[1]), {k: np.asarray(p[k], np.float32)[:, :3] for k in sorted(p)}
    with cf.ThreadPoolExecutor(8) as pool: got = list(pool.map(get, todo))
    takes = {}; lost = 0
    for take, n, p in got:
        if len(p) == 2: takes.setdefault(take, []).append((n, np.stack(list(p.values()))))
        else: lost += 1
    keep = {k: np.stack([p for _, p in v]) for k, v in takes.items()} | {k + '.at': np.array([n for n, _ in v]) for k, v in takes.items()}
    np.savez_compressed(out, **keep)
    print(name, len(takes), 'takes', sum(map(len, takes.values())), 'pictures of two people;', lost, 'left out')


if __name__ == '__main__': main(*sys.argv[1:])
