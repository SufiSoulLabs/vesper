"""Other people, whole and moving: python folk.py MPFB2_DATA_FOLDER FACEUNITS_FOLDER OUT_FOLDER [woman,child,elder,heavy]   -> OUT/woman.glb and so on
Real human shapes (MakeHuman, CC0) of any age and build, dressed, on the skeleton the recordings have, with every move of library/motion/folk.json in them. No Blender needed.
Everybody gets the same moving face as Vesper: the expressions are UNITS in human.py, and the eyes turn on bones of their own (library/parts/mood.js and eyes.js).
To add somebody: one entry in WHO (body, height, skin, hair; moves = whose walk and wait they borrow), one in STAND if they stand in their own way, and one function of that name that dresses them. person.sh builds them and photographs them beside Vesper. Where the data comes from: README.md, "A different hero"."""
import json, math, os, re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import human, vesper3 as K  # noqa: E402
from vesper3 import Piece, disc, ease, eye, join, normals, relax, rgb, tube, unit  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "library/motion")); FOLK = json.loads((HERE.parent / "library/motion/folk.json").read_text()); REC = FOLK["bones"]; B = REC + ["grip_l", "bend_l", "grip_r", "bend_r", "L_Eye", "R_Eye"]; K.BONES[:] = B; UNITS = dict(human.UNITS); K.SHAPES[:] = [*UNITS, "his"]; FACE0 = 10 + len(B)
AVG = "averagemuscle-averageweight"
SOFT = {**human.BOTH("eye-height2-incr", .6), **human.BOTH("eye-height1-incr", .3), **human.BOTH("eye-scale-incr", .6), **human.BOTH("eye-bag-decr", .8), "mouth/mouth-angles-up": .55, "forehead/forehead-scale-vert-decr": .2}
WHO = {   # shapes and how much of each; metres tall; how much larger the head is than life; skin; hair
    "woman": dict(mix={f"universal-female-young-{AVG}": 1, "african-female-young": .5, "asian-female-young": .2, "caucasian-female-young": .3, f"proportions/female-young-{AVG}-idealproportions": .6}, face={"head/head-oval": .5, "chin/chin-width-decr": .5, "chin/chin-height-decr": .25, "mouth/mouth-lowerlip-volume-incr": .5, "mouth/mouth-upperlip-volume-incr": .35, "nose/nose-scale-horiz-decr": .35, "cheek/l-cheek-bones-incr": .4, "cheek/r-cheek-bones-incr": .4, **SOFT}, tall=1.70, head=1.05, skin="#9c5c3c", hair="#1d1626"),
    "child": dict(mix={f"universal-female-child-{AVG}": 1, "african-female-child": .2, "asian-female-child": .6, "caucasian-female-child": .2}, face={"head/head-round": .4, "cheek/l-cheek-volume-incr": .4, "cheek/r-cheek-volume-incr": .4, **SOFT}, tall=1.16, head=1.08, skin="#dfa67c", hair="#2a1a24"),
    "elder": dict(mix={"universal-male-old-averagemuscle-minweight": .6, f"universal-male-old-{AVG}": .4, "african-male-old": .2, "asian-male-old": .3, "caucasian-male-old": .5}, face={"mouth/mouth-angles-up": .6}, tall=1.68, head=1.04, skin="#cf9672", hair="#e6e0e6"),
    "heavy": dict(mix={"universal-male-young-averagemuscle-maxweight": .85, f"universal-male-young-{AVG}": .15, "african-male-young": .3, "caucasian-male-young": .7}, face={"stomach/stomach-pregnant-incr": .25, "mouth/mouth-angles-up": .6}, tall=1.80, head=1.02, skin="#b06e48", hair="#3b2020"),
    "grandmother": dict(moves="woman", mix={f"universal-female-old-{AVG}": 1, "african-female-old": .2, "asian-female-old": .4, "caucasian-female-old": .4}, face={"head/head-round": .3, "mouth/mouth-angles-up": .6, **SOFT}, tall=1.56, head=1.06, skin="#c98f6c", hair="#ded6e2"),
    "noor": dict(moves="woman", mix={f"universal-female-young-{AVG}": .25, "universal-female-young-averagemuscle-minweight": .35, "universal-female-young-maxmuscle-minweight": .40, "african-female-young": .15, "asian-female-young": .35, "caucasian-female-young": .5, f"proportions/female-young-{AVG}-idealproportions": 1},
                 face={"torso/torso-vshape-incr": .25, "torso/measure-waist-circ-decr": .5, "torso/measure-shoulder-dist-incr": .15, "neck/neck-scale-vert-incr": .5, "neck/neck-scale-horiz-decr": .3, "legs/l-upperleg-scale-vert-incr": .35, "legs/r-upperleg-scale-vert-incr": .35, "legs/l-lowerleg-scale-vert-incr": .4, "legs/r-lowerleg-scale-vert-incr": .4, "head/head-oval": .5, "head/head-diamond": .35, "head/head-fat-decr": .5, "cheek/l-cheek-bones-incr": .7, "cheek/r-cheek-bones-incr": .7, "cheek/l-cheek-volume-decr": .35, "cheek/r-cheek-volume-decr": .35, "chin/chin-width-decr": .55, "chin/chin-triangle": .35, "chin/chin-prominent-incr": .2, "chin/chin-height-decr": .2, "mouth/mouth-lowerlip-volume-incr": .7, "mouth/mouth-upperlip-volume-incr": .6, "mouth/mouth-cupidsbow-incr": .4, "mouth/mouth-scale-horiz-decr": .15, "nose/nose-scale-horiz-decr": .5, "nose/nose-point-width-decr": .4, "nose/nose-hump-decr": .3, "nose/nose-point-up": .2, **human.BOTH("eye-corner2-up", .45), **SOFT}, tall=1.76, head=.95, skin="#b9764e", hair="#1a1220",
                 only="walk_woman wait_woman lead led raise raised comfort grieve run jog idle air land glide slide cross hook upper body rise round wheel arc crescent heel scythe side sweep felled getup reel skid skidR burst front turn wing guard kneel dance",
                 acts="run=Sprint_Loop jog=Jog_Fwd_Loop idle=Idle_Loop air=Jump_Loop land=Jump_Land glide=NinjaJump_Idle_Loop slide=Slide_Loop kneel=Fixing_Kneeling dance=Dance_Loop cross hook upper body rise round wheel arc crescent heel scythe side sweep felled getup reel skid skidR burst front turn wing guard"),
    "moth": dict(moves="woman", mix={f"universal-female-young-{AVG}": 1, "caucasian-female-young": .7, "asian-female-young": .3, f"proportions/female-young-{AVG}-idealproportions": 1}, face={"head/head-oval": .9, "chin/chin-width-decr": .7, "nose/nose-scale-horiz-decr": .4}, tall=1.92, head=.98, skin="#e6dfe0", hair="#f6f1ea",
                 only="wait_woman walk_woman idle air lash swat hook spear crash arc felled reel getup guard spell sit", acts="idle=Spell_Simple_Idle_Loop air=Jump_Loop spell=Spell_Simple_Shoot sit=Sitting_Idle_Loop lash swat hook spear crash arc felled reel getup guard"),
}
INK, CREAM = "#1a1226", "#efe4d6"


def body(data, units, me):
    human.MACRO, human.FACE = me["mix"], {**me.get("face", {}), "breast/nipple-size-decr": 1, "breast/nipple-point-decr": 1}
    V, F, J, w, D, ids = human.load(data, units); b = ids("body"); k = me["tall"] / np.ptp(V[b, 2]); low = V[b, 2].min()
    neck = J["neck"].copy(); grow = lambda p: (lambda t: p + (p - neck) * t[..., None] * (me["head"] - 1))(ease((p[..., 2] - neck[2] - .02) / .05))  # noqa: E731
    put = lambda p: (lambda q: (q - [0, 0, low]) * k)(grow(np.array(p, float))); V = put(V0 := V); D = np.concatenate([put(V0 + D[n]) - V if n in D else V * 0 for n in K.SHAPES], 1); J = {n: put(p) for n, p in J.items()}  # noqa: E731
    W = np.zeros((len(V), len(B)))
    for n in w:
        s = n[-2:]; to = "Head" if n == "head" else n if n in B else ("grip" if n[-4:-2] == "01" else "bend") + s if n.startswith(("index", "middle", "ring", "pinky")) else "hand" + s if s in ("_l", "_r") else "pelvis"
        for i, x in w[n]: W[int(i), B.index(to)] += x
    W /= W.sum(1, keepdims=True) + 1e-9; m = -np.ones(len(V), int)
    def part(i, color):
        m[:] = -1; m[i] = np.arange(len(i)); q = [[m[a] for a in f] for f in F if all(m[a] >= 0 for a in f)]
        return Piece.make(V[i], np.array([t for f in q for t in ([f[:3]] if len(f) == 3 else [[f[0], f[1], f[2]], [f[0], f[2], f[3]]])]), W[i], color, None, D[i])
    return part(b, me["skin"]), J, [part(ids(f"helper-{s}-eye"), CREAM) for s in "lr"], [part(np.concatenate([ids(f"helper-{s}-eyelashes-{k}") for k in (1, 2)]), INK) for s in "lr"]


# ---------------------------------------------------------------- Vesper's face is the map: every body has the same points in the same order, so "where on the face" is asked of his face and answered on theirs
MAP_ = dict(np.load(HERE / "body-heroic.npz")); HIS = dict(zip([str(x) for x in MAP_["joints"]], MAP_["joint_at"] * .99)); HIM = K.warp(MAP_["body_v"].astype(float) * .99, HIS); EYE_Z, EAR = HIS["l-eye"][2], .0520
E, M, N = -112, -71.7, -107                                           # the heights of his eyes, mouth and nose in millimetres, as in face3.py


def path(d):
    """A drawn outline (M, L and Q, as in face3.py) as points."""
    out = []
    for c, n in re.findall(r"([MLQ])([^MLQZ]*)", d):
        n = [float(x) for x in re.findall(r"-?\d+\.?\d*", n)]
        for i in range(0, len(n), 4 if c == "Q" else 2):
            if c == "Q": p, a, b = np.array(out[-1]), np.array(n[i:i + 2]), np.array(n[i + 2:i + 4]); out += [p * (1 - t) ** 2 + a * 2 * t * (1 - t) + b * t * t for t in np.linspace(0, 1, 9)[1:]]
            else: out.append(np.array(n[i:i + 2]))
    return np.array(out)


def far(q, P, closed):
    """How far from a line; inside a closed one it is less than nothing."""
    A = P; C = np.roll(P, -1, 0) if closed else P[1:]; A = A if closed else P[:-1]; d = C - A; t = np.clip(((q[:, None] - A) * d).sum(2) / ((d * d).sum(1) + 1e-9), 0, 1); r = np.linalg.norm(q[:, None] - A - d * t[..., None], axis=2).min(1)
    if not closed: return r
    on = (A[:, 1] > q[:, 1:2]) != (C[:, 1] > q[:, 1:2]); x = A[:, 0] + (q[:, 1:2] - A[:, 1]) * d[:, 0] / np.where(np.abs(d[:, 1]) < 1e-9, 1e-9, d[:, 1]); return np.where((on & (q[:, :1] < x)).sum(1) % 2 == 1, -r, r)


