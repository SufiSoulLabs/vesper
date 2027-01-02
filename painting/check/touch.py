# Do his limbs pass through each other? python3 touch.py hero.js [clip,clip] : each limb is a capsule as thick as his own mesh, and every overlap deeper than 10 mm is named.
# The idea (measure first, repair the pose, then look) is from pose-contact-skill, MIT; the code is ours. Neighbouring limbs always overlap at the joint, so those pairs are left out.
# SIZE=1.21 before it: the same body grown by the story, at its largest (GROWN in look.js, bulk in game.js).
import os, sys, re, json, gzip, base64, struct, itertools, numpy as np
raw = gzip.decompress(base64.b64decode(re.search(r'"([A-Za-z0-9+/=]{1000,})"', open(sys.argv[1]).read()).group(1)))
n = struct.unpack('<I', raw[12:16])[0]; J = json.loads(raw[20:20 + n]); B = raw[28 + n:]
def acc(i):
    a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; t = {5121: 'u1', 5123: '<u2', 5125: '<u4', 5126: '<f4', 5120: 'i1', 5122: '<i2'}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    o = v.get('byteOffset', 0) + a.get('byteOffset', 0); s = np.dtype(t).itemsize * c; st = v.get('byteStride', s); d = np.frombuffer(B, 'u1', count=st * (a['count'] - 1) + s, offset=o)
    x = np.lib.stride_tricks.as_strided(d, (a['count'], s), (st, 1)).copy().view(t).reshape(a['count'], c); return x / {'u1': 255, '<u2': 65535}[t] if a.get('normalized') and t in ('u1', '<u2') else x
N = J['nodes']; par = {c: i for i, m in enumerate(N) for c in m.get('children', [])}; sk = J['skins'][0]; jn = sk['joints']; name = {N[j]['name']: j for j in jn}
def mat(t, r, s):
    x, y, z, w = r; R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]); M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M
size = 0.
def world(pose):
    W = {}
    def g(i):
        if i not in W:
            m = N[i]; p = pose.get(i, {}); L = mat(p.get('translation', np.array(m.get('translation', [0, 0, 0])) * (1 + size * .7 * (m.get('name', '').endswith('_Upperarm')))), p.get('rotation', m.get('rotation', [0, 0, 0, 1])), p.get('scale', m.get('scale', [1, 1, 1]))); W[i] = g(par[i]) @ L if i in par else L
        return W[i]
    for j in range(len(N)): g(j)
    return W
if '--names' in sys.argv: print(sorted(name)); print([a['name'] for a in J['animations']]); sys.exit()
ib = acc(sk['inverseBindMatrices']).reshape(-1, 4, 4).transpose(0, 2, 1); bind = {j: np.linalg.inv(ib[k]) for k, j in enumerate(jn)}
P, D = [], []
for m in N:
    if 'mesh' in m and 'skin' in m:
        for p in J['meshes'][m['mesh']]['primitives']:
            a = p['attributes']; P.append(acc(a['POSITION'])); q = acc(a['JOINTS_0']); w = acc(a['WEIGHTS_0']); D.append(q[np.arange(len(q)), w.argmax(1)])
P, D = np.concatenate(P), np.concatenate(D).astype(int)
LIMBS = {'upper arm R': ('R_Upperarm', 'R_Forearm'), 'forearm R': ('R_Forearm', 'R_Hand'), 'upper arm L': ('L_Upperarm', 'L_Forearm'), 'forearm L': ('L_Forearm', 'L_Hand'), 'thigh R': ('R_Thigh', 'R_Calf'), 'calf R': ('R_Calf', 'R_Foot'), 'thigh L': ('L_Thigh', 'L_Calf'), 'calf L': ('L_Calf', 'L_Foot'), 'hand R': ('R_Hand', None), 'hand L': ('L_Hand', None), 'head': ('Head', None), 'chest': ('Spine2', 'Neck'), 'belly': ('Spine1', 'Spine2')}
def far(pt, a, b): d = b - a; t = np.clip(((pt - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(pt - a - t[..., None] * d, axis=-1)
E = {}
for k, (a, b) in LIMBS.items():
    A = bind[name[a]][:3, 3]; own = P[D == jn.index(name[a])]
    if b: Z = bind[name[b]][:3, 3]
    else: Z = own.mean(0) + (own.mean(0) - A) * .5   # a hand or a head: along its own mesh
    E[k] = (name[a], np.linalg.inv(bind[name[a]]) @ np.append(Z, 1), float(np.percentile(far(own, A, Z), 60)))
size = float(os.environ.get('SIZE', 1)) - 1; more = {'upper arm': 1.0, 'forearm': .5, 'thigh': .65, 'calf': .4, 'chest': 1.0, 'belly': .4}
if size:
    E = {k: (j, z, r * (1 + size * next((v for m, v in more.items() if k.startswith(m)), 0))) for k, (j, z, r) in E.items()}
def near(a, b, c, d):
    t = np.linspace(0, 1, 25)[:, None]; x = a + (b - a) * t; return far(x, c, d).min()
print('thickness (mm):', {k: round(v[2] * 1000) for k, v in E.items()})
want = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else None
for an in J['animations']:
    if want and an['name'] not in want: continue
    ch = [(c['target']['node'], c['target']['path'], acc(an['samplers'][c['sampler']]['input'])[:, 0], acc(an['samplers'][c['sampler']]['output'])) for c in an['channels'] if c['target']['path'] != 'weights']; end = max(c[2][-1] for c in ch); worst = {}
    for t in np.linspace(0, end, 12):
        pose = {}
        for node, path, ti, out in ch:
            i = int(np.clip(np.searchsorted(ti, t) - 1, 0, max(0, len(ti) - 2))); f = 0 if len(ti) < 2 else float(np.clip((t - ti[i]) / (ti[i + 1] - ti[i]), 0, 1)); a, b = out[i], out[min(i + 1, len(out) - 1)]
            if path == 'rotation' and a @ b < 0: b = -b
            v = a + (b - a) * f; v = v * (1 + size * .7) if path == 'translation' and J['nodes'][node]['name'].endswith('_Upperarm') else v; pose.setdefault(node, {})[path] = v / np.linalg.norm(v) if path == 'rotation' else v
        W = world(pose); seg = {k: (W[j][:3, 3], (W[j] @ z)[:3], r) for k, (j, z, r) in E.items()}
        for x, y in itertools.combinations(seg, 2):
            if E[x][0] == par.get(E[y][0]) or E[y][0] == par.get(E[x][0]) or {x, y} <= {'chest', 'belly', 'upper arm R', 'upper arm L', 'head', 'thigh R', 'thigh L'}: continue
            over = seg[x][2] + seg[y][2] - near(*seg[x][:2], *seg[y][:2])
            if over > .010 and over > worst.get((x, y), (0,))[0]: worst[x, y] = (over, t)
    print(f"{an['name']:10}", '; '.join(f'{x} in {y} {o * 1000:.0f} mm at {t:.2f}s' for (x, y), (o, t) in sorted(worst.items(), key=lambda q: -q[1][0])) or 'clear')
