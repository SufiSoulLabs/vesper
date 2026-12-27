"""Other people, whole and moving: python folk.py MPFB2_DATA_FOLDER FACEUNITS_FOLDER OUT_FOLDER [woman,child,elder,heavy]   -> OUT/woman.glb and so on
Real human shapes (MakeHuman, CC0) of any age and build, dressed, on the skeleton the recordings have, with every move of library/motion/folk.json in them. No Blender needed.
Everybody gets the same moving face as Vesper: the expressions are UNITS in human.py, and the eyes turn on bones of their own (library/parts/mood.js and eyes.js).
To add somebody: one entry in WHO (body, height, skin, hair) and one function that dresses them. Where the data comes from: README.md, "A different hero"."""
import json, math, os, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import human, vesper3 as K  # noqa: E402
from vesper3 import Piece, disc, ease, eye, join, normals, relax, rgb, tube, unit  # noqa: E402
FOLK = json.loads((HERE.parent / "library/motion/folk.json").read_text()); REC = FOLK["bones"]; B = REC + ["grip_l", "bend_l", "grip_r", "bend_r", "L_Eye", "R_Eye"]; K.BONES[:] = B; UNITS = dict(human.UNITS); K.SHAPES[:] = list(UNITS); FACE0 = 10 + len(B)
AVG = "averagemuscle-averageweight"
SOFT = {**human.BOTH("eye-height2-incr", .6), **human.BOTH("eye-height1-incr", .3), **human.BOTH("eye-scale-incr", .6), **human.BOTH("eye-bag-decr", .8), "mouth/mouth-angles-up": .55, "forehead/forehead-scale-vert-decr": .2}
WHO = {   # shapes and how much of each; metres tall; how much larger the head is than life; skin; hair
    "woman": dict(mix={f"universal-female-young-{AVG}": 1, "african-female-young": .5, "asian-female-young": .2, "caucasian-female-young": .3, f"proportions/female-young-{AVG}-idealproportions": .6}, face={"head/head-oval": .5, "chin/chin-width-decr": .5, "chin/chin-height-decr": .25, "mouth/mouth-lowerlip-volume-incr": .5, "mouth/mouth-upperlip-volume-incr": .35, "nose/nose-scale-horiz-decr": .35, "cheek/l-cheek-bones-incr": .4, "cheek/r-cheek-bones-incr": .4, **SOFT}, tall=1.70, head=1.05, skin="#8a5236", hair="#1d1626"),
    "child": dict(mix={f"universal-female-child-{AVG}": 1, "african-female-child": .2, "asian-female-child": .6, "caucasian-female-child": .2}, face={"head/head-round": .4, "cheek/l-cheek-volume-incr": .4, "cheek/r-cheek-volume-incr": .4, **SOFT}, tall=1.16, head=1.08, skin="#d79b72", hair="#2a1a24"),
    "elder": dict(mix={"universal-male-old-averagemuscle-minweight": .6, f"universal-male-old-{AVG}": .4, "african-male-old": .2, "asian-male-old": .3, "caucasian-male-old": .5}, upright={"walk_elder": 30, "wait_elder": 34}, face={"mouth/mouth-angles-up": .6}, tall=1.68, head=1.04, skin="#c08a68", hair="#e6e0e6"),
    "heavy": dict(mix={"universal-male-young-averagemuscle-maxweight": .85, f"universal-male-young-{AVG}": .15, "african-male-young": .3, "caucasian-male-young": .7}, face={"stomach/stomach-pregnant-incr": .25, "mouth/mouth-angles-up": .6}, tall=1.80, head=1.02, skin="#a8653f", hair="#3b2020"),
}
INK, CREAM = "#1a1226", "#efe4d6"


def body(data, units, me):
    human.MACRO, human.FACE = me["mix"], {**me.get("face", {}), "breast/nipple-size-decr": 1, "breast/nipple-point-decr": 1}
    V, F, J, w, D, ids = human.load(data, units); b = ids("body"); k = me["tall"] / np.ptp(V[b, 2]); low = V[b, 2].min()
    neck = J["neck"].copy(); grow = lambda p: (lambda t: p + (p - neck) * t[..., None] * (me["head"] - 1))(ease((p[..., 2] - neck[2] - .02) / .05))  # noqa: E731
    put = lambda p: (lambda q: (q - [0, 0, low]) * k)(grow(np.array(p, float))); V = put(V0 := V); D = np.concatenate([put(V0 + D[n]) - V for n in K.SHAPES], 1); J = {n: put(p) for n, p in J.items()}  # noqa: E731
    W = np.zeros((len(V), len(B)))
    for n in w:
        s = n[-2:]; to = "Head" if n == "head" else n if n in B else ("grip" if n[-4:-2] == "01" else "bend") + s if n.startswith(("index", "middle", "ring", "pinky")) else "hand" + s if s in ("_l", "_r") else "pelvis"
        for i, x in w[n]: W[int(i), B.index(to)] += x
    W /= W.sum(1, keepdims=True) + 1e-9; m = -np.ones(len(V), int)
    def part(i, color):
        m[:] = -1; m[i] = np.arange(len(i)); q = [[m[a] for a in f] for f in F if all(m[a] >= 0 for a in f)]
        return Piece.make(V[i], np.array([t for f in q for t in ([f[:3]] if len(f) == 3 else [[f[0], f[1], f[2]], [f[0], f[2], f[3]]])]), W[i], color, None, D[i])
    return part(b, me["skin"]), J, [part(ids(f"helper-{s}-eye"), CREAM) for s in "lr"], [part(np.concatenate([ids(f"helper-{s}-eyelashes-{k}") for k in (1, 2)]), INK) for s in "lr"]