def finer(q, field, size, near=.006):
    """Smaller triangles beside the line field = 0, or it shows as teeth. A shared edge is divided on both sides at once: otherwise a crack opens there as soon as the body bends, and the ink shows through it as black specks."""
    q = q.weld()
    for _ in range(4):
        d = field(q); t = d[q.f]; on = (np.abs(t).min(1) < near) | ((t.min(1) < 0) & (t.max(1) > 0)); e = np.sort(np.stack([q.f, np.roll(q.f, -1, 1)], 2), 2); n = len(q.a); key = e[..., 0] * n + e[..., 1]; long = np.linalg.norm(q.v[e[..., 0]] - q.v[e[..., 1]], axis=2) > size
        cut = np.unique(key[on[:, None] & long])
        if not len(cut): break
        a, b = cut // n, cut % n; new = (q.a[a] + q.a[b]) / 2; at = np.searchsorted(cut, key); at = np.where(cut[np.minimum(at, len(cut) - 1)] == key, at + n, -1); k = (at >= 0).sum(1); F = [q.f[k == 0]]; f, m = q.f, at
        w = k == 3; F += [np.stack(x, 1) for x in ((f[w, 0], m[w, 0], m[w, 2]), (m[w, 0], f[w, 1], m[w, 1]), (m[w, 2], m[w, 1], f[w, 2]), (m[w, 0], m[w, 1], m[w, 2]))]
        for i in range(3):
            p, u, v = f[:, i], f[:, (i + 1) % 3], f[:, (i + 2) % 3]; mu, mv, mw = m[:, i], m[:, (i + 1) % 3], m[:, (i + 2) % 3]
            w = (k == 1) & (mu >= 0); F += [np.stack(x, 1) for x in ((p[w], mu[w], v[w]), (mu[w], u[w], v[w]))]
            w = (k == 2) & (mv < 0); F += [np.stack(x, 1) for x in ((p[w], mu[w], mw[w]), (mu[w], u[w], v[w]), (mu[w], v[w], mw[w]))]
        q = Piece(np.concatenate([q.a, new]), np.concatenate(F))
    return q


def rim(q, deep, color, z0=None):
    """A turned edge, so cloth has thickness. Only where the cloth really ends: a painted line has two colours at the same place, and hem() took it for an edge, which printed every seam black."""
    _, i = np.unique(np.round(q.v, 5), axis=0, return_inverse=True); i = i.reshape(-1); e = np.concatenate([q.f[:, [0, 1]], q.f[:, [1, 2]], q.f[:, [2, 0]]]); key = np.sort(i[e], 1); _, at, c = np.unique(key, axis=0, return_index=True, return_counts=True); e = e[at[c == 1]]
    if z0 is not None: e = e[~(np.abs(q.v[e][:, :, 2] - z0) < 1e-4).all(1)]
    u, k = np.unique(e, return_inverse=True); k = k.reshape(-1, 2); a, b = q.a[u].copy(), q.a[u].copy(); b[:, :3] -= b[:, 3:6] * deep; m = len(u); p = Piece(np.concatenate([a, b]), np.concatenate([np.stack([k[:, 1], k[:, 0], k[:, 0] + m], 1), np.stack([k[:, 1], k[:, 0] + m, k[:, 1] + m], 1)])); p.a[:, 6:10] = rgb(color); return join(q, p)


