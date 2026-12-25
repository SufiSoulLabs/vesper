"""The people behind the glass: python -I shadows.py MPFB2_DATA_FOLDER shadows.png [sheet.png]

Real bodies (MakeHuman, CC0), young and old, posed by the bones, dressed, and then only their outline is kept.
The picture holds forty-eight of them, eight across and six down. Red is how far inside or outside the outline a point is, so edges stay sharp up close.
"""
import gzip, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

DATA = Path(sys.argv[1]); BIG = 768; CELL = 256; TALL = 2.4        # each picture is TALL metres high, and as wide
VERT, FACE = [], []
for l in open(DATA / "3dobjs/base.obj"):
    p = l.split()
    if p[:1] == ["v"]: VERT.append([float(x) for x in p[1:4]])
    elif p[:1] == ["f"]: FACE.append([int(q.split("/")[0]) - 1 for q in p[1:]])
VERT = np.array(VERT)
G = json.load(open(DATA / "mesh_metadata/basemesh_vertex_groups.json"))
ids = lambda n: np.concatenate([np.arange(a, b + 1) for a, b in G[n]])  # noqa: E731
RIG = json.load(open(DATA / "rigs/standard/rig.game_engine.json")); RIG = RIG.get("bones", RIG)
WT = json.load(open(DATA / "rigs/standard/weights.game_engine.json"))["weights"]
BONES = []
def order(b):
    if b in BONES: return
    if RIG[b].get("parent"): order(RIG[b]["parent"])
    BONES.append(b)
for b in RIG: order(b)
W = np.zeros((len(VERT), len(BONES)))
for k, b in enumerate(BONES):
    for i, x in WT[b]: W[int(i), k] = x
W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
NEXT = {"upperarm": "lowerarm", "lowerarm": "hand", "hand": "middle_02", "thigh": "calf", "calf": "foot", "foot": "ball", "clavicle": "upperarm"}


def target(n):
    f = DATA / "targets/macrodetails" / f"{n}.target.gz"; out = np.zeros_like(VERT)
    for l in gzip.open(f, "rt"):
        q = l.split()
        if q and q[0] != "#": out[int(q[0])] += [float(x) for x in q[1:4]]
    return out


def body(kind, age, build="averagemuscle-averageweight"):
    v = VERT.copy()
    for r in ("african", "asian", "caucasian"): v += target(f"{r}-{kind}-{age}") / 3
    return v + target(f"universal-{kind}-{age}-{build}")


def rot(axis, deg):
    a = np.array(axis, float); a /= np.linalg.norm(a); t = np.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def onto(a, b):
    a, b = np.array(a, float), np.array(b, float); a /= np.linalg.norm(a); b /= np.linalg.norm(b); x = np.cross(a, b); s = np.linalg.norm(x)
    return np.eye(3) if s < 1e-6 else rot(x, np.degrees(np.arctan2(s, a @ b)))