class Body:
    def __init__(s, data, units, name):
        s.me = WHO[name]; s.skin, s.J, s.eyes, s.lash = body(Path(data), Path(units), s.me); s.out = []; s.h = s.me["tall"]; s.top = s.skin.v[:, 2].max()
    # where on the body a point is. down: 0 shoulder 1 elbow 2 wrist, or 0 hip 1 knee 2 ankle
    def share(s, p, *names): names += ("grip", "bend") if "hand" in names else (); return p.a[:, [10 + i for i, b in enumerate(B) if any(b.startswith(n) for n in names)]].sum(1)
    def down(s, p, side, *J3):
        a, b, c = (s.J[f"{side}-{n}"] for n in J3); t = ((p.v - a) @ (b - a)) / ((b - a) @ (b - a)); u = ((p.v - b) @ (c - b)) / ((c - b) @ (c - b)); return np.where(u > 0, 1 + u, np.minimum(t, 1))
    def arm(s, p): return np.where(s.share(p, "upperarm", "lowerarm", "hand") > .5, np.where(p.v[:, 1] > 0, s.down(p, "l", "shoulder", "elbow", "hand"), s.down(p, "r", "shoulder", "elbow", "hand")), -1)
    def leg(s, p): return np.where(p.v[:, 1] > 0, s.down(p, "l", "upper-leg", "knee", "ankle"), s.down(p, "r", "upper-leg", "knee", "ankle"))
    def cloth(s, field, color, off, loose=8, hem=.012, lining=None, more=None):
        """A piece of clothing: the body inside the field, ironed, pushed off the skin, with a turned edge."""
        q = Piece(s.skin.a.copy(), s.skin.f); x = field(q); near = x < .03; v = relax(q.v, q.f, loose, .5 * near); q.a[:, :3] = v; q.a[:, 3:6] = normals(v, q.f); q = Piece(q.a, q.f).cut(field)[0]
        q.push(off if not callable(off) else off(q)); q.a[:, 3:6] = normals(q.v, q.f); q.a[:, 6:10] = rgb(color)
        for f, c in more or []: q = q.paint(f, c)
        s.out.append(q.hem(hem, lining or color)); return q
    def skirt(s, z0, z1, wide, color, lining, slit=None, wave=.05, folds=9, off=.02, trim=None):
        """Hangs from the hips in folds, all round, and goes with the legs: upper rings with the hip, lower ones with the thigh on that side, below the knee with the shin."""
        n, rows = 72, 14; q = np.linspace(0, 2 * math.pi, n, endpoint=False); D = np.stack([np.cos(q), np.sin(q)], 1); on = s.share(s.skin, "upperarm", "lowerarm", "hand") < .3; v = s.skin.v[on]; knee = s.J["l-knee"][2]; hip = s.J["l-upper-leg"][2]; P, W, sup = [], [], None
        for j in range(rows):
            u = j / (rows - 1); z = z0 + (z1 - z0) * u; r = v[np.abs(v[:, 2] - max(z, hip * .82)) < .02]; c = np.array([r[:, 0].mean(), 0]); h = ((r[:, :2] - c) @ D.T).max(0); h = np.maximum(h, sup) if sup is not None else h; sup = h
            R = (h + off) * (1 + wide * u ** 1.2) * (1 + wave * u * np.cos(q * folds + 1.1 * np.sin(2 * q))); P.append(np.c_[c + D * R[:, None], np.full(n, z)])
            side = np.clip(.5 + .75 * D[:, 1], 0, 1); th = .80 * ease((hip + .03 - z) / (.35 * hip)); ca = .55 * ease((knee + .06 - z) / .22); w = np.zeros((n, len(B))); w[:, B.index("pelvis")] = 1 - th; w[:, B.index("thigh_l")] = th * side * (1 - ca); w[:, B.index("calf_l")] = th * side * ca; w[:, B.index("thigh_r")] = th * (1 - side) * (1 - ca); w[:, B.index("calf_r")] = th * (1 - side) * ca; W.append(w)
        F = [t for j in range(rows - 1) for i in range(n) for a, b, c_, d in [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + i, (j + 1) * n + (i + 1) % n)] for t in ((a, c_, b), (b, c_, d)) if slit is None or not slit(q[i], j / (rows - 1))]
        P = np.concatenate(P); p = Piece.make(P, np.array(F), np.concatenate(W), color); 
        if trim: p = p.paint(lambda x: x.v[:, 2] - (z1 + trim[0]), trim[1])
        inn = Piece(p.a.copy(), p.f[:, ::-1]); inn.a[:, :3] -= p.n * .006; inn.a[:, 3:6] *= -1; inn.a[:, 6:10] = rgb(lining); s.out += [p, inn]
    def felt(s):
        """What is drawn on the face moves with the face under it."""
        q = s.out[-1]; i = ((q.v[:, None] - s.skin.v[None]) ** 2).sum(2).argmin(1); q.a[:, FACE0:] = s.skin.a[i, FACE0:]
    def worn(s):
        """What was just put on goes with the body under it, point by point."""
        q = s.out[-1]; i = np.concatenate([((v[:, None] - s.skin.v[None]) ** 2).sum(2).argmin(1) for v in np.array_split(q.v, len(q.v) // 200 + 1)]); q.a[:, 10:10 + len(B)] = s.skin.a[i, 10:10 + len(B)]
    def hair(s, field, color, off, lumps=0., size=26):
        q = Piece(s.skin.a.copy(), s.skin.f); q = q.cut(field)[0].finer(); e = -field(q); a = q.v * size; q.push(off * ease(e / .018) + lumps * ease(e / .03) * (np.sin(a[:, 0] + 1.7 * np.sin(a[:, 2])) * np.sin(a[:, 1] * 1.1 + a[:, 2] * .8))); q.a[:, 3:6] = normals(q.v, q.f); q.a[:, 6:10] = rgb(color); s.out.append(q); return q
    def ball(s, at, r, color, bone="Head", bumps=0.):
        i, j = np.meshgrid(np.arange(19), np.arange(28)); t, f = (i / 18 * math.pi).ravel(), (j / 28 * 2 * math.pi).ravel(); d = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], 1); k = 1 + bumps * np.sin(f * 7 + t * 6); v = np.array(at) + d * np.array(r) * k[:, None]; g = lambda a, b: (b % 28) * 19 + a  # noqa: E731
        s.out.append(Piece.make(v, np.array([x for a in range(18) for b in range(28) for x in ((g(a, b), g(a + 1, b), g(a, b + 1)), (g(a, b + 1), g(a + 1, b), g(a + 1, b + 1)))]), bone, color))
    def cloud(s, at, r, color, deep):
        """Hair that stands round the head: a ball with small soft lumps, so its outline is alive."""
        i, j = np.meshgrid(np.arange(33), np.arange(56)); t, f = (i / 32 * math.pi).ravel(), (j / 56 * 2 * math.pi).ravel(); d = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], 1); L = np.array([[math.sin(math.acos(1 - 2 * (k + .5) / 90)) * math.cos(k * 2.39996), math.sin(math.acos(1 - 2 * (k + .5) / 90)) * math.sin(k * 2.39996), 1 - 2 * (k + .5) / 90] for k in range(90)]); v = np.array(at) + d * (np.array(r) + deep * np.clip((d @ L.T).max(1) * 14 - 13, -.6, 1)[:, None]); g = lambda a, b: (b % 56) * 33 + a  # noqa: E731
        s.out.append(Piece.make(v, np.array([x for a in range(32) for b in range(56) for x in ((g(a, b), g(a + 1, b), g(a, b + 1)), (g(a, b + 1), g(a + 1, b), g(a + 1, b + 1)))]), "Head", color))
    def face(s, brow, lip, big=1.24, thick=.0034, slope=.10, beard=None):
        """Eyes, brows and mouth, drawn as Vesper's are, so they live in the same picture."""
        k = s.h / 1.7 if s.h > 1.4 else .92; e = s.eyes[0].v.mean(0); r0 = np.linalg.norm(s.eyes[0].v - e, axis=1).max(); m = s.J["mouth"]
        for sd in (1, -1):                                                              # the lids open first, then the eye goes in
            c = e * [1, sd, 1]
            for p in (s.skin, *s.lash):
                def wide(v): d = v - c; t = ease(1 - np.linalg.norm(d * [.55, 1, 1.05], axis=1) / (.034 * k))[:, None] * (v[:, :1] > e[0] - .02); return v + d * t * (big - 1) * [.55, 1, 1.12]
                v = wide(p.v)
                for j in range(len(K.SHAPES)): q = slice(FACE0 + 3 * j, FACE0 + 3 * j + 3); p.a[:, q] = wide(p.v + p.a[:, q]) - v        # the lids have to close over the larger eye too
                p.a[:, :3] = v
            m_ = c - [r0 * big * .97 - r0 * 1.10, 0, 0]; b_ = "L_Eye" if sd > 0 else "R_Eye"; s.J[b_] = m_; s.out.append(eye(m_, r0 * big * .97, sd, b_))
        n = np.array([e[0] + .022, 0, e[2] - .036]); near = ease(1.6 - np.linalg.norm((s.skin.v - n) / [.03, .020, .011], axis=1)) * k; s.skin.a[:, :3] = relax(s.skin.v, s.skin.f, 14, .5 * near)   # nostrils are holes: from afar they print as a black bar
        s.skin.a[:, 3:6] = normals(s.skin.v, s.skin.f)
        for l in s.lash: l = l.cut(lambda p: e[2] + .0035 * k - p.v[:, 2])[0]; l.push(.0006); l.f = np.concatenate([l.f, l.f[:, ::-1]]); s.out.append(l)      # the upper ones only: a drawn eye has a line over it
        hd = s.share(s.skin, "Head") > .5; f = s.skin
        front = lambda y, z: (lambda q: q[:, 0].max() if len(q) else e[0])(f.v[(np.abs(f.v[:, 1] - y) < .006 * k) & (np.abs(f.v[:, 2] - z) < .006 * k) & hd])  # noqa: E731
        for sd in (1, -1):
            P = [(lambda y, z: [front(y, z) + .0012, y, z])(sd * (abs(e[1]) + x * k), e[2] + (.0215 * big / 1.24 + slope * (x + .02) - 9 * x * x) * k) for x in np.linspace(-.019, .021, 7)]; s.out.append(tube(P, [(thick * k * q, .0016 * k) for q in (.75, 1, 1.1, 1.05, .9, .65, .25)], "Head", brow, n=8, sub=2, flat=(1, 0, 0))); s.felt()
        s.skin = s.skin.paint(lambda p: np.where(p.v[:, 0] > m[0] - .02, np.hypot(p.v[:, 1] / (.0205 * k), (p.v[:, 2] - m[2]) / (.0078 * k)) - 1, 1), lip)
        P = [[front(y * k, m[2] + .0004) + .0004, y * k, m[2] + (.0004 + 9 * y * y) * k] for y in np.linspace(-.0225, .0225, 9)]; s.out.append(tube(P, [(.0011 * k, .0009 * k)] * 9, "Head", "#3a1520", n=6, sub=2, flat=(1, 0, 0))); s.felt()
    def done(s, hide):
        """The skin under the clothes goes: nothing can push through what is not there."""
        s.out.append(s.skin.cut(hide)[1]); return join(*[p.weld() for p in s.out]).weld().tidy()