class Body:
    def __init__(s, data, units, name):
        K.SHAPES[:] = [*UNITS, "his"]; s.me = WHO[name]; s.skin, s.J, s.eyes, s.lash = body(Path(data), Path(units), s.me); s.out = []; s.h = s.me["tall"]; s.top = s.skin.v[:, 2].max(); s.k = s.h / 1.176; s.skin.a[:, -3:] = HIM
        s.base = Piece(s.skin.a.copy(), s.skin.f); q = np.abs(HIM[:, 2] - EYE_Z - .03) < .004; s.f = np.abs(s.skin.v[q, 1]).max() / np.abs(HIM[q, 1]).max()     # how much larger this head is than his
    # where on the body a point is. down: 0 shoulder 1 elbow 2 wrist, or 0 hip 1 knee 2 ankle
    def share(s, p, *names): names += ("grip", "bend") if "hand" in names else (); return p.a[:, [10 + i for i, b in enumerate(B) if any(b.startswith(n) for n in names)]].sum(1)
    def down(s, p, side, *J3):
        a, b, c = (s.J[f"{side}-{n}"] for n in J3); t = ((p.v - a) @ (b - a)) / ((b - a) @ (b - a)); u = ((p.v - b) @ (c - b)) / ((c - b) @ (c - b)); return np.where(u > 0, 1 + u, np.minimum(t, 1))
    def onarm(s, p): return s.share(p, "upperarm", "lowerarm", "hand") > .5
    def arm(s, p): return np.where(s.onarm(p), np.where(p.v[:, 1] > 0, s.down(p, "l", "shoulder", "elbow", "hand"), s.down(p, "r", "shoulder", "elbow", "hand")), -1)
    def leg(s, p): return np.where(p.v[:, 1] > 0, s.down(p, "l", "upper-leg", "knee", "ankle"), s.down(p, "r", "upper-leg", "knee", "ankle"))
    def throat(s, p, up):
        """Over 0 above the neckline, which climbs behind: level all round, it leaves the nape bare."""
        return p.v[:, 2] - s.J["neck"][2] - up * s.k + .55 * (p.v[:, 0] - s.J["neck"][0]) * (p.v[:, 0] < s.J["neck"][0])
    def add(s, q): s.out.append(q); return q

    # ---- cloth
    def fabric(s, off, times=36):
        """The whole body under smooth cloth. Everything somebody wears is cut out of one of these, so two pieces meet without a gap and nothing of the scan shows through. No creases (the owner)."""
        q = Piece(s.base.a.copy(), s.base.f); on = (1 - np.clip(s.share(q, "hand") * 2, 0, 1)) * ease((s.J["neck"][2] + .06 * s.k - q.v[:, 2]) / (.05 * s.k)); v = relax(q.v, q.f, times, .6 * on); n = normals(v, q.f); d = ((q.v - v) * n).sum(1); d = relax(np.repeat(d[:, None], 3, 1), q.f, 24, .6)[:, 0]
        q.a[:, :3] = v + n * np.maximum(d, 0)[:, None]; q.a[:, 3:6] = normals(q.v, q.f); o = off(q) if callable(off) else np.full(len(v), float(off)); q.a[:, :3] += q.n * o[:, None]; q.a[:, 3:6] = normals(q.v, q.f); q.a[:, FACE0:] = 0; s.hollow = relax(np.repeat((((relax(q.v, q.f, 6) - q.v) * q.n).sum(1) > .0007)[:, None] * 1., 3, 1), q.f, 3)[:, 0] > .15; q.a[s.hollow, 9] = .97; return q      # no ink in a hollow, such as the armpit: it prints as a crease
    def line(s, q, field, half, color, near=.006):
        """A clean seam or edge: the cloth is made finer beside it first, or its triangles would show as teeth."""
        return finer(q, field, .009, near).paint(lambda p: np.abs(field(p)) - half, color).weld()
    def close(s, q, hem=.008, lining="#241a34", z0=None):
        """A turned edge all round, but not at z0, where the rest hangs on (fall)."""
        q = q.weld(); p = rim(q, hem, lining, z0); p.a[np.abs(p.v[:, 2] - (z0 or 9)) < .012, 9] = .97; s.out.append(p); return q
    def fall(s, q, z0, z1, flare, color, lining, wave=.012, folds=6, gap=None, band=None, off=.012, follow=.68, n=96, rows=16):
        """The rest of a coat, below z0: it begins exactly on the edge of the cloth above it, with the same shape, light and weight, and hangs from there. band: (how high, colour)."""
        up = q.a[(np.abs(q.v[:, 2] - z0) < 1e-5) & ~s.onarm(q)]; c = np.array([(up[:, 0].min() + up[:, 0].max()) / 2, 0]); an = np.arctan2(up[:, 1], up[:, 0] - c[0]); o = np.argsort(an); up, an = up[o], an[o]; t = np.linspace(0, 2 * math.pi, n, endpoint=False); D = np.stack([np.cos(t), np.sin(t)], 1)
        ring = np.stack([np.interp(t, an, x, period=2 * math.pi) for x in up.T], 1); h0 = np.interp(t, an, np.linalg.norm(up[:, :2] - c, axis=1), period=2 * math.pi); body_ = s.base.v[~s.onarm(s.base)]; knee, hip = s.J["l-knee"][2], s.J["l-upper-leg"][2]; R, Z, W, sup = [], [], [], h0
        for j in range(rows):
            u = j / (rows - 1); z = z0 + (z1 - z0) * u; r = body_[np.abs(body_[:, 2] - max(z, hip * .90)) < .015 * s.k]; h = ((r[:, :2] - c) @ D.T).max(0) + off; sup = np.maximum(sup, h) if j else h0; R.append(sup * (1 + flare * u ** 1.25) * (1 + wave * u ** 2 * np.cos(t * folds))); Z.append(z)
            side = np.clip(.5 + (.60 if follow < .8 else 1.1) * D[:, 1], 0, 1); th = follow * ease((hip + .03 - z) / (.35 * hip)); ca = .40 * ease((knee + .06 - z) / .22); w = np.zeros((n, len(B))); w[:, B.index("pelvis")] = 1 - th
            for sd, k_ in (("l", side), ("r", 1 - side)): w[:, B.index(f"thigh_{sd}")] = th * k_ * (1 - ca); w[:, B.index(f"calf_{sd}")] = th * k_ * ca
            k_ = float(ease(u * 3.2)); W.append(ring[:, 10:10 + len(B)] * (1 - k_) + w * k_)
        R = np.array(R)
        for _ in range(10): R[1:-1] = (R[:-2] + R[2:] + R[1:-1] * 2) / 4; R[1:] = (np.roll(R, 1, 1) + np.roll(R, -1, 1) + R * 2)[1:] / 4 if _ < 6 else R[1:]
        R = np.concatenate([R[:1] * .985, R]); Z = [z0 + .005, *Z]; W = [W[0], *W]; rows += 1       # one ring tucked in behind the cloth above
        P = np.concatenate([np.c_[c + D * R[j][:, None], np.full(n, Z[j])] for j in range(rows)]); F = [x for j in range(rows - 1) for i in range(n) for a, b, c_, d in [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + i, (j + 1) * n + (i + 1) % n)] for x in ((a, c_, b), (b, c_, d)) if gap is None or not gap(t[i] + math.pi / n)]
        p = Piece.make(P, np.array(F), np.concatenate(W), color); k_ = np.repeat(np.linspace(0, 1, rows), n)[:, None]; k_ = 1 - ease(k_ * 4); p.a[:, 3:6] = unit(p.n * (1 - k_) + np.tile(ring[:, 3:6], (rows, 1)) * k_); p.a[:, FACE0:] = 0; p.a[:3 * n, 9] = .97
        if band: p = p.paint(lambda x: x.v[:, 2] - z1 - band[0], band[1])
        inn = Piece(p.a.copy(), p.f[:, ::-1]); inn.a[:, :3] -= p.n * .005; inn.a[:, 3:6] *= -1; inn.a[:, 6:10] = rgb(lining); inn.a[:, 9] = .97; s.out += [p, inn]; return p
    def on(s, q, y, z, lift=0.):
        """The point of the cloth's front at (y, z), which way it faces, and what carries it."""
        d = np.hypot(q.v[:, 1] - y, q.v[:, 2] - z) + (q.n[:, 0] < .1) * 9; i = np.argsort(d)[:6]; k = 1 / (d[i] + 1e-4); k /= k.sum(); n = unit((q.n[i] * k[:, None]).sum(0)); return np.array([(q.v[i, 0] * k).sum(), y, z]) + n * lift, n, (q.a[i, 10:10 + len(B)] * k[:, None]).sum(0)
    def button(s, q, y, z, r, color, rim=INK):
        o, n, w = s.on(q, y, z, .0015)
        for p in (disc(o, n, r * 1.22, rim, "Head", k=18), disc(o, n, r, color, "Head", lift=.0012, dome=r * .45, k=18)): p.a[:, 10:10 + len(B)] = w; s.out.append(p)
    def shawl(s, color, band, lining, front=.25, back=.34, slope=.92, reach=.60, off=.024, pin=(.0, .135), fringe=.055):
        """A real shawl, not a cape: round the shoulders, to a point behind, closed on the chest with a pin, a woven border and a fringe that hangs. front, back: how far down from the neck the points reach. It leaves the waist free."""
        k, neck, nx = s.k, s.J["neck"][2], s.J["neck"][0]; deep = lambda p: front + (back - front) * ease((nx + .02 - p.v[:, 0]) / .10)  # noqa: E731
        low = lambda p: np.where(s.onarm(p), (s.arm(p) - reach) * .28, neck - deep(p) * k + slope * np.abs(p.v[:, 1]) - p.v[:, 2])  # noqa: E731
        def open_(p): d = (p.v[:, 2] - neck) / k + pin[1]; return np.where((p.v[:, 0] > nx) & ~s.onarm(p), (.50 * np.maximum(d, 0) + .62 * np.maximum(-d, 0) - .007) * k - np.abs(p.v[:, 1]), -1)      # over the chest it parts above the pin and below it. Closed all the way down it is a poncho
        hem = lambda p: np.maximum(low(p), open_(p)); edge = lambda p: np.maximum(hem(p), s.throat(p, .016))  # noqa: E731
        for i, p in enumerate(s.out): s.out[i] = Piece(p.a, p.f[~(edge(p) < -.030)[p.f].all(1)]).tidy() if len(p.f) and (edge(p) < -.030).any() else p      # nothing is kept under it: a jacket that bends otherwise pokes through as soon as an arm goes up
        whole = s.fabric(off, 90); w = whole.a[:, 10:10 + len(B)]; w = np.concatenate([relax(np.pad(w[:, i:i + 3], ((0, 0), (0, 3 - w[:, i:i + 3].shape[1]))), whole.f, 60, .6)[:, :w[:, i:i + 3].shape[1]] for i in range(0, len(B), 3)], 1); soft = w / w.sum(1, keepdims=True)
        q = finer(whole, edge, .012).cut(edge)[0]; near = np.concatenate([((whole.v[None] - c[:, None]) ** 2).sum(2).argmin(1) for c in np.array_split(q.v, 60)]); q.a[:, 10:10 + len(B)] = soft[near]      # cloth over a shoulder follows the arm softly. With the arm's own weights it folds sharply at the armpit
        q = Piece(q.a, q.f); q.a[:, 6:9] = rgb(color)[:3]
        q = s.line(q, lambda p: hem(p) + .017, .0055, band, near=.004)
        q = s.close(q, .008, lining); s.button(q, pin[0], neck - pin[1] * k, .015, band, lining)
        e = np.sort(np.concatenate([q.f[:, [0, 1]], q.f[:, [1, 2]], q.f[:, [2, 0]]]), 1); e, n = np.unique(e, axis=0, return_counts=True); e = e[n == 1]; at = q.a[e].mean(1); at = at[np.abs(low(Piece(at, q.f[:0]))) < .004]; last = []
        for x in at[np.argsort(at[:, 1])]:                                 # the fringe: one thread every centimetre and a half, along the lower edge only
            if last and min(np.linalg.norm(x[:3] - y) for y in last[-40:]) < .0125 * k: continue
            last.append(x[:3].copy()); o = x[:3] + x[3:6] * .002; t = tube([o + [0, 0, .006], o + x[3:6] * .004 - [0, 0, fringe * .5 * k], o + x[3:6] * .002 - [0, 0, fringe * k]], [(.0034, .0034), (.0046, .0040), (.0026, .0026)], "spine_03", color, n=4)
            t.a[:, 10:10 + len(B)] = x[10:10 + len(B)]; t.a[:, 9] = .97; t.a[t.v[:, 2] > o[2] - .012 * k, 6:9] = rgb(band)[:3]; s.out.append(t)
        return q
    def collar(s, prof, a0, color, lining, edge=None, dip=.012):
        """A collar all round the neck, open in front: prof = (how far out, how high) from the shoulder up, and over if it is folded."""
        nk = s.J["neck"]; v = s.base.v; r_ = v[(np.abs(v[:, 2] - nk[2] - .035 * s.k) < .008) & ~s.onarm(s.base)]; c = np.array([(r_[:, 0].min() + r_[:, 0].max()) / 2, 0]); rx, ry = np.ptp(r_[:, 0]) / 2, np.ptp(r_[:, 1]) / 2; low = v[(np.abs(v[:, 2] - nk[2] + .0 * s.k) < .008) & (np.abs(v[:, 1]) < ry * 1.1)]; lean = (c[0] - (low[:, 0].min() + low[:, 0].max()) / 2) * .5
        t = np.radians(np.linspace(a0, 360 - a0, 61)); m = len(t); R = []; prof = np.array(prof); P2 = np.array([[np.interp(x, np.arange(len(prof)), prof[:, i]) for i in (0, 1)] for x in np.linspace(0, len(prof) - 1, 13)]); rows = len(P2); g = np.gradient(P2, axis=0); g = g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)
        for sd in (0, 1):
            for (r, z), (gr, gz) in zip(P2, g):
                r2, z2 = r * 1.0 - gz * .0045 * sd, z * s.k + gr * .0045 * sd
                for a in t: R.append([c[0] - lean * (1 - z / .035) + math.cos(a) * (rx + r2 * s.k), math.sin(a) * (ry + r2 * s.k), nk[2] + z2 - dip * s.k * math.cos(a) * (1.2 if math.cos(a) > 0 else .6)])
        k_ = rows * m; F = [x if sd == 0 else x[::-1] for sd in (0, 1) for j in range(rows - 1) for i in range(m - 1) for b in [sd * k_ + j * m + i] for x in ((b, b + 1, b + m), (b + 1, b + m + 1, b + m))]; e = (rows - 1) * m
        F += [x for i in range(m - 1) for x in ((e + i, e + i + 1, e + k_ + i), (e + i + 1, e + k_ + i + 1, e + k_ + i))] + [x[::-1] if fl else x for i, fl in ((0, 0), (m - 1, 1)) for j in range(rows - 1) for x in ((j * m + i, (j + 1) * m + i, k_ + j * m + i), ((j + 1) * m + i, k_ + (j + 1) * m + i, k_ + j * m + i))]
        W = np.zeros((len(R), len(B))); W[:, B.index("neck_01")] = .45; W[:, B.index("spine_03")] = .55; p = Piece.make(np.array(R), np.array(F), W, color); p.a[k_:, 6:10] = rgb(lining); p.a[k_:, 9] = .97; p.a[[x for sd in (0, 1) for j in range(rows) for i in (*range(5), *range(m - 5, m)) for x in [sd * k_ + j * m + i]], 9] = .97; s.out.append(p)
        if edge: path_ = [e + i for i in range(m)]; q = tube([R[i] for i in path_], [(.0028, .0028)] * m, "Head", edge, n=6); q.a[:, 10:10 + len(B)] = W[0]; s.out.append(q)
    def shoes(s, color, top, sole="#1b1428", loose=0., band=None):
        """Vesper's boots, on anybody: the toes are smoothed away and a flat sole goes round what is left. top: how high they reach (1 knee, 2 ankle)."""
        k = s.k
        for sd, sg in (("l", 1), ("r", -1)):
            q = Piece(s.base.a.copy(), s.base.f); ft = q.cut(lambda p: np.where((p.v[:, 1] * sg > 0) & ~s.onarm(p) & (p.v[:, 2] < s.J["l-knee"][2] + .03), (top - s.leg(p)) * .3 - .02, 1))[0]; front_ = ease((ft.v[:, 0] - s.J[f"{sd}-ankle"][0] - .035 * k) / (.035 * k)); Q = relax(ft.v, ft.f, 260, .6 * front_); n_ = normals(Q, ft.f); d_ = relax(np.repeat((((ft.v - Q) * n_).sum(1) * front_)[:, None], 3, 1), ft.f, 140, .6)[:, :1]; Q = relax(Q + n_ * np.maximum(d_, 0), ft.f, 22, .5 * ease((.10 * k - ft.v[:, 2]) / (.05 * k)) * (1 - front_ * .8) + .06); Q[:, 2] = np.maximum(Q[:, 2], .012 * k); ft.a[:, :3] = Q; n = normals(Q, ft.f); c_ = s.J[f"{sd}-ankle"]; toe = ease((Q[:, 0] - c_[0] - .05 * k) / (.05 * k))
            ft.a[:, :3] += n * (k * (.0065 + .0085 * toe) + loose * ease((Q[:, 2] - .07 * k) / (.05 * k)))[:, None]; ft.a[:, 2] = np.maximum(ft.a[:, 2], .014 * k); ft.a[:, 3:6] = normals(ft.v, ft.f); ft.a[:, 6:10] = rgb(color); ft.a[((relax(ft.v, ft.f, 6) - ft.v) * ft.n).sum(1) > .0003, 9] = .97; ft.a[:, FACE0:] = 0
            a, b_ = ft.tidy().cut(lambda p: np.abs(top - s.leg(p)) - .12); ft = join(a.finer() if len(a.f) else a, b_).cut(lambda p: (top - s.leg(p)) * .3)[0]
            if band: ft = ft.paint(lambda p: (s.leg(p) - top) * .3 - band[0], band[1])
            ft = ft.cut(lambda p: .020 * k - p.v[:, 2])[0]; s.out.append(rim(ft.weld(), .008, color)); low_ = ft.v[ft.v[:, 2] < .045 * k][:, :2]; c = low_.mean(0); a = np.linspace(0, 2 * math.pi, 48, endpoint=False); D = np.stack([np.cos(a), np.sin(a)], 1); sup = (low_ @ D.T).max(0); H = np.array([np.linalg.solve(np.stack([D[i], D[(i + 1) % 48]]), [sup[i], sup[(i + 1) % 48]]) for i in range(48)]); H = (H + np.roll(H, 1, 0) + np.roll(H, -1, 0)) / 3
            lv = [(0, .985), (.010, 1.02), (.019, 1.02), (.030, .965)]; R = np.array([[*(c + (h - c) * w), z * k] for z, w in lv for h in H] + [[*c, 0], [*c, .032 * k]]); m = 48; F = [x for j in range(3) for i in range(m) for x in ((j * m + i, j * m + (i + 1) % m, (j + 1) * m + i), (j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i))] + [(4 * m, (i + 1) % m, i) for i in range(m)] + [(4 * m + 1, 3 * m + i, 3 * m + (i + 1) % m) for i in range(m)]
            w = np.zeros((len(R), len(B))); t = ease((R[:, 0] - s.J[f"{sd}-foot-1"][0] + .02) / .04); w[:, B.index(f"ball_{sd}")] = t; w[:, B.index(f"foot_{sd}")] = 1 - t; s.out.append(Piece.make(R, np.array(F), w, sole))

    # ---- the head. his: where the point would be on Vesper's face
    def his(s, p): return p.a[:, -3:]
    def skin_his(s, p): return s.his(p)[:, 2]
    def drawn(s, q): h = s.his(q); return np.stack([h[:, 1] * 1000 / .99, (-(h[:, 2] - 1) * 1000 - 10) / .99], 1)
    def draw(s, d, color, half=None, both=True, near=5):
        """Paint an outline (or, with half, a line that thick) from the drawing of the face straight on the skin: it lies where it should and moves with every mood."""
        P = path(d) if isinstance(d, str) else d
        for sg in (1, -1) if both else (1,):
            def fld(p): h = s.his(p); q = s.drawn(p) * [sg, 1]; r = np.full(len(q), 30.); o = np.where((h[:, 0] > .056) & (s.share(p, "Head") > .4) & (q[:, 0] > P[:, 0].min() - 12) & (q[:, 0] < P[:, 0].max() + 12) & (np.abs(q[:, 1] - P[:, 1].mean()) < 30))[0]; r[o] = far(q[o], P, half is None) - (half or 0) if len(o) else 0; return r / 1000  # noqa: E731
            s.skin = finer(s.skin, fld, .0034 * s.f, near / 4000).paint(fld, color).weld()
    def glow(s, y, z, wy, wz, color, much):
        """A soft patch of another colour: a warm cheek, light on the nose."""
        q = s.drawn(s.skin); h = s.his(s.skin); t = much * np.exp(-((np.abs(q[:, 0]) - y) / wy) ** 2 - ((q[:, 1] - z) / wz) ** 2) * ease((h[:, 0] - .05) / .02) * (s.share(s.skin, "Head") > .4); s.skin.a[:, 6:9] = s.skin.a[:, 6:9] * (1 - t[:, None]) + rgb(color)[:3] * t[:, None]
    def face(s, brow, lip, big=1.24, thick=1., arch=0., tilt=0., short=0., full=1., lid=None):
        """Eyes, brows and mouth, drawn as Vesper's are, so they live in the same picture. thick, arch, tilt, short: the brow. full: the lips."""
        k = s.f * 1.0; e = s.eyes[0].v.mean(0); r0 = np.linalg.norm(s.eyes[0].v - e, axis=1).max(); q = .92 if s.h < 1.4 else s.h / 1.7
        for sd in (1, -1):                                                              # the lids open first, then the eye goes in
            c = e * [1, sd, 1]
            for p in (s.skin, *s.lash):
                def wide(v): d = v - c; t = ease(1 - np.linalg.norm(d * [.55, 1, 1.05], axis=1) / (.034 * q))[:, None] * (v[:, :1] > e[0] - .02); return v + d * t * (big - 1) * [.55, 1, 1.12]
                v = wide(p.v)
                for j in range(len(UNITS)): i = slice(FACE0 + 3 * j, FACE0 + 3 * j + 3); p.a[:, i] = wide(p.v + p.a[:, i]) - v        # the lids have to close over the larger eye too
                p.a[:, :3] = v
            m_ = c - [r0 * big * .97 - r0 * 1.10, 0, 0]; b_ = "L_Eye" if sd > 0 else "R_Eye"; s.J[b_] = m_; s.out.append(eye(m_, r0 * big * .97, sd, b_))
        h = HIM; near = np.clip(1.7 - np.linalg.norm((h - [.112, 0, EYE_Z - .034]) / [.018, .015, .008], axis=1), 0, 1); s.skin.a[:, :3] = relax(s.skin.v, s.skin.f, 14, .5 * near)      # nostrils are holes: from afar they print as a black bar
        own = normals(s.skin.v, s.skin.f); c = np.array([s.J["head"][0] - .004 * k, 0, e[2] - .012 * k]); ball = unit((s.skin.v - c) * [1 / .080 ** 2, 1 / .066 ** 2, 1 / .100 ** 2]); nose = np.clip(1 - np.hypot(h[:, 1] / .016, (h[:, 2] - EYE_Z + .028) / .024), 0, 1); t = (.80 - .30 * nose) * ease((h[:, 2] - EYE_Z + .088) / .022) * ease((h[:, 0] - .032) / .03) * (s.share(s.skin, "Head") > .4); s.skin.a[:, 3:6] = unit(ball * t[:, None] + own * (1 - t[:, None]))   # one calm light over the whole face, as on his
        for l in s.lash: l = l.cut(lambda p: e[2] + .0035 * q - p.v[:, 2])[0]; l.push(.0006); l.f = np.concatenate([l.f, l.f[:, ::-1]]); l.a[:, 9] = .97; s.out.append(l)      # the upper ones only: a drawn eye has a line over it
        sk = np.array([int(s.me["skin"][i:i + 2], 16) for i in (1, 3, 5)]); mix = lambda o, t: "#%02x%02x%02x" % tuple(int(x) for x in np.clip(sk * (1 - t) + np.array(o) * t, 0, 255))  # noqa: E731
        s.glow(34, E + 19, 11, 8, mix((214, 84, 70), .55), .55); s.glow(0, N + 2, 3.2, 14, mix((255, 226, 190), .5), .55); s.glow(0, N + 14, 4, 3.5, mix((255, 226, 200), .6), .6)
        dark = mix((60, 18, 40), .62); z = lambda x: tilt * (x - 26) / 16 - arch * (1 - ((x - 30) / 18) ** 2); x1 = 42.5 - short; T = 6.4 * thick; Y = E - 21.6; top = np.array([[x, Y + z(x) - T * f] for x, f in zip(np.linspace(11.5 + short * .4, x1, 9), (.72, .95, 1, .98, .90, .78, .62, .42, .10))]); low = np.array([[x, Y + z(x) + 1.0 * f] for x, f in zip(np.linspace(11 + short * .4, x1, 9), (.6, .4, .1, -.3, -.7, -1.0, -1.0, -.8, .0))])
        s.draw(np.concatenate([top, low[::-1]]), brow)
        s.draw(f"M12 {E-12.5}Q25 {E-20.5} 41 {E-10.5}L40 {E-9.2}Q25 {E-18.3} 12.6 {E-11.2}Z", dark, near=3)                                     # the fold of the lid
        s.draw(f"M10 {N+20.6}Q7.4 {N+23.2} 3.8 {N+22.2}", dark, .6, near=3)                                                                    # under the nose, two small strokes
        w = 15.5; u = 4.6 * full; l = 8.6 * full; s.draw(f"M{-w} {M-.6}Q-6 {M-u-.6} -2 {M-u*.92}Q0 {M-u*.74} 2 {M-u*.92}Q6 {M-u-.6} {w} {M-.6}Q0 {M+2.6} {-w} {M-.6}Z", mix(lip[0], .75), both=False); s.draw(f"M-14 {M+.2}Q0 {M+3} 14 {M+.2}Q8 {M+l} 0 {M+l+.2}Q-8 {M+l} -14 {M+.2}Z", mix(lip[1], .7), both=False)
        s.draw(f"M-19 {M-2.6}Q-16 {M-.2} -9 {M+.8}Q0 {M+2} 9 {M+.8}Q16 {M-.2} 19 {M-2.6}", "#3a1520", .65, both=False, near=3)                      # one line for the mouth, both corners up
        s.skin.a[(s.his(s.skin)[:, 0] > .062) & (s.share(s.skin, "Head") > .4) & (s.his(s.skin)[:, 2] < EYE_Z + .045), 9] = .97        # no ink inside a face (folkMaterial): it is drawn already
    def layer(s, field, off, color, soft=.006, lumps=0., size=60, smooth=.5):
        """Hair or a beard that lies close: a layer lifted off the skin itself, thin at its edge, so it moves with every mood."""
        q = finer(s.skin, field, .006, .003).cut(field)[0]; h = s.his(q); d = ease(-field(q) / soft); n = q.n.copy(); q.a[:, :3] += n * (.0012 * s.f + (off(q) if callable(off) else off) * d)[:, None]; q = q.weld(); q.a[:, 3:6] = unit(normals(q.v, q.f) * (1 - smooth) + q.n * smooth); q.a[:, 6:9] = rgb(color)[:3]; return s.add(q)
    def hairline(s, p, high=0., side=0.):
        """Vesper's own hairline, over 0 below it. Ears stay free."""
        h = s.his(p); x = h[:, 0]; hx = HIS["head"][0]; z = EYE_Z + .036 + high - np.clip(x - .045, -1, 0) * .15 - .030 * ease((hx + .018 - x) / .05) - .055 * ease((hx - .032 - x) / .03) - side * ease((np.abs(h[:, 1]) - .034) / .008) * ease((.070 - x) / .012); return np.maximum(np.maximum(np.abs(h[:, 1]) - EAR, z - h[:, 2]), (.35 - s.share(p, "Head")) * .1)
    def bearded(s, p, low=0., cheek=0.):
        """Vesper's beard, clear lips and all: under 0 = bearded. low: how much further down it goes, cheek: how much higher up."""
        h = s.his(p); x, y, z = h[:, 0], np.abs(h[:, 1]), h[:, 2] - EYE_Z; c = np.interp(x, [.036, .047, .053, .066, .082, .100], [.030, .016, -.030, -.044, -.050, -.053]) + cheek * ease((x - .045) / .01); lip = -.0378 - .0060 * (y / .026) ** 2; top = np.maximum(c, np.where(y < .030, lip - np.clip(y - .025, 0, 1) * 2.4, -1)); lo = -.087 - low + np.clip(.090 - x, 0, 1) * .62
        mouth = .0102 * (1 - np.hypot(y / .0215, (z + .0502) / .0088)); patch = np.where(z < -.0575, .0050 - y, -1) * .6; return np.maximum(np.maximum(np.maximum(z - top, lo - z), np.minimum(mouth, -patch)), np.maximum(y - EAR, (.4 - s.share(p, "Head")) * .1))
    def curls(s, at, r, n, size, color, keep=None, seed=2):
        """Tight curls round a middle: many small soft balls that share one light, so it is one head of hair and its outline is alive."""
        g = np.random.default_rng(seed); at, r = np.array(at, float), np.array(r, float); m, k = 7, 9; out = []; base = np.array([[math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)] for a in np.linspace(0, math.pi, m) for b in np.linspace(0, 2 * math.pi, k, endpoint=False)]); F = np.array([t for j in range(m - 1) for i in range(k) for a, b in [(j * k + i, j * k + (i + 1) % k)] for t in ((a, a + k, b), (b, a + k, b + k))])
        for i in range(n):
            z = 1 - 2 * (i + .5) / n; a = i * 2.39996; d = unit(np.array([math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z]) + g.normal(0, .05, 3)); o = at + d * r * (1 + g.uniform(-.05, .05))
            if keep is not None and not keep(o): continue
            q = size * g.uniform(.85, 1.2); p = Piece.make(o + base * q, F, "Head", color, unit(base * .55 + d * .75)); out.append(p)
        for p in out: s.out.append(p)
        i, j = np.meshgrid(np.arange(17), np.arange(28)); t, f = (i / 16 * math.pi).ravel(), (j / 28 * 2 * math.pi).ravel(); d = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], 1); g_ = lambda a, b: (b % 28) * 17 + a  # noqa: E731
        s.out.append(Piece.make(at + d * r, np.array([x for a in range(16) for b in range(28) for x in ((g_(a, b), g_(a + 1, b), g_(a, b + 1)), (g_(a, b + 1), g_(a + 1, b), g_(a + 1, b + 1)))]), "Head", color))
    def hair_back(s, part, color, side=1):
        """Long hair swept back from a parting: many locks that run over the head to one place behind it, where the braid is tied (tie: from the head bone), and two loose ones beside the face. part: how far to one side the parting is."""
        v = s.base.v[(s.share(s.base, "Head") > .6) & (np.abs(HIM[:, 1]) < EAR + .002)]; c = np.array([s.J["head"][0] - .004, 0, s.J["l-eye"][2] + .022 * s.f]); u_ = unit(v - c); l_ = np.linalg.norm(v - c, axis=1); e = s.J["l-eye"]; f = s.f
        def on(d, off): d = unit(np.array(d, float)); w = np.exp((u_ @ d - 1) * 260); return c + d * ((w * l_).sum() / w.sum() + off)
        def arc(a, b, t): a, b = unit(np.array(a, float)), unit(np.array(b, float)); g = math.acos(np.clip(a @ b, -1, 1)); return (a * math.sin((1 - t) * g) + b * math.sin(t * g)) / math.sin(g)
        tie = unit(np.array([-.80, 0, .52])); s.layer(lambda p: s.hairline(p, .012 - .010 * np.clip(np.abs(s.his(p)[:, 1]) / .03, 0, 1) ** 2 - .007 * np.exp(-(s.his(p)[:, 1] / .006) ** 2), .026), .010, color); r = np.random.default_rng(5); n = 34
        for i in range(n):
            t = (i + .5) / n * 2 - 1; an = t * 1.86; y0 = side * part * .34; high = .56 + .20 * math.cos(an * .9) if abs(an) < 1.35 else .62 - .52 * (abs(an) - 1.35) / .5      # along the hairline, from one ear over the forehead to the other
            a = np.array([math.cos(an), math.sin(an), high]); m = np.array([-.05, y0 * .5 + math.sin(an) * .80, .95 if abs(an) < 1.2 else .62]); P = []
            for q in np.linspace(0, 1, 9): d = unit(arc(a, m, q) * (1 - q) + arc(m, tie, q) * q); P.append(on(d, f * (.006 + .017 * math.sin(math.pi * min(1, q * 1.05)) ** .7 + r.uniform(-.0012, .0012))))
            w = f * (.0125 + r.uniform(-.001, .0016)); s.out.append(tube(P, [(w * x, w * .62 * x) for x in (.45, .85, 1, 1.05, 1.05, 1, .9, .75, .55)], "Head", color, n=8, sub=2, flat=unit(P[4] - c)))
        s.tie = on(tie, .010); s.ball(s.tie, (.030 * f, .031 * f, .030 * f), color); print("TIE from the head bone: back %.3f up %.3f" % (s.J["head"][0] - s.tie[0], s.tie[2] - s.J["head"][2]), flush=True)
        for sg, long, w in ((side, 1.0, 1.0), (-side, .82, .85), (side, .66, .6)):
            g_ = .010 if long < .7 else 0; P = [on([.62 - g_ * 4, sg * .60, h], off) if h > -.55 else None for h, off in ((.86, .012), (.52, .016), (.16, .011), (-.20, .010))]; lo = P[-1]      # they lie along the temple and the cheek, and only the tips stand off
            P += [lo + [.004 * f - g_, sg * .002 * f, -.030 * f * long], lo + [.012 * f - g_, sg * -.004 * f, -.062 * f * long], lo + [.024 * f - g_, sg * -.003 * f, -.088 * f * long]]
            s.out.append(tube(P, [(w * f * a_, w * f * a_ * .5) for a_ in (.0040, .0078, .0080, .0070, .0056, .0036, .0005)], "Head", color, n=8, sub=4, flat=(0, sg, 0)))
    def ball(s, at, r, color, bone="Head"):
        i, j = np.meshgrid(np.arange(9), np.arange(14)); t, f = (i / 8 * math.pi).ravel(), (j / 14 * 2 * math.pi).ravel(); d = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], 1); g = lambda a, b: (b % 14) * 9 + a  # noqa: E731
        s.out.append(Piece.make(np.array(at) + d * np.array(r), np.array([x for a in range(8) for b in range(14) for x in ((g(a, b), g(a + 1, b), g(a, b + 1)), (g(a, b + 1), g(a + 1, b), g(a + 1, b + 1)))]), bone, color))
    def hood(s, color, lining):
        """A hood that lies on the shoulders."""
        n, k = s.J["neck"], s.k; t = np.linspace(.42, 2 * math.pi - .42, 29); u = np.sin(math.pi * np.linspace(0, 1, 29))
        s.out.append(tube([[n[0] - .012 * k + (.052 + .012 * x) * k * math.cos(a), .062 * k * math.sin(a), n[2] + (.006 + .012 * x) * k] for a, x in zip(t, u)], [((.011 + .024 * x) * k, (.009 + .014 * x) * k) for x in u], "spine_03", color, n=14, sub=2))
    def cap(s, color, brim):
        """A flat cap: the crown leans forward over a short brim."""
        k = s.f; e = s.J["l-eye"]; hx = s.J["head"][0]; f = lambda p: np.maximum(EYE_Z + .043 - .14 * (.10 - s.his(p)[:, 0]) - s.his(p)[:, 2], (.35 - s.share(p, "Head")) * .1)  # noqa: E731
        q = Piece(s.base.a.copy(), s.base.f).cut(f)[0].finer(); d = -f(q); q.a[:, :3] += q.n * (.010 + .012 * ease(d / .02))[:, None] * k; q.a[:, :3] = relax(q.v, q.f, 14, .5 * ease(d / .02)); zb = e[2] + .052 * k; up = np.maximum(q.v[:, 2] - zb, 0); q.a[:, 0] += up * .14; q.a[:, 2] -= up * .26; q.a[:, 3:6] = normals(q.v, q.f); q.a[:, 6:9] = rgb(color)[:3]; q.a[:, FACE0:] = 0; q = q.weld(); s.out.append(q.hem(.006, brim)); lo = q.v
        a = np.linspace(-1.12, 1.12, 21); rim = []
        for x in a: w = np.array([math.cos(x), math.sin(x)]); v = lo[(lo[:, 2] < e[2] + .050 * k) & (lo[:, 0] > hx)]; rim.append(((v[:, :2] - [hx, 0]) @ w).max())
        P = [[hx + (r - .006 + .030 * k * u * math.cos(x) ** .5) * math.cos(x), (r - .006 + .010 * k * u) * math.sin(x), e[2] + (.047 - .010 * u - .010 * math.sin(x) ** 2) * k + dz] for dz in (0, -.006) for u in (0, .5, 1) for x, r in zip(a, rim)]; m = 21
        F = [t if o == 0 else t[::-1] for o in (0, 3 * m) for j in (0, 1) for i in range(m - 1) for b in [o + j * m + i] for t in ((b, b + m, b + 1), (b + 1, b + m, b + m + 1))] + [t for i in range(m - 1) for t in ((2 * m + i, 5 * m + i, 2 * m + i + 1), (2 * m + i + 1, 5 * m + i, 5 * m + i + 1))]; s.out.append(Piece.make(np.array(P), np.array(F), "Head", brim))
    def trousers(s, color, off, more, top, to=1.95):
        q = s.fabric(lambda p: off + more * ease((s.leg(p) - .9) / 1.0), 40).cut(lambda p: np.where(s.onarm(p), 1, np.maximum((s.leg(p) - to) * .4, p.v[:, 2] - top)))[0]; q.a[:, 6:9] = rgb(color)[:3]; s.close(q, .010, "#241c3c")
    def lobes(s): return [v[np.argsort(v[:, 2])[:10]].mean(0) for sg in (1, -1) for h in [HIM] for v in [s.base.v[(np.abs(h[:, 1]) > EAR) & (h[:, 1] * sg > 0) & (h[:, 2] > EYE_Z - .05) & (h[:, 2] < EYE_Z + .03)]]]
    def done(s, hide):
        """The skin under the clothes goes: nothing can push through what is not there."""
        s.skin.a[s.share(s.skin, "grip", "bend") > .4, 9] = .97; s.out.append(s.skin.cut(hide)[1]); q = [p.weld() for p in s.out]; print("POINTS", s.me["tall"], sorted([(len(p.a), i) for i, p in enumerate(q)])[::-1][:12], "of", sum(len(p.a) for p in q), len(q), flush=True); q = join(*q).weld().tidy(); q.a = q.a[:, :-3]; K.SHAPES[:] = list(UNITS); return q