class Person:
    """x is their left, y up, z the way they face. Directions are given like that; turn is where the body faces, 0 towards the street."""
    def __init__(s, kind="female", age="young", build="averagemuscle-averageweight", tall=1.68, coat=.018, legs=.02, skirt=0, hair="short", at=(0, 0), turn=0, lean=(0, 0), hips=(0, 0), head=(0, 0, 0), dress=True, base=None, **aim):
        v = body(kind, age, build); b = ids("body"); k = tall / np.ptp(v[b, 1]); v = (v - [0, v[b, 1].min(), 0]) * k
        J = {n: v[ids(RIG[n]["head"]["cube_name"])].mean(0) if RIG[n]["head"].get("cube_name") else v[RIG[n]["head"]["vertex_indices"]].mean(0) for n in BONES}
        nrm = np.zeros_like(v)
        for f in FACE:
            c = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]])
            for i in f: nrm[i] += c
        nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
        w = lambda *n: sum(W[:, BONES.index(q)] for q in n)  # noqa: E731
        limb = lambda q: w(q + "_l", q + "_r")  # noqa: E731
        v = v + nrm * ((w("spine_01", "spine_02", "spine_03", "pelvis") + limb("clavicle")) * coat + (limb("upperarm") + limb("lowerarm") * .8) * coat * .9 + (limb("thigh") + limb("calf")) * legs)[:, None]
        hd = J["head"]; tip = v[b, 1].max(); mid = np.array([0, (hd[1] + tip) / 2 + .02, hd[2] + .01]); q = v - mid; scalp = (W[:, BONES.index("head")] > .6) & ((q[:, 2] < .035) & (q[:, 1] > -.055) & (q[:, 1] - q[:, 2] * 1.0 > -.02)); grow = np.zeros(len(v)); grow[scalp] = 1
        curl = np.sin(v[:, 0] * 190) * np.sin(v[:, 1] * 170 + 1) * np.sin(v[:, 2] * 180 + 2)
        amount = {"short": .020, "crop": .010, "curls": .015, "long": .022, "bun": .016, "bald": 0, "cap": .012, "bob": .034}[hair]
        v = v + nrm * (grow * amount * (1 + (.7 if hair == "curls" else .15) * curl))[:, None]
        s.v, s.J, s.hair, s.mid, s.k = v, J, hair, mid, tall / 1.7
        R, P = {}, {}
        for n in BONES:
            par = RIG[n].get("parent"); base_, sd = (n[:-2], n[-2:]) if n[-2:] in ("_l", "_r") else (n, "")
            if not par: R[n], P[n] = np.eye(3), J[n].copy(); continue
            P[n] = P[par] + R[par] @ (J[n] - J[par]); r = R[par]
            if n == "pelvis": r = rot((1, 0, 0), hips[0]) @ rot((0, 0, 1), hips[1])
            if n.startswith("spine"): r = rot((1, 0, 0), lean[0] / 3) @ rot((0, 0, 1), lean[1] / 3) @ r
            if n in ("neck_01", "head"): r = rot((0, 1, 0), head[1] / 2) @ rot((1, 0, 0), head[0] / 2) @ rot((0, 0, 1), head[2] / 2) @ r
            key = {"upperarm": "arm", "lowerarm": "fore", "hand": "hand", "thigh": "thigh", "calf": "calf", "foot": "foot"}.get(base_)
            if base_ == "clavicle" and "arm" + sd in aim: up = np.array(aim["arm" + sd], float); up = up[1] / np.linalg.norm(up); r = rot((0, 0, 1), (22 if sd == "_l" else -22) * max(0, up + .1)) @ r
            if key and key + sd in aim: r = onto(R[par] @ (J[NEXT[base_] + sd] - J[n]), aim[key + sd]) @ R[par]
            R[n] = r
        s.R, s.P = R, P; T = rot((0, 1, 0), turn); out = np.zeros_like(v)
        for k_, n in enumerate(BONES): out += W[:, k_:k_ + 1] * ((v - J[n]) @ R[n].T + P[n])
        s.T, s.out = T, out @ T.T; low = s.out[b, 1].min() if base is None else base; s.off = np.array([at[0], at[1] - low, 0]); s.out += s.off
        s.skirt, s.dress = skirt, dress
    def spot(s, bone, p=(0, 0, 0)):   # a place that moves with a bone, in metres from it
        return s.T @ (s.P[bone] + s.R[bone] @ (np.array(p) * s.k)) + s.off
    def onhead(s, p): return s.T @ (s.P["head"] + s.R["head"] @ (s.mid + np.array(p) * s.k - s.J["head"])) + s.off
    def draw(s, c):
        use = np.zeros(len(VERT), bool); use[ids("body")] = 1
        if s.skirt: use[ids("helper-skirt")] = 1
        if s.hair == "long": use[ids("helper-hair")] = 1
        for f in FACE:
            if all(use[i] for i in f): c.poly(s.out[f])
        J, k = (lambda n: s.spot(n)), s.k                                         # cloth hangs straight where a body does not
        def cloth(a, b, w0, w1): c.curve([a, a * .5 + b * .5, b], w0 * k, w1 * k, 24)
        if s.dress:
            for q in ("_l", "_r"):
                if not s.skirt: cloth(J("thigh" + q), J("calf" + q), .185, .160); cloth(J("calf" + q), J("foot" + q) + [0, .02, 0], .160, .150)
                cloth(J("upperarm" + q), J("lowerarm" + q), .125, .112); cloth(J("lowerarm" + q), J("lowerarm" + q) * .12 + J("hand" + q) * .88, .110, .090)
            w = W[:, [BONES.index(n) for n in ("pelvis", "spine_01", "spine_02")]].sum(1); w[ids("body")[-1] + 1:] = 0; i = np.where(w > .75)[0]; c.hull(s.out[i[s.out[i][:, 1] > J("thigh_l")[1] - .07 * k]])
            c.curve([J("neck_01") * .6 + J("head") * .4, J("neck_01"), J("spine_03")], .092 * k, .17 * k)
        if s.hair == "curls":
            for n in range(26): u = 2.39996 * n; y = 1 - 1.25 * n / 25; r = np.sqrt(max(0, 1 - y * y)); c.ball(s.onhead((np.cos(u) * r * .085, .035 + y * .075, -.035 + np.sin(u) * r * .080)), .036 * k)
        if s.hair == "bun": c.ball(s.onhead((0, .085, -.105)), .058 * s.k)
        if s.hair == "bob": [c.ball(s.onhead((x, y, z)), r * s.k) for x, y, z, r in ((.06, -.03, -.03, .055), (-.06, -.03, -.03, .055), (0, -.04, -.07, .07))]
        if s.hair == "cap": c.hull([s.onhead((x, .055 + y, z)) for x in (-.075, .075) for y, z in ((0, .09), (.07, .03), (.075, -.06), (0, -.115))]); c.hull([s.onhead((x, y, z)) for x in (-.06, .06) for y, z in ((.055, .08), (.072, .08), (.046, .165))])