def woman(b):   # a long teal dress coat, a cream scarf, hair put up
    J, h = b.J, b.h; waist = J["spine-3"][2] - .02; neck = J["neck"][2]; e = J["l-eye"]; b.face("#1d1626", "#7a2f36", thick=.0028, slope=.02)
    top = lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.80) * .2, np.maximum(waist - .10 - p.v[:, 2], p.v[:, 2] - neck - .012))  # noqa: E731
    b.cloth(lambda p: np.maximum(b.leg(p) - 1.75, np.maximum(p.v[:, 2] - waist, -(p.v[:, 2] - .02))) + (b.arm(p) > 0), "#2b2440", .004, 4)
    b.cloth(top, "#2f6f78", lambda p: .010 + .010 * ease((b.arm(p) - 1.45) / .3), 12, more=[(lambda p: np.where(b.arm(p) > 0, .06 - (b.arm(p) - 1.70), 1), CREAM)])
    b.skirt(waist + .035, .30, .42, "#2f6f78", "#7fb0a8", off=.016, wave=.055, folds=8, trim=(.022, CREAM)); z = waist + .035
    v = b.skin.v[(np.abs(b.skin.v[:, 2] - z) < .015) & (b.share(b.skin, "upperarm", "lowerarm", "hand") < .3)]; c = v[:, :2].mean(0) * [1, 0]; q = np.linspace(0, 2 * math.pi, 41); r = [((v[:, :2] - c) @ [math.cos(a), math.sin(a)]).max() + .019 for a in q]; b.out.append(tube([[c[0] + math.cos(a) * x, math.sin(a) * x, z] for a, x in zip(q, r)], [(.020, .006)] * 41, "spine_01", "#2b2440", n=8, sub=1)); b.worn()
    n = J["neck"]; b.out.append(tube([[n[0] + .004 + .068 * math.cos(a), .066 * math.sin(a), neck + .022 + .014 * math.cos(a + 2.6)] for a in np.linspace(0, 2 * math.pi, 25)], [(.030, .017)] * 25, "neck_01", CREAM, n=10, sub=2))
    b.out.append(tube([[n[0] + .070, .030, neck + .010], [n[0] + .094, .042, neck - .07], [n[0] + .108, .048, neck - .16], [n[0] + .100, .050, neck - .25]], [(.022, .010), (.027, .007), (.030, .006), (.034, .005)], "spine_03", CREAM, n=10, sub=4, flat=(1, 0, 0)))
    line = lambda p: np.maximum((e[2] + .050 - .35 * np.clip(e[0] - .045 - p.v[:, 0], 0, .10) * 1.55) - p.v[:, 2], (.35 - b.share(p, "Head")) * .1)  # noqa: E731
    b.hair(line, b.me["hair"], .010); c = np.array([J["head"][0] - .034, 0, b.top - .030]); b.cloud(c, (.128, .140, .118), b.me["hair"], .0075)
    a = np.linspace(-1.5, 1.5, 21); b.out.append(tube([[J["head"][0] - .004 + .100 * math.cos(x), .096 * math.sin(x), e[2] + .066 + .030 * math.cos(x)] for x in a], [(.013, .006)] * 21, "Head", "#e0a13e", n=8, sub=2))   # a warm band, so the face has a frame
    for sd in (1, -1): b.ball([J["head"][0] + .004, sd * .078, e[2] - .045], (.007, .005, .010), "#e8c06a")
    shoes(b, "#4a3040", 1.62); return b.done(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.72) * .1, p.v[:, 2] - neck + .02))