def woman(b):   # a long teal coat, cut close above and wide below, and her own hair
    J, k = b.J, b.k; waist = J["spine-3"][2] - .01; neck = J["neck"][2]; b.face("#1d1626", ((120, 34, 56), (170, 62, 72)), thick=.78, arch=2.2, tilt=-.8, full=1.22); C, D, L = "#2c7f88", "#1d4f63", "#efe0cf"
    q = b.fabric(lambda p: .010 + .006 * ease((b.arm(p) - 1.2) / .7), 40); z0 = waist - .012; q.a[:, 6:9] = rgb(C)[:3]
    q = b.line(q, lambda p: np.where(b.onarm(p), (b.arm(p) - 1.60) * .24, 1), .0035, L); q = b.line(q, lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0) & (p.v[:, 2] > z0 - .01), p.v[:, 1] - .030 * k, 1), .0016, D)
    top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.86) * .24, np.maximum(z0 - p.v[:, 2], b.throat(p, .020))))[0]; keep = Piece(top.a.copy(), top.f); b.close(top, .008, L, z0); b.fall(keep, z0, .27, .46, C, D, folds=7, wave=.022, band=(.016, L))
    belt = q.cut(lambda p: np.where(b.onarm(p), 1, np.abs(p.v[:, 2] - waist - .006) - .017))[0].push(.004); belt.a[:, 6:9] = rgb("#241c3c")[:3]; b.close(belt, .006, "#241c3c"); o, n, w = b.on(belt, .030 * k, waist + .006, .002)
    for p in (disc(o, n, .021, L, "Head", dome=.003), disc(o, n, .014, "#241c3c", "Head", lift=.0032, dome=.001)): p.a[:, 10:10 + len(B)] = w; b.out.append(p)
    for i in range(4): b.button(top, .048 * k, neck - .075 - i * .062, .0085, L, D)
    b.collar([(.006, -.016), (.004, .004), (.007, .024), (.014, .036)], 24, C, L, L)
    b.layer(lambda p: b.hairline(p, .004), .012, b.me["hair"]); c = np.array([J["head"][0] - .030, 0, b.top - .022]); e = J["l-eye"]
    b.curls(c, (.122, .132, .108), 230, .0215, b.me["hair"], lambda o: not (o[0] > e[0] - .020 and o[2] < e[2] + .078) and not (abs(o[1]) < .06 and o[2] < e[2] - .05))
    for l, sg in zip(b.lobes(), (1, -1)): b.ball(l + [.002, sg * .004, -.010], (.0065, .0065, .0065), L)
    b.shoes("#3a2a4a", 1.05); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.75) * .1, b.throat(p, .004)))