class Page:
    def __init__(s): s.im = Image.new("L", (BIG, BIG), 0); s.d = ImageDraw.Draw(s.im); s.zoom, s.low, s.side = 1., 0., 0.
    def near(s, zoom, low, side=0): s.zoom, s.low, s.side = zoom, low, side       # closer, cut off at this height, moved sideways
    def xy(s, p): return ((p[0] + s.side) * s.zoom / TALL + .5) * BIG, (1 - (p[1] - s.low) * s.zoom / TALL) * BIG
    def poly(s, P, v=255): s.d.polygon([s.xy(p) for p in P], fill=v)
    def ball(s, p, r, ry=None): x, y = s.xy(p); a, b = r * s.zoom / TALL * BIG, (ry or r) * s.zoom / TALL * BIG; s.d.ellipse((x - a, y - b, x + a, y + b), fill=255)
    def line(s, P, w):
        q = [s.xy(p) for p in P]; s.d.line(q, fill=255, width=max(1, round(w * s.zoom / TALL * BIG)), joint="curve"); [s.ball(p, w / 2) for p in P]
    def hull(s, P):
        q = sorted({tuple(s.xy(p)) for p in P}); cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); half = []  # noqa: E731
        for seq in (q, q[::-1]):
            h = []
            for p in seq:
                while len(h) > 1 and cr(h[-2], h[-1], p) <= 0: h.pop()
                h.append(p)
            half += h[:-1]
        s.d.polygon(half, fill=255)
    def curve(s, P, w0, w1=None, n=40):      # a soft line through points, thinner towards its end
        P = np.array([P[0], *P, P[-1]], float); w1 = w0 if w1 is None else w1; m = len(P) - 3
        for i in range(n * m + 1):
            t = min(i / n, m - 1e-6); k = int(t); t -= k; a, b, c, d = P[k:k + 4]; p = .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); s.ball(p, (w0 + (w1 - w0) * i / (n * m)) / 2)


exec(open(Path(__file__).with_name("shadows_who.py")).read())


def field(im):                               # signed distance to the outline, by jumping
    m = np.array(im) > 127; n = len(m); yy, xx = np.mgrid[0:n, 0:n]; res = []
    for inside in (m, ~m):
        by, bx = np.where(inside, yy, -9999), np.where(inside, xx, -9999); best = (by - yy) ** 2. + (bx - xx) ** 2; j = n // 2
        while j >= 1:
            for dy in (-j, 0, j):
                for dx in (-j, 0, j):
                    if dx or dy:
                        Y, X = np.clip(yy + dy, 0, n - 1), np.clip(xx + dx, 0, n - 1); cy, cx = by[Y, X], bx[Y, X]; d = (cy - yy) ** 2. + (cx - xx) ** 2; q = d < best; by, bx, best = np.where(q, cy, by), np.where(q, cx, bx), np.where(q, d, best)
            j //= 2
        res.append(np.sqrt(best))
    return (res[1] - res[0]) * TALL / n       # metres, positive inside


if __name__ == "__main__":
    only = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(48); atlas = Image.new("L", (CELL * 8, CELL * 6)); sheet = Image.new("RGB", (2400, 1800), (255, 196, 120))
    for i in only:
        c = Page(); WHO[i](c); d = field(c.im); a = Image.fromarray((np.clip(d / .24 + .5, 0, 1) * 255).astype(np.uint8)).resize((CELL, CELL), Image.BOX); atlas.paste(a, (i % 8 * CELL, i // 8 * CELL))
        sheet.paste((58, 26, 58), (i % 8 * 300, i // 8 * 300), c.im.resize((300, 300), Image.LANCZOS))
    atlas.save(sys.argv[2], optimize=True); len(sys.argv) > 3 and sheet.save(sys.argv[3])