def child(b):   # a raincoat a size too large, with the hood down, and boots
    J = b.J; neck = J["neck"][2]; e = J["l-eye"]; b.face("#2a1a24", "#b0584e", big=1.30, thick=.0028, slope=-.08); hem = J["l-knee"][2] + .07
    b.cloth(lambda p: np.maximum(b.leg(p) - 1.40, p.v[:, 2] - J["l-upper-leg"][2] - .05) + (b.arm(p) > 0), "#4b4468", .009, 8)
    b.cloth(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.93) * .15, np.maximum(J["l-upper-leg"][2] - .01 - p.v[:, 2], p.v[:, 2] - neck - .004)), "#7fa9cf", lambda p: .018 + .008 * ease((b.arm(p) - 1.2) / .6), 16, more=[(lambda p: np.where(b.arm(p) > 0, .10 - (b.arm(p) - 1.80), 1), "#dbe7ef"), (lambda p: np.where((p.v[:, 0] > 0) & (b.arm(p) < 0), np.abs(p.v[:, 1]) - .0035, 1), "#4f78a4")])
    b.skirt(J["l-upper-leg"][2] + .055, hem, .34, "#7fa9cf", "#dbe7ef", off=.024, wave=.035, folds=6, trim=(.016, "#dbe7ef"))
    n = J["neck"]; b.out.append(tube([[n[0] - .012 + .060 * math.cos(a), .072 * math.sin(a), neck + .006 - .020 * math.cos(a) * (math.cos(a) < 0) + .012 * (1 - math.cos(a)) * .5] for a in np.linspace(.5, 2 * math.pi - .5, 25)], [(.010 + .026 * math.sin(math.pi * i / 24), .010 + .016 * math.sin(math.pi * i / 24)) for i in range(25)], "spine_03", "#6d98c0", n=12, sub=2))
    for i in range(4): z = neck - .055 - i * .062; x = b.skin.v[(np.abs(b.skin.v[:, 2] - z) < .012) & (np.abs(b.skin.v[:, 1]) < .02)][:, 0].max(); b.ball([x + .024, 0, z], (.005, .009, .009), CREAM, "spine_03" if i < 1 else "spine_02" if i < 2 else "spine_01")
    line = lambda p: np.maximum((e[2] + .032 - .9 * np.clip(e[0] - .030 - p.v[:, 0], 0, .10)) - p.v[:, 2], (.35 - b.share(p, "Head")) * .1)  # noqa: E731
    b.hair(line, b.me["hair"], .015, .003, 40)
    for sd in (1, -1): b.ball([J["head"][0] - .040, sd * .086, b.top - .040], (.032, .032, .032), b.me["hair"], bumps=.06); b.ball([J["head"][0] - .036, sd * .066, b.top - .046], (.014, .012, .014), "#e08a72")
    b.hair(lambda p: np.where(p.v[:, 0] > e[0] - .035, np.maximum(e[2] + .026 - p.v[:, 2] + .004 * np.cos(p.v[:, 1] * 260), p.v[:, 2] - e[2] - .06), 1) + (b.share(p, "Head") < .5), b.me["hair"], .010)
    shoes(b, "#dfe3ee", 1.30, .010); return b.done(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.85) * .1, p.v[:, 2] - neck + .015))