def child(b):   # a raincoat a size too large, with the hood down, and boots
    J, k = b.J, b.k; neck = J["neck"][2]; hip = J["l-upper-leg"][2]; e = J["l-eye"]; b.face("#2a1a24", ((190, 84, 84), (214, 112, 104)), big=1.30, thick=.62, arch=1.2, tilt=1.0, short=5, full=.95); C, D, L = "#79a9d6", "#4d78ae", "#f0e6d8"
    q = b.fabric(lambda p: .016 + .010 * ease((b.arm(p) - .9) / .9), 44); z0 = J["spine-2"][2] + .03; q.a[:, 6:9] = rgb(C)[:3]
    t = b.fabric(.006, 30).cut(lambda p: np.where(b.onarm(p), 1, np.maximum(p.v[:, 2] - hip - .04, b.leg(p) - 1.8)))[0]; t.a[:, 6:9] = rgb("#453a66")[:3]; b.out.append(t)
    q = b.line(q, lambda p: np.where(b.onarm(p), (b.arm(p) - 1.72) * .2, 1), .0028, L); q = b.line(q, lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0), p.v[:, 1], 1), .0014, D); top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.92) * .2, np.maximum(z0 - p.v[:, 2], b.throat(p, .018))))[0]; keep = Piece(top.a.copy(), top.f); b.close(top, .008, L, z0)
    sk = b.fall(keep, z0, J["l-knee"][2] + .085, .30, C, L, folds=6, wave=.018, band=(.012, L)); sk = sk.paint(lambda p: np.where(p.v[:, 0] > 0, np.abs(p.v[:, 1]) - .0014, 1), D); b.out[-2] = sk
    al = join(top, sk)
    for i in range(4): b.button(al, .015, neck - .055 - i * .066, .0085, L, D)
    b.hood(C, L)
    b.layer(lambda p: np.minimum(b.hairline(p, -.006, .030), np.maximum(np.maximum(EYE_Z + .022 + .005 * np.abs(np.sin(b.his(p)[:, 1] * 105 + .7)) - b.his(p)[:, 2], .055 - b.his(p)[:, 0]), .4 - b.share(p, "Head"))), .011, b.me["hair"])
    for sg in (1, -1): b.curls([J["head"][0] - .022, sg * .080, b.top - .012], (.026, .026, .026), 46, .0105, b.me["hair"], seed=4 + sg); b.ball([J["head"][0] - .020, sg * .058, b.top - .026], (.013, .010, .013), "#e79a86")
    b.shoes("#6b5596", 1.30, "#2a2144", .006, (.010, L)); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.82) * .1, b.throat(p, .003)))


def elder(b):   # a knitted cardigan, a shirt buttoned to the top, a flat cap
    J, k = b.J, b.k; neck = J["neck"][2]; e = J["l-eye"]; hip = J["l-upper-leg"][2]; b.face("#e6dfe4", ((150, 80, 76), (176, 104, 94)), big=1.24, thick=1.25, tilt=.2, full=.8)
    for d in (f"M13 {N+17}Q21 {N+24} 23.5 {M+2}", f"M41 {E-9}Q45 {E-11} 48 {E-14}", f"M41 {E-6}Q46 {E-6} 49 {E-7}"): b.draw(d, "#8d5648", .42, near=3)      # he has laughed a lot
    C, D, L = "#80618c", "#553f6c", "#f0e6da"; W = b.me["hair"]
    b.trousers("#3f4468", .012, .012, hip + .03); z0 = hip + .06; v = lambda p: .004 + .30 * np.clip(p.v[:, 2] - (neck - .20), 0, 1)  # noqa: E731
    sh = b.fabric(.008, 40).cut(lambda p: np.where(b.onarm(p), 1, np.maximum(np.maximum(neck - .30 - p.v[:, 2], p.v[:, 2] - neck - .016), -p.v[:, 0] - .02)))[0]; sh.a[:, 6:9] = rgb(L)[:3]; sh = b.line(sh, lambda p: np.where(p.v[:, 0] > 0, p.v[:, 1], 1), .0010, "#c9b8b4"); b.out.append(sh)
    q = b.fabric(lambda p: .017 + .005 * ease((b.arm(p) - 1.1) / .8), 44); vee = lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0) & (p.v[:, 2] > neck - .20), v(p) - np.abs(p.v[:, 1]), np.where(~b.onarm(p) & (p.v[:, 0] > 0), -.02 - (neck - .20 - p.v[:, 2]), -.05))  # noqa: E731
    q = finer(q, vee, .009); top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.90) * .24, np.maximum(np.maximum(z0 - p.v[:, 2], b.throat(p, .016)), vee(p))))[0]; keep = Piece(q.cut(lambda p: np.where(b.onarm(p), 1, z0 - p.v[:, 2]))[0].a.copy(), None); top.a[:, 6:9] = rgb(C)[:3]
    top = b.line(top, lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0) & (p.v[:, 2] < neck - .19), p.v[:, 1], 1), .0014, D); top = top.paint(lambda p: -.012 - vee(p), D); top = top.paint(lambda p: np.where(b.onarm(p), (1.74 - b.arm(p)) * .24, 1), D); b.close(top, .010, D, z0)
    sk = b.fall(keep, z0, hip - .085, .035, C, D, wave=0, band=(.030, D), off=.020)
    al = join(top, sk)
    for i in range(4): b.button(al, .014, neck - .225 - i * .068, .0085, L, D)
    b.collar([(.006, -.012), (.005, .012), (.008, .030), (.014, .034), (.020, .022), (.026, .002)], 14, L, L)
    b.layer(lambda p: np.maximum(b.hairline(p, .0), -(EYE_Z + .040 - b.his(p)[:, 2])), .010, W); b.layer(lambda p: b.bearded(p, .010, .006), lambda p: .009 + .012 * ease((EYE_Z - .066 - b.his(p)[:, 2]) / .02), W, .010); b.cap("#46557a", "#37456a")
    b.shoes("#4a3340", 1.86); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.80) * .1, np.minimum(b.throat(p, .006), np.maximum(EYE_Z + .052 - b.skin_his(p), .5 - b.share(p, "Head")))))


def heavy(b):   # the baker: sleeves rolled up, a long apron, a beard
    J, k = b.J, b.k; neck = J["neck"][2]; hip = J["l-upper-leg"][2]; b.face("#2b1820", ((140, 66, 62), (172, 92, 80)), big=1.30, thick=1.15, tilt=-1.8, full=1.); C, D, L = "#3f8577", "#2a5a5c", "#f0e6da"; z0 = hip + .11; ch = J["l-shoulder"][2] - .085
    b.trousers("#3c3c62", .013, .012, hip + .10)
    q = b.fabric(lambda p: .010 + .003 * ease(b.arm(p) / .8), 40); sh = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - .73) * .28, np.maximum(hip + .02 - p.v[:, 2], b.throat(p, .018))))[0]; sh.a[:, 6:9] = rgb(L)[:3]; sh = b.line(sh, lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0) & (p.v[:, 2] > ch - .02), p.v[:, 1], 1), .0010, "#c9b8b4"); b.close(sh, .008, L)
    cf = lambda p: np.where(b.onarm(p), np.abs(b.arm(p) - .70) - .075, 1) * .28; cuff = finer(q, cf, .009).cut(cf)[0]  # noqa: E731
    cuff = cuff.push(.007); cuff.a[:, 6:9] = rgb("#dccbd0")[:3]; b.close(cuff, .012, "#dccbd0")
    a = b.fabric(.017, 60); keep = Piece(a.cut(lambda p: np.where(b.onarm(p), 1, z0 - p.v[:, 2]))[0].a.copy(), None); side = lambda p: .078 * k + .17 * np.clip((ch - p.v[:, 2]) / (ch - z0), 0, 1) ** 2.4  # noqa: E731
    bib = lambda p: np.maximum(np.maximum(np.maximum(z0 - p.v[:, 2], p.v[:, 2] - ch), np.maximum(np.abs(p.v[:, 1]) - side(p), .004 - p.v[:, 0])), b.share(p, "upperarm", "lowerarm", "hand") - .5)  # noqa: E731
    a2 = finer(a, bib, .009); q2 = a2.cut(bib)[0]; q2.a[:, 6:9] = rgb(C)[:3]; q2 = q2.paint(lambda p: ch - .016 - p.v[:, 2], D); b.close(q2, .007, D, z0); b.fall(keep, z0, J["l-knee"][2] - .07, .13, C, D, follow=.96, wave=0, gap=lambda t: math.cos(t) < -.02, band=(.014, D), off=.030)
    st = b.fabric(.0185, 60); y0, y1 = .066 * k, .050 * k; front = lambda p: np.where(~b.onarm(p) & (p.v[:, 2] > ch - .03), np.abs(np.abs(p.v[:, 1]) - np.where(p.n[:, 0] > 0, y0 + (y1 - y0) * np.clip((p.v[:, 2] - ch) / (neck - ch), 0, 1), y1)) - .0125, 1)  # noqa: E731
    back = lambda p: np.where(~b.onarm(p) & (p.n[:, 0] < 0) & (p.v[:, 0] < .02) & (p.v[:, 2] > z0), np.abs(np.abs(p.v[:, 1]) - y1 * np.clip((p.v[:, 2] - z0) / (ch - z0), 0, 1) - .012) - .0125, 1)  # noqa: E731
    f = lambda p: np.where((p.v[:, 0] < .02) & (p.n[:, 0] < 0), back(p), front(p))  # noqa: E731
    st = finer(st, f, .009).cut(f)[0].cut(lambda p: p.v[:, 2] - neck + .002)[0]; st.a[:, 6:9] = rgb(D)[:3]; b.close(st, .005, D)
    tie = b.fabric(.022, 60).cut(lambda p: np.where(b.onarm(p), 1, np.abs(p.v[:, 2] - z0 - .004) - .014))[0]; tie.a[:, 6:9] = rgb(D)[:3]; b.close(tie, .006, D)
    b.collar([(.006, -.012), (.005, .012), (.008, .028), (.015, .032), (.024, .020), (.034, -.002)], 20, L, L)
    b.layer(b.hairline, .007, b.me["hair"]); b.layer(lambda p: b.bearded(p, .004, .006), lambda p: .006 + .005 * ease((EYE_Z - .066 - b.his(p)[:, 2]) / .02), b.me["hair"], .008)
    b.shoes("#3a2838", 1.86); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - .62) * .1, b.throat(p, .006)))


# How each of them stands. The free recordings are actors playing a type ("gangly teen", "strong man"): hips pushed out, chin up, arms held away. Their breathing and swaying is kept; the stance under it is ours.
# Degrees (to their left, forward) for each bone, 0 = straight up; arms: (outward, forward) from straight down; curl: how far the fingers close
STAND = {"woman": dict(pelvis=(0, 0), spine_01=(0, 0), spine_02=(0, 0), spine_03=(0, 2), neck_01=(0, 3), Head=(3, 3), curl=12),
         "child": dict(pelvis=(0, 0), spine_01=(0, 0), spine_02=(0, 0), spine_03=(0, 2), neck_01=(0, 0), Head=(-3, -6), upperarm=(19, 2), lowerarm=(12, 12), curl=24, sway=.4),
         "elder": dict(pelvis=(0, 3), spine_01=(0, 8), spine_02=(0, 15), spine_03=(0, 22), neck_01=(0, 16), Head=(0, -4), upperarm=(12, 8), lowerarm=(6, 26), curl=26),
         "heavy": dict(pelvis=(0, 0), spine_01=(0, 0), spine_02=(0, 0), spine_03=(0, 1), neck_01=(0, 2), Head=(0, 2), upperarm=(15, 3), lowerarm=(8, 16), curl=26),
         "grandmother": dict(pelvis=(0, 2), spine_01=(0, 5), spine_02=(0, 9), spine_03=(0, 14), neck_01=(0, 10), Head=(4, 0), curl=16, sway=.6),
         "glad": dict(pelvis=(0, 0), curl=22), "sad": dict(pelvis=(0, 0), curl=16)}