def elder(b):   # a long knitted cardigan, a shirt buttoned to the top, a flat cap
    J = b.J; neck = J["neck"][2]; e = J["l-eye"]; hip = J["l-upper-leg"][2]; b.face("#d8d0d6", "#94564e", big=1.10, thick=.0046, slope=-.14)
    b.cloth(lambda p: np.maximum(b.leg(p) - 2.02, p.v[:, 2] - hip - .10) + (b.arm(p) > 0), "#5a5470", lambda p: .010 + .006 * ease(b.leg(p) - .6), 16)
    b.cloth(lambda p: np.where(b.arm(p) > 0, 1, np.maximum(hip - .02 - p.v[:, 2], p.v[:, 2] - neck - .020)), CREAM, .007, 10)
    knit = lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.92) * .2, np.maximum(np.maximum(hip - .13 - p.v[:, 2], p.v[:, 2] - neck - .004), np.where(p.v[:, 0] > 0, .018 + .22 * np.clip(p.v[:, 2] - hip - .16, 0, 1) - np.abs(p.v[:, 1]), -1)))  # noqa: E731
    b.cloth(knit, "#8d7a96", lambda p: .019 + .005 * np.cos(p.v[:, 2] * 330) * .5 + .007 * ease((b.arm(p) - 1.4) / .4), 14, .016, "#5e4c6a", more=[(lambda p: np.where(b.arm(p) > 0, .12 - (b.arm(p) - 1.76), np.where(p.v[:, 0] > 0, np.abs(p.v[:, 1]) - .018 - .22 * np.clip(p.v[:, 2] - hip - .16, 0, 1) - .018, 1)), "#6f5d7c")])
    b.hair(lambda p: np.maximum(np.maximum(e[2] - .022 - p.v[:, 2], p.v[:, 0] - J["head"][0] - .022), (.5 - b.share(p, "Head")) * .1), b.me["hair"], .010, .003, 60)
    m = J["mouth"]; b.hair(lambda p: np.where(p.v[:, 0] > m[0] - .055, np.maximum(p.v[:, 2] - m[2] - .004 + 1.5 * np.clip(.02 - np.abs(p.v[:, 1]), 0, .01), m[2] - .060 - p.v[:, 2]) + .03 * ease(1.5 - np.hypot(p.v[:, 1] / .026, (p.v[:, 2] - m[2]) / .0115)), 1) + (b.share(p, "Head") < .4), b.me["hair"], .013, .002, 70)
    b.hair(lambda p: np.maximum(e[2] + .044 - .10 * (e[0] - p.v[:, 0]) - p.v[:, 2], (.35 - b.share(p, "Head")) * .1), "#4d5a72", .022, 0); a = np.linspace(-1.15, 1.15, 15); c = J["head"][0] + .012
    q = [[c + (.098 + .038 * k) * math.cos(x), .080 * (1 + .12 * k) * math.sin(x), e[2] + .054 - .020 * k - .010 * math.sin(x) ** 2 + dz] for dz in (0, -.006) for k in (0, 1) for x in a]; f = [t for o, r in ((0, 1), (30, 0)) for i in range(14) for t in (((o + i, o + 15 + i, o + i + 1), (o + i + 1, o + 15 + i, o + 16 + i)) if r else ((o + i, o + i + 1, o + 15 + i), (o + i + 1, o + 16 + i, o + 15 + i)))] + [t for i in range(14) for t in ((15 + i, 45 + i, 16 + i), (16 + i, 45 + i, 46 + i))]; b.out.append(Piece.make(np.array(q), np.array(f), "Head", "#3d4860"))
    shoes(b, "#4a3434", 1.86); return b.done(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - 1.85) * .1, p.v[:, 2] - neck + .005))


def heavy(b):   # the baker: sleeves rolled up, a long apron, a beard
    J = b.J; neck = J["neck"][2]; e = J["l-eye"]; hip = J["l-upper-leg"][2]; b.face("#3b2020", "#8a4038", big=1.12, thick=.0050, slope=-.03)
    b.cloth(lambda p: np.maximum(b.leg(p) - 2.02, p.v[:, 2] - hip - .10) + (b.arm(p) > 0), "#4a4a70", .012, 14)
    b.cloth(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - .92) * .25, np.maximum(hip + .07 - p.v[:, 2], p.v[:, 2] - neck - .002)), "#e9dfe0", lambda p: .010 + .010 * ease((b.arm(p) - .74) / .05), 14, .014)
    bib = lambda p: np.where(b.arm(p) < 0, np.maximum(np.maximum(.012 - p.v[:, 0], np.abs(p.v[:, 1]) - np.where(p.v[:, 2] > hip + .17, .115 + .9 * np.clip(hip + .27 - p.v[:, 2], 0, .1), .30)), np.maximum(hip + .02 - p.v[:, 2], p.v[:, 2] - J["l-shoulder"][2] + .09)), 1)  # noqa: E731
    b.cloth(bib, "#4f7f73", .020, 22, .008, "#3a6259"); b.skirt(hip + .075, J["l-knee"][2] - .10, .07, "#4f7f73", "#3a6259", slit=lambda a, u: math.cos(a) < -.05, off=.026, wave=.02, folds=5)
    v = b.skin.v[(np.abs(b.skin.v[:, 2] - hip - .10) < .015) & (b.share(b.skin, "upperarm", "lowerarm", "hand") < .3)]; c = v[:, :2].mean(0) * [1, 0]; q = np.linspace(0, 2 * math.pi, 41); b.out.append(tube([[c[0] + math.cos(a) * x, math.sin(a) * x, hip + .10] for a in q for x in [((v[:, :2] - c) @ [math.cos(a), math.sin(a)]).max() + .028]], [(.011, .005)] * 41, "pelvis", "#3a6259", n=8)); b.worn()
    for sd in (1, -1): b.out.append(tube([(lambda y, z, t: [(lambda w: (w[:, 0].max() if t > 0 else w[:, 0].min()) if len(w) else 0)(b.skin.v[(np.abs(b.skin.v[:, 1] - y) < .015) & (np.abs(b.skin.v[:, 2] - z) < .015)]) + .021 * t, y, z])(sd * y_, z_, t) for y_, z_, t in ((.105, J["l-shoulder"][2] - .10, 1), (.090, J["l-shoulder"][2] - .03, 1), (.075, J["l-shoulder"][2] + .010, 1))] + [[J["neck"][0] - .02, sd * .075, neck + .012]], [(.012, .004)] * 4, "spine_03", "#3a6259", n=8, sub=4, flat=(1, 0, 0))); b.worn()
    b.hair(lambda p: np.maximum((e[2] + .046 - 1.1 * np.clip(e[0] - .038 - p.v[:, 0], 0, .075)) - p.v[:, 2], (.35 - b.share(p, "Head")) * .1), b.me["hair"], .012, .003, 46)
    m = J["mouth"]; b.hair(lambda p: np.where(p.v[:, 0] > m[0] - .085, np.maximum(p.v[:, 2] - m[2] - .010 - .75 * np.clip(m[0] - .012 - p.v[:, 0], 0, .1), m[2] - .070 - p.v[:, 2]) + .03 * ease(1.5 - np.hypot(p.v[:, 1] / .027, (p.v[:, 2] - m[2]) / .0125)), 1) + (b.share(p, "Head") < .4), b.me["hair"], .011, .003, 60)
    shoes(b, "#33243a", 1.80); return b.done(lambda p: np.where(b.arm(p) > 0, (b.arm(p) - .80) * .1, p.v[:, 2] - neck + .015))