def turn_to(a, b):
    """The shortest turn that brings direction a to direction b."""
    a, b = unit(a), unit(b); x = np.cross(a, b); X = np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]]); return np.eye(3) + X + X @ X / (1 + a @ b)


def stand(name, D, at, nxt, fit, own):
    """The recording, on a better stance: what is wrong on average is taken away, what moves stays."""
    how, who = name.split("_")[0], name.split("_")[-1]; me = STAND.get(own if who == WHO[own].get("moves") and own in STAND else who) if how in ("wait", "walk") else None
    if not me: return D, 0
    D = D.copy(); fw = unit((D[:, B.index("pelvis")] @ [0, 0, 1.]).mean(0) * [1, 0, 1]) if how == "wait" else np.array([0, 0, 1.]); lf = np.cross([0, 1, 0], fw)
    for b, g in me.items():
        if b in ("curl", "sway"): continue
        t = np.tan(np.radians(g))
        if b in REC: i = REC.index(b); D[:, i] = turn_to((D[:, i] @ [0, 1., 0]).mean(0), np.array([0, 1, 0]) + lf * t[0] + fw * t[1]) @ D[:, i]
        elif how == "wait":
            for sd, sg in (("l", 1), ("r", -1)):
                n = f"{b}_{sd}"; i = REC.index(n); C = turn_to((D[:, i] @ fit[n] @ (at[nxt[n]] - at[n])).mean(0), np.array([0, -1, 0]) + lf * sg * t[0] + fw * t[1]); D[:, i] = C @ D[:, i]
                if b == "lowerarm": h = REC.index(f"hand_{sd}"); D[:, h] = C @ D[:, h]; k = REC.index(f"lowerarm_{sd}"); D[:, h] = np.array([rot_mix(x, y, .6) for x, y in zip(D[:, h], D[:, k])])       # a hand that hangs lies in line with its arm
    if how == "wait":                                             # and less of it: somebody who waits is not dancing
        for i in range(len(REC)): u, _, v = np.linalg.svd(D[:, i].mean(0)); D[:, i] = np.array([rot_mix(u @ v, x, me.get("sway", .7)) for x in D[:, i]])
    return D, me.get("curl", 0)


def rot_mix(a, b, t): u, _, v = np.linalg.svd(a * (1 - t) + b * t); return u @ v


def grandmother(b):   # a long plum dress, a cream shawl, silver hair put up. The shortest example of a new person: only what is hers is written here
    J, k = b.J, b.k; waist = J["spine-3"][2] - .01; neck = J["neck"][2]; hx = J["head"][0]; b.face("#cfc6d2", ((150, 62, 78), (178, 90, 92)), big=1.26, thick=.8, arch=1.6, tilt=.3, full=.85); C, D, L = "#8c5f86", "#5a3d68", "#efe2d2"; z0 = waist
    for d in (f"M13 {N+17}Q21 {N+24} 23.5 {M+2}", f"M41 {E-9}Q45 {E-11} 48 {E-14}", f"M41 {E-6}Q46 {E-6} 49 {E-7}"): b.draw(d, "#935a50", .38, near=3)
    q = b.fabric(lambda p: .010 + .006 * ease((b.arm(p) - 1.1) / .8), 44); q.a[:, 6:9] = rgb(C)[:3]; q = b.line(q, lambda p: np.where(b.onarm(p), (b.arm(p) - 1.70) * .22, 1), .0028, L)
    top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.88) * .22, np.maximum(z0 - p.v[:, 2], b.throat(p, .018))))[0]; b.close(top, .008, D, z0); b.fall(top, z0, .20, .40, C, D, wave=.014, folds=6, band=(.014, L))
    edge = lambda p: np.maximum(np.where(b.onarm(p), (b.arm(p) - .62) * .28, neck - .27 * k + .95 * np.abs(p.v[:, 1]) - p.v[:, 2]), b.throat(p, .016))  # noqa: E731
    sh = finer(b.fabric(.026, 90), edge, .009).cut(edge)[0]; sh.a[:, 6:9] = rgb(L)[:3]; sh = sh.paint(lambda p: -edge(p) - .012, "#cdb3c4"); b.close(sh, .010, "#cdb3c4"); b.button(sh, 0, neck - .085 * k, .013, C, D)
    b.collar([(.006, -.014), (.005, .008), (.008, .024)], 26, C, D, L)
    b.layer(lambda p: b.hairline(p, .002, .022), .012, b.me["hair"]); b.curls([hx - .062 * k, 0, b.top - .004], (.034, .038, .032), 60, .0125, b.me["hair"])
    for l, sg in zip(b.lobes(), (1, -1)): b.ball(l + [.002, sg * .003, -.008], (.005, .005, .005), L)
    b.shoes("#43304a", 1.3); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.78) * .1, b.throat(p, .004)))


def noor(b):   # the hero of by-heart/. A heroine is read by her outline: a cut jacket, a narrow waist, two long tails of cloth behind her, high boots, hair swept back. The braid is made in the game (library/parts/braid.js), so that it swings
    J, k = b.J, b.k; waist = J["spine-3"][2] + .012; neck = J["neck"][2]; hx = J["head"][0]; b.face("#1a1220", ((150, 34, 48), (206, 78, 80)), big=1.34, thick=.92, arch=2.4, tilt=-2.6, full=1.16); C, D, G, R, L = "#27306e", "#171c48", "#f0b542", "#d8402f", "#f4e8d2"; z0 = waist - .020
    for d in (f"M39 {E-10.3}Q43 {E-11.8} 46.5 {E-15}Q43.6 {E-10.4} 40 {E-8.4}Z",): b.draw(d, INK, near=3)                                                          # the outer corner of the eye, drawn out: it reads from afar
    b.glow(30, E + 25, 10, 5, "#e0705a", .30)
    q = b.fabric(lambda p: .0055 - .002 * ease((b.arm(p) - .2) / .4), 18); q.a[:, 6:9] = rgb(C)[:3]
    open_ = lambda p: np.where(~b.onarm(p) & (p.v[:, 0] > 0), np.abs(p.v[:, 1]) - .002 - .24 * np.clip(p.v[:, 2] - (neck - .235 * k), 0, 1), 1)                       # the front falls open in a long narrow V, cream below  # noqa: E731
    q = finer(q, open_, .008).paint(open_, L); q = b.line(q, open_, .0042, G); q = b.line(q, lambda p: np.where(b.onarm(p), (b.arm(p) - 1.30) * .24, 1), .005, G)
    q = q.paint(lambda p: np.where(b.onarm(p), (1.30 - b.arm(p)) * .24, 1), L).weld()                                                                                                                          # wrapped from the elbow to the wrist, for somebody who strikes
    for u in (1.44, 1.58, 1.72): q = b.line(q, lambda p, u=u: np.where(b.onarm(p), (b.arm(p) - u) * .24, 1), .0022, R)
    top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.88) * .24, np.maximum(z0 - p.v[:, 2], b.throat(p, .020))))[0]; keep = Piece(top.a.copy(), top.f); b.close(top, .006, G, z0)
    b.trousers(L, .005, .002, waist + .01, to=1.34); an = lambda t: np.abs((t + math.pi) % (2 * math.pi) - math.pi)  # noqa: E731
    b.fall(keep, z0, .40, .30, C, R, folds=5, wave=.030, band=(.016, G), follow=.42, off=.010, gap=lambda t: an(t) < 1.12 or an(t) > 3.02)
    belt = q.cut(lambda p: np.where(b.onarm(p), 1, np.abs(p.v[:, 2] - waist - .004 + .10 * (p.v[:, 0] - hx)) - .030))[0].push(.006); belt.a[:, 6:9] = rgb(R)[:3]; belt = b.line(belt, lambda p: np.abs(p.v[:, 2] - waist - .004 + .10 * (p.v[:, 0] - hx)) - .024, .0022, G); b.close(belt, .006, "#8c1f28")
    b.collar([(.004, -.012), (.003, .010), (.006, .030)], 38, C, D, G); [b.button(top, 0, waist + .055 + i * .038, .0062, G, D) for i in range(2)]
    b.shawl(R, G, "#8c1f28", front=.265, back=.330, slope=.92)
    b.hair_back(.40, b.me["hair"]);
    for l, sg in zip(b.lobes(), (1, -1)): b.ball(l + [.002, sg * .004, -.010], (.0045, .0045, .0045), G); b.ball(l + [.002, sg * .005, -.028], (.0042, .0042, .0130), R); b.ball(l + [.002, sg * .005, -.043], (.0036, .0036, .0036), G)
    b.shoes("#8c1f28", 1.22, sole="#2a1220", band=(.014, G)); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.76) * .1, b.throat(p, .010)))


def moth(b):   # the one who eats the valley, by-heart/: a long pale dress like a folded wing, a high collar, white hair. Her wings are made in the game
    J, k = b.J, b.k; waist = J["spine-3"][2] - .01; neck = J["neck"][2]; b.face("#8f8494", ((122, 92, 112), (160, 126, 142)), big=1.30, thick=.7, arch=3.0, tilt=-2.2, full=.9); C, D, L = "#ddd3cf", "#a79cab", "#6b5d78"; z0 = waist
    q = b.fabric(lambda p: .009 + .022 * ease((b.arm(p) - 1.0) / .9), 40); q.a[:, 6:9] = rgb(C)[:3]; q = b.line(q, lambda p: np.where(b.onarm(p), (b.arm(p) - 1.72) * .24, 1), .008, L)
    top = q.cut(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.88) * .24, np.maximum(z0 - p.v[:, 2], b.throat(p, .020))))[0]; b.close(top, .008, L, z0); b.fall(top, z0, .10, .52, C, D, folds=9, wave=.024, band=(.030, L))
    b.collar([(.006, -.016), (.005, .010), (.014, .040), (.030, .070)], 34, C, D, L); b.button(top, 0, neck - .07, .017, L, D)
    b.layer(lambda p: b.hairline(p, .010, .010), .012, b.me["hair"]); c = np.array([J["head"][0] - .045, 0, b.top - .035]); e = J["l-eye"]; b.curls(c, (.095, .098, .100), 170, .0200, b.me["hair"], lambda o: not (o[0] > e[0] - .035 and o[2] < e[2] + .080))
    b.shoes("#8f8494", 1.0); return b.done(lambda p: np.where(b.onarm(p), (b.arm(p) - 1.75) * .1, b.throat(p, .004)))


def quat(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t + 1) * 2; q = [(R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s, s / 4]
    else: i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = math.sqrt(max(1e-12, 1 + R[i, i] - R[j, j] - R[k, k])) * 2; q = [0] * 4; q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; q[3] = (R[k, j] - R[j, k]) / s
    return np.array(q)


def pack(p, J, path, person):
    """What a touch needs to know goes in too (library/parts/touch.js): where each palm is and where it looks, how the fingers close, and how thick he is, clothes and all."""
    """The file: points, colours, weights and every move, written as numbers. x ahead, y left, z up becomes x left, y up, z ahead, as the recordings are."""
    T = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0.]]); at = {"pelvis": (J["l-upper-leg"] + J["r-upper-leg"]) / 2 + [0, 0, .03], "neck_01": J["neck"], "Head": J["head"]}; at |= {f"spine_0{i + 1}": at["pelvis"] * (1 - k) + J["neck"] * k for i, k in enumerate((.2, .42, .66))}
    for s in "lr": at |= {f"{b}_{s}": J[f"{s}-{n}"] for b, n in dict(clavicle="clavicle", upperarm="shoulder", lowerarm="elbow", hand="hand", thigh="upper-leg", calf="knee", foot="ankle", ball="foot-1").items()} | {f"grip_{s}": np.mean([J[f"{s}-finger-{k}-1"] for k in (2, 3, 4, 5)], 0), f"bend_{s}": np.mean([J[f"{s}-finger-{k}-2"] for k in (2, 3, 4, 5)], 0)}
    par = {"spine_01": "pelvis", "spine_02": "spine_01", "spine_03": "spine_02", "neck_01": "spine_03", "Head": "neck_01"}; par |= {f"{a}_{s}": b if b == "spine_03" or b == "pelvis" else f"{b}_{s}" for s in "lr" for a, b in dict(clavicle="spine_03", upperarm="clavicle", lowerarm="upperarm", hand="lowerarm", thigh="pelvis", calf="thigh", foot="calf", ball="foot", grip="hand", bend="grip").items()}
    at |= {b: J[b] for b in ("L_Eye", "R_Eye")}; par |= {"L_Eye": "Head", "R_Eye": "Head"}; at = {b: T @ at[b] for b in B}; rest = dict(zip(REC, np.array(FOLK["rest"]))); nxt = {f"{a}_{s}": f"{b}_{s}" for s in "lr" for a, b in dict(upperarm="lowerarm", lowerarm="hand", thigh="calf", calf="foot").items()}; fit = {}
    for b in B:
        a = b if b in nxt else "lowerarm" + b[-2:] if b.startswith(("hand", "grip", "bend")) else None
        if a: u, v = unit(at[nxt[a]] - at[a]), unit(rest[nxt[a]] - rest[a]); x = np.cross(u, v); c = u @ v; X = np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]]); fit[b] = np.eye(3) + X + X @ X / (1 + c)
        else: fit[b] = np.eye(3)
    own, tall = np.argmax(p.a[:, 10:10 + len(B)], 1), {}
    for b in ("upperarm_l", "upperarm_r", "lowerarm_l", "lowerarm_r"): a, c = at[b], at[nxt[b]]; v = p.v[own == B.index(b)] @ T.T; u = unit(c - a); d = np.linalg.norm(v - a - ((v - a) @ u)[:, None] * u, axis=1); tall[b] = {"thick": [float(np.percentile(d, 60))] * 2}
    for b in ("spine_01", "spine_02", "spine_03"): v = p.v[np.abs((p.v @ T.T)[:, 1] - at[b][1] - .04) < .03]; v = v[p.a[np.abs((p.v @ T.T)[:, 1] - at[b][1] - .04) < .03][:, [10 + i for i, k in enumerate(B) if "arm" in k or "hand" in k or "grip" in k or "bend" in k]].sum(1) < .2]; tall[b] = {"thick": [float(np.abs(v[:, 1]).max()), float((v[:, 0].max() - v[:, 0].min()) / 2)], "mid": [0, .04, float((v[:, 0].max() + v[:, 0].min()) / 2 - at[b][2])]}
    for s in "lr":
        h, g, i, l = (T @ J[f"{s}-{k}"] for k in ("hand", "finger-3-1", "finger-2-1", "finger-5-1")); along = unit(g - h); face = unit(np.cross(along, l - i)); th = T @ J[f"{s}-finger-1-4"]; face = face if face @ (th - (h + g) / 2) > 0 or face[1] < 0 else -face
        tall[f"hand_{s}"] = {"palm": ((h + g * 2) / 3 + face * .018 - at[f"hand_{s}"]).tolist(), "face": face.tolist(), "along": along.tolist(), "hinge": unit(np.cross(along, face)).tolist()}
    legs = at["pelvis"][1] / rest["pelvis"][1]; blob, views, acc = b"", [], []
    def add(a, kind, comp, target=None, norm=False, ends=False):
        nonlocal blob; a = np.ascontiguousarray(a); d = a.tobytes(); blob += b"\0" * (-len(blob) % 4); views.append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(d), **({"byteStride": 4} if comp == 5120 else {}), **({"target": target} if target else {})}); blob += d; acc.append({"bufferView": len(views) - 1, "componentType": comp, "count": len(a), "type": kind, **({"normalized": True} if norm else {}), **({"min": a.reshape(len(a), -1).min(0).tolist(), "max": a.reshape(len(a), -1).max(0).tolist()} if ends else {})}); return len(acc) - 1
    w = p.a[:, 10:10 + len(B)]; top = np.argsort(-w, 1)[:, :4]; x = np.take_along_axis(w, top, 1); x = np.round(x / x.sum(1, keepdims=True) * 255); x[:, 0] += 255 - x.sum(1)
    assert len(p.v) < 65536, f"{len(p.v)}: too many points for this small file"
    prim = {"attributes": {"POSITION": add((p.v @ T.T).astype("f4"), "VEC3", 5126, 34962, ends=True), "NORMAL": add(np.round(np.c_[unit(p.n @ T.T), np.zeros(len(p.v))] * 127).astype("i1"), "VEC3", 5120, 34962, True), "COLOR_0": add(np.round(np.clip(p.a[:, 6:10], 0, 1) * 65535).astype("<u2"), "VEC4", 5123, 34962, True), "JOINTS_0": add(top.astype("u1"), "VEC4", 5121, 34962), "WEIGHTS_0": add(x.astype("u1"), "VEC4", 5121, 34962, True)}, "indices": add(p.f.astype("<u2").ravel(), "SCALAR", 5123, 34963), "material": 0}
    prim["targets"] = []                                             # only the points that move are kept, so seven faces cost little
    for j in range(len(K.SHAPES)):
        d = p.a[:, FACE0 + 3 * j:FACE0 + 3 * j + 3] @ T.T; i = np.where(np.abs(d).max(1) > 1e-4)[0]; i = i if len(i) else np.array([0]); a0 = add(i.astype("<u2"), "SCALAR", 5123); a1 = add(d[i].astype("<f4"), "VEC3", 5126, ends=True); x0, x1 = acc[a0], acc[a1]
        acc.append({"componentType": 5126, "count": len(p.v), "type": "VEC3", "min": np.minimum(x1["min"], 0).tolist(), "max": np.maximum(x1["max"], 0).tolist(), "sparse": {"count": len(i), "indices": {"bufferView": x0["bufferView"], "componentType": 5123}, "values": {"bufferView": x1["bufferView"]}}}); prim["targets"].append({"POSITION": len(acc) - 1})
    inv = np.tile(np.eye(4), (len(B), 1, 1)); inv[:, 3, :3] = [-at[b] for b in B]; nodes = [{"name": b, **({"extras": tall[b]} if b in tall else {}), "translation": (at[b] - (at[par[b]] if b in par else 0)).tolist(), "children": [B.index(k) for k, v in par.items() if v == b]} for b in B]; [n.pop("children") for n in nodes if not n["children"]]; anims = []
    for name, mv in (FOLK["moves"] | (__import__("clips").moves(WHO[person]["acts"]) if "acts" in WHO[person] else {})).items():
        if name not in WHO[person].get("only", name).split(): continue
        n = len(mv["turn"]); D, curl = stand(name, np.array(mv["turn"]).reshape(n, len(REC), 3, 3), at, nxt, fit, person); curl = curl or mv.get("curl", 0); go = np.array(mv["go"]) * legs; go = go.mean(0) + (go - go.mean(0)) * STAND.get(name[5:], {}).get("sway", .7) if name.startswith("wait_") else go; Q = np.zeros((n, len(REC), 4)); low = []
        for f in range(n):
            R = {b: D[f, i] @ fit[b] for i, b in enumerate(REC)}
            for i, b in enumerate(REC): Q[f, i] = quat(R[par[b]].T @ R[b] if b in par else R[b])
            for b in sorted(REC, key=lambda b: (b != "pelvis", b)):
                def where(b): return go[f] if b == "pelvis" else where(par[b]) + R[par[b]] @ (at[b] - at[par[b]])
                if b.startswith(("foot", "ball")): low.append(where(b)[1] - at[b][1])
        go[:, 1] -= go[0, 1] - at["pelvis"][1] if mv.get("fly") else np.percentile(np.array(low).reshape(n, 4).min(1), 25)                       # his own feet on the floor, whatever the length of his legs
        for f in range(1, n): Q[f] *= np.where((Q[f] * Q[f - 1]).sum(1, keepdims=True) < 0, -1, 1)
        time = add((np.arange(n) / 24).astype("<f4"), "SCALAR", 5126, ends=True); S = [{"input": time, "output": add(go.astype("<f4"), "VEC3", 5126)}] + [{"input": time, "output": add(np.round(Q[:, i] * 32767).astype("<i2"), "VEC4", 5122, norm=True)} for i in range(len(REC))]; more = []
        if curl:                                                 # nobody recorded fingers: at rest they are a little closed, never flat
            for g, k in (("grip", .8), ("bend", 1.2)):
                for sd in "lr": a = math.radians(curl * k) / 2; q = np.array([*(np.array(tall[f"hand_{sd}"]["hinge"]) * math.sin(a)), math.cos(a)]); S.append({"input": time, "output": add(np.round(np.tile(q, (n, 1)) * 32767).astype("<i2"), "VEC4", 5122, norm=True)}); more.append({"sampler": len(S) - 1, "target": {"node": B.index(f"{g}_{sd}"), "path": "rotation"}})
        anims.append({"name": name, "samplers": S, "channels": [{"sampler": 0, "target": {"node": 0, "path": "translation"}}] + [{"sampler": i + 1, "target": {"node": i, "path": "rotation"}} for i in range(len(REC))] + more})
    blob += b"\0" * (-len(blob) % 4); g = {"asset": {"version": "2.0", "copyright": "body: MakeHuman CC0; moves: CMU"}, "scene": 0, "scenes": [{"nodes": [0, len(B)], "extras": {"moves": WHO[person].get("moves", person)}}], "nodes": nodes + [{"mesh": 0, "skin": 0, "name": "body"}], "meshes": [{"primitives": [prim], "weights": [0] * len(K.SHAPES), "extras": {"targetNames": list(K.SHAPES)}}], "materials": [{}], "skins": [{"joints": list(range(len(B))), "inverseBindMatrices": add(inv.reshape(-1, 16).astype("<f4"), "MAT4", 5126)}], "animations": anims}
    g["bufferViews"], g["accessors"] = views, acc; blob += b"\0" * (-len(blob) % 4); g["buffers"] = [{"byteLength": len(blob)}]; j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); import struct
    Path(path).write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(blob)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(blob), b"BIN\0") + blob)
    print(path, len(p.v), "points", len(p.f), "triangles", len(blob) // 1024, "KB")


if __name__ == "__main__":
    os.makedirs(sys.argv[3], exist_ok=True)
    for n in (sys.argv[4] if len(sys.argv) > 4 else ",".join(WHO)).split(","): b = Body(sys.argv[1], sys.argv[2], n); pack(globals()[n](b), b.J, f"{sys.argv[3]}/{n}.glb", n)