def shoes(b, color, high, thick=.007):
    q = b.cloth(lambda p: np.where(b.share(p, "calf", "foot", "ball") > .5, (high - b.leg(p)) * .2, 1), color, lambda p: thick + .004 * (p.v[:, 2] < .04), 14)
    lo = q.v[q.v[:, 2] < .05]
    for sd in (1, -1):                                                              # a flat sole: toes are for bare feet
        t = q.v[(q.v[:, 1] * sd > 0) & (q.v[:, 0] > b.J["l-foot-1"][0] - .015) & (q.v[:, 2] < .10)]; m0, m1 = t.min(0), t.max(0); mid = (m0 + m1) / 2; b.ball([mid[0] - .012, mid[1], .020], ((m1[0] - m0[0]) / 2 + .020, (m1[1] - m0[1]) / 2 + .004, max(.040, m1[2] - .018)), color, f"ball_{'l' if sd > 0 else 'r'}")    # a round cap over the toes
        o = lo[lo[:, 1] * sd > 0][:, :2]; c = o.mean(0); a = np.linspace(0, 2 * math.pi, 41)[:-1]; D = np.stack([np.cos(a), np.sin(a)], 1); r = ((o - c) @ D.T); hull = np.array([(o[r[:, i].argmax()] - c) * 1.03 for i in range(40)]); hull = (hull + np.roll(hull, 1, 0) + np.roll(hull, -1, 0)) / 3 * 1.04
        P = np.concatenate([np.c_[c + hull, np.full(40, z)] for z in (0, .016)] + [[[*c, 0], [*c, .016]]]); F = [t for i in range(40) for t in ((i, (i + 1) % 40, 40 + i), ((i + 1) % 40, 40 + (i + 1) % 40, 40 + i), (80, (i + 1) % 40, i), (81, 40 + i, 40 + (i + 1) % 40))]; w = np.zeros((82, len(B))); s = "l" if sd > 0 else "r"; t = ease((P[:, 0] - b.J[f"{s}-foot-1"][0] + .02) / .04); w[:, B.index(f"ball_{s}")] = t; w[:, B.index(f"foot_{s}")] = 1 - t; b.out.append(Piece.make(P, np.array(F), w, "#241a2c"))


def quat(R):
    t = np.trace(R)
    if t > 0: s = math.sqrt(t + 1) * 2; q = [(R[2, 1] - R[1, 2]) / s, (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s, s / 4]
    else: i = int(np.argmax(np.diag(R))); j, k = (i + 1) % 3, (i + 2) % 3; s = math.sqrt(max(1e-12, 1 + R[i, i] - R[j, j] - R[k, k])) * 2; q = [0] * 4; q[i] = s / 4; q[j] = (R[j, i] + R[i, j]) / s; q[k] = (R[k, i] + R[i, k]) / s; q[3] = (R[k, j] - R[j, k]) / s
    return np.array(q)


def pack(p, J, path, upright={}):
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
    assert len(p.v) < 65536, "too many points for this small file"
    prim = {"attributes": {"POSITION": add((p.v @ T.T).astype("f4"), "VEC3", 5126, 34962, ends=True), "NORMAL": add(np.round(np.c_[unit(p.n @ T.T), np.zeros(len(p.v))] * 127).astype("i1"), "VEC3", 5120, 34962, True), "COLOR_0": add(np.round(np.clip(p.a[:, 6:10], 0, 1) * 65535).astype("<u2"), "VEC4", 5123, 34962, True), "JOINTS_0": add(top.astype("u1"), "VEC4", 5121, 34962), "WEIGHTS_0": add(x.astype("u1"), "VEC4", 5121, 34962, True)}, "indices": add(p.f.astype("<u2").ravel(), "SCALAR", 5123, 34963), "material": 0}
    prim["targets"] = []                                             # only the points that move are kept, so seven faces cost little
    for j in range(len(K.SHAPES)):
        d = p.a[:, FACE0 + 3 * j:FACE0 + 3 * j + 3] @ T.T; i = np.where(np.abs(d).max(1) > 1e-4)[0]; i = i if len(i) else np.array([0]); a0 = add(i.astype("<u2"), "SCALAR", 5123); a1 = add(d[i].astype("<f4"), "VEC3", 5126, ends=True); x0, x1 = acc[a0], acc[a1]
        acc.append({"componentType": 5126, "count": len(p.v), "type": "VEC3", "min": np.minimum(x1["min"], 0).tolist(), "max": np.maximum(x1["max"], 0).tolist(), "sparse": {"count": len(i), "indices": {"bufferView": x0["bufferView"], "componentType": 5123}, "values": {"bufferView": x1["bufferView"]}}}); prim["targets"].append({"POSITION": len(acc) - 1})
    inv = np.tile(np.eye(4), (len(B), 1, 1)); inv[:, 3, :3] = [-at[b] for b in B]; nodes = [{"name": b, **({"extras": tall[b]} if b in tall else {}), "translation": (at[b] - (at[par[b]] if b in par else 0)).tolist(), "children": [B.index(k) for k, v in par.items() if v == b]} for b in B]; [n.pop("children") for n in nodes if not n["children"]]; anims = []
    for name, mv in FOLK["moves"].items():
        n = len(mv["turn"]); D = np.array(mv["turn"]).reshape(n, len(REC), 3, 3); go = np.array(mv["go"]) * legs; up = math.radians(upright.get(name, 0)); Q = np.zeros((n, len(REC), 4)); low = []
        for f in range(n):
            side = unit(D[f, B.index("pelvis")] @ [1, 0, 0] * [1, 0, 1]); X = np.array([[0, -side[2], side[1]], [side[2], 0, -side[0]], [-side[1], side[0], 0]])
            rise = lambda b: 0 if b[:-2] in ("thigh", "calf", "foot", "ball") or b == "pelvis" else {"spine_01": .35, "spine_02": .7, "Head": 1.25}.get(b, 1)  # noqa: E731
            R = {b: (np.eye(3) - math.sin(up * rise(b)) * X + (1 - math.cos(up * rise(b))) * X @ X) @ D[f, i] @ fit[b] for i, b in enumerate(REC)}
            for i, b in enumerate(REC): Q[f, i] = quat(R[par[b]].T @ R[b] if b in par else R[b])
            for b in sorted(REC, key=lambda b: (b != "pelvis", b)):
                def where(b): return go[f] if b == "pelvis" else where(par[b]) + R[par[b]] @ (at[b] - at[par[b]])
                if b.startswith(("foot", "ball")): low.append(where(b)[1] - at[b][1])
        go[:, 1] -= np.percentile(np.array(low).reshape(n, 4).min(1), 25)                       # his own feet on the floor, whatever the length of his legs
        for f in range(1, n): Q[f] *= np.where((Q[f] * Q[f - 1]).sum(1, keepdims=True) < 0, -1, 1)
        time = add((np.arange(n) / 24).astype("<f4"), "SCALAR", 5126, ends=True); S = [{"input": time, "output": add(go.astype("<f4"), "VEC3", 5126)}] + [{"input": time, "output": add(np.round(Q[:, i] * 32767).astype("<i2"), "VEC4", 5122, norm=True)} for i in range(len(REC))]
        anims.append({"name": name, "samplers": S, "channels": [{"sampler": 0, "target": {"node": 0, "path": "translation"}}] + [{"sampler": i + 1, "target": {"node": i, "path": "rotation"}} for i in range(len(REC))]})
    blob += b"\0" * (-len(blob) % 4); g = {"asset": {"version": "2.0", "copyright": "body: MakeHuman CC0; moves: CMU"}, "scene": 0, "scenes": [{"nodes": [0, len(B)]}], "nodes": nodes + [{"mesh": 0, "skin": 0, "name": "body"}], "meshes": [{"primitives": [prim], "weights": [0] * len(K.SHAPES), "extras": {"targetNames": list(K.SHAPES)}}], "materials": [{}], "skins": [{"joints": list(range(len(B))), "inverseBindMatrices": add(inv.reshape(-1, 16).astype("<f4"), "MAT4", 5126)}], "animations": anims}
    g["bufferViews"], g["accessors"] = views, acc; blob += b"\0" * (-len(blob) % 4); g["buffers"] = [{"byteLength": len(blob)}]; j = json.dumps(g, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); import struct
    Path(path).write_bytes(struct.pack("<4sII", b"glTF", 2, 28 + len(j) + len(blob)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(blob), b"BIN\0") + blob)
    print(path, len(p.v), "points", len(p.f), "triangles", len(blob) // 1024, "KB")


if __name__ == "__main__":
    os.makedirs(sys.argv[3], exist_ok=True)
    for n in (sys.argv[4] if len(sys.argv) > 4 else ",".join(WHO)).split(","): b = Body(sys.argv[1], sys.argv[2], n); pack({"woman": woman, "child": child, "elder": elder, "heavy": heavy}[n](b), b.J, f"{sys.argv[3]}/{n}.glb", WHO[n].get("upright", {}))
