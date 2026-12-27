"""Vesper in full: a sculpted body, a drawn face, and a costume cut from real layers. Faces +X, left is +Y, up is +Z.

pieces(body.npz) returns {"body": Piece, "face": Piece} ready to skin. Costume lines are cuts through the triangles, so they stay sharp at any distance.
"""
import math
import numpy as np
from splat import splat

INK, NAVY, DEEP, COBALT = "#0d0b1e", "#232b66", "#151a40", "#3f63dc"
CREAM, SAND, CORAL, WINE = "#f3e3c8", "#c9ad94", "#ff4a2e", "#a81f45"
GOLD, SUN, WHITE = "#ffb52e", "#ffd766", "#fff3cd"
SKIN, HAIR, HAIR2 = "#b5714a", "#1d1735", "#3a2c63"
MAP = {"pelvis": {"Hip": 1}, "Root": {"Hip": 1}, "spine_01": {"Spine1": 1}, "spine_02": {"Spine1": .45, "Spine2": .55}, "spine_03": {"Spine2": 1}, "neck_01": {"Neck": 1}, "head": {"Head": 1}}
BONES = ["Hip", "Spine1", "Spine2", "Neck", "Head"] + [f"{s}_{b}" for s in "LR" for b in ("Clavicle", "Upperarm", "Forearm", "Hand", "Thigh", "Calf", "Foot")]
for s in "lr":
    for a, b in (("clavicle", "Clavicle"), ("upperarm", "Upperarm"), ("lowerarm", "Forearm"), ("hand", "Hand"), ("thigh", "Thigh"), ("calf", "Calf"), ("foot", "Foot"), ("ball", "Foot")):
        MAP[f"{a}_{s}"] = {f"{s.upper()}_{b}": 1}
    for f in ("thumb", "index", "middle", "ring", "pinky"):
        for k in (1, 2, 3): MAP[f"{f}_0{k}_{s}"] = {f"{s.upper()}_Hand": 1}
EYES = {}                                                            # with FINGERS, each eye turns by itself: where its middle is. export3d.py makes the two bones
if __import__("os").environ.get("FINGERS"): BONES += ["L_Eye", "R_Eye"]
SHAPES = ["blink", "effort", "smile", "awe"]                         # the faces in the body file, in its own order: human() reads them
unit = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)  # noqa: E731
near = lambda u, w: (lambda p: u(p) - w, lambda p: -u(p) - w)                    # a stripe: where u is within w of nothing  # noqa: E731
ease = lambda t: (lambda x: x * x * (3 - 2 * x))(np.clip(t, 0, 1))  # noqa: E731


def rgb(h, shine=0.0):
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]); return np.array([*np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4), 1 - shine])


def normals(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); o = np.zeros_like(V)
    for k in range(3): np.add.at(o, F[:, k], n)
    return unit(o)


class Piece:
    """Points with everything they carry: a = position 3, normal 3, colour 4, then weights, then face shapes."""
    def __init__(self, a, f): self.a, self.f = a, f
    v = property(lambda s: s.a[:, :3]); n = property(lambda s: s.a[:, 3:6])

    @staticmethod
    def make(V, F, W, color, N=None, shapes=None):
        F = np.asarray(F, int); N = normals(V, F) if N is None else N
        if isinstance(W, str): w = np.zeros((len(V), len(BONES))); w[:, BONES.index(W)] = 1; W = w
        return Piece(np.concatenate([V, N, np.tile(rgb(*color) if isinstance(color, tuple) else rgb(color), (len(V), 1)), W, np.zeros((len(V), 3 * len(SHAPES))) if shapes is None else shapes], 1), F)

    def tidy(self):
        used, inv = np.unique(self.f, return_inverse=True); return Piece(self.a[used], inv.reshape(-1, 3))

    def cut(self, field):
        """Split along field = 0. Returns (inside: field < 0, outside)."""
        if isinstance(field, tuple):                                  # inside every one of them: how a stripe thinner than a triangle is cut
            inn, outs = self, []
            for f in field: inn, o = inn.cut(f); outs.append(o)
            return inn, join(*outs) if any(len(o.f) for o in outs) else outs[0]
        if not len(self.f): return self, self
        d = field(self); d = np.where(np.abs(d) < 1e-7, 1e-7, d); s = d < 0; k = s[self.f].sum(1); inn, out = [self.f[k == 3]], [self.f[k == 0]]; new, seen = [], {}; n0 = len(self.a)

        def mid(i, j):
            key = (min(i, j), max(i, j))
            if key not in seen: t = d[key[0]] / (d[key[0]] - d[key[1]]); new.append(self.a[key[0]] * (1 - t) + self.a[key[1]] * t); seen[key] = n0 + len(new) - 1
            return seen[key]
        A, B = [], []
        for t in self.f[(k == 1) | (k == 2)]:
            one = s[t].sum() == 1; i = next(q for q in range(3) if s[t[q]] == one); p, q, r = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; x, y = mid(p, q), mid(p, r); (A if one else B).append((p, x, y)); (B if one else A).extend([(x, q, r), (x, r, y)])
        a = np.concatenate([self.a, new]) if new else self.a; pack = lambda l, e: Piece(a, np.concatenate([*l, np.array(e, int).reshape(-1, 3)])).tidy()  # noqa: E731
        return pack(inn, A), pack(out, B)

    def paint(self, field, color):
        if isinstance(field, tuple):                                  # every triangle on the line is split on both sides of it, so no crack can open
            m = self
            for f in field: m = join(*m.cut(f)).weld()
            c = Piece(m.a[m.f].mean(1), np.zeros((0, 3), int)); on = np.all([f(c) < 0 for f in field], 0); i, o = Piece(m.a, m.f[on]).tidy(), Piece(m.a, m.f[~on]).tidy()
        else: i, o = self.cut(field)
        if len(i.f): i.a[:, 6:10] = rgb(*color) if isinstance(color, tuple) else rgb(color)
        return join(i, o)

    def weld(self):
        _, first, inv = np.unique(np.round(self.a, 5), axis=0, return_index=True, return_inverse=True); f = inv.reshape(-1)[self.f]; return Piece(self.a[first], f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])])

    def push(self, by):
        by = np.asarray(by(self) if callable(by) else by); self.a[:, :3] += self.n * (by[:, None] if by.ndim else by); return self

    def finer(self):
        seen, new, f = {}, [], []

        def mid(i, j):
            k = (min(i, j), max(i, j))
            if k not in seen: new.append((self.a[i] + self.a[j]) / 2); seen[k] = len(self.a) + len(new) - 1
            return seen[k]
        for p, q, r in self.f: x, y, z = mid(p, q), mid(q, r), mid(r, p); f += [(p, x, z), (x, q, y), (z, y, r), (x, y, z)]
        return Piece(np.concatenate([self.a, new]), np.array(f))

    def hem(self, deep, color):
        """Turn the open edges inward so cloth and plates have thickness."""
        e = np.concatenate([self.f[:, [0, 1]], self.f[:, [1, 2]], self.f[:, [2, 0]]]); key = np.sort(e, 1); _, i, c = np.unique(key, axis=0, return_index=True, return_counts=True); e = e[i[c == 1]]
        u, inv = np.unique(e, return_inverse=True); inv = inv.reshape(-1, 2); top, low = self.a[u].copy(), self.a[u].copy(); low[:, :3] -= low[:, 3:6] * deep; m = len(u)
        f = np.concatenate([np.stack([inv[:, 1], inv[:, 0], inv[:, 0] + m], 1), np.stack([inv[:, 1], inv[:, 0] + m, inv[:, 1] + m], 1)]); r = Piece(np.concatenate([top, low]), f); r.a[:, 6:10] = rgb(color); return join(self, r)   # the rim keeps the cloth's normals, so its ink line never tears


def join(*p):
    p = [q for q in p if len(q.f)]; n = np.cumsum([0] + [len(q.a) for q in p]); return Piece(np.concatenate([q.a for q in p]), np.concatenate([q.f + n[i] for i, q in enumerate(p)]))


def relax(V, F, times, much=.5):
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); e = np.unique(np.sort(e, 1), axis=0); V = V.copy(); deg = np.zeros(len(V)); np.add.at(deg, e[:, 0], 1); np.add.at(deg, e[:, 1], 1); much = np.asarray(much)
    for _ in range(times):
        o = np.zeros_like(V); np.add.at(o, e[:, 0], V[e[:, 1]]); np.add.at(o, e[:, 1], V[e[:, 0]]); V += (o / np.maximum(deg, 1)[:, None] - V) * (much[:, None] if much.ndim else much)
    return V


def tube(P, R, W, color, n=10, sub=1, flat=(0, 0, 1)):
    """A swept shape through points P with half sizes R = [(across, thick)]."""
    P, R = np.array(P, float), np.array(R, float); m = len(P); t = np.linspace(0, m - 1, (m - 1) * sub + 1); i = np.clip(t.astype(int), 0, m - 2); u = (t - i)[:, None]; g = lambda k: P[np.clip(k, 0, m - 1)]  # noqa: E731
    C = .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * u + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * u ** 2 + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * u ** 3); S = R[i] * (1 - u) + R[i + 1] * u
    T = unit(np.gradient(C, axis=0)); flat = np.array(flat, float); A = unit(np.cross(T, np.broadcast_to(flat, T.shape))); B = np.cross(A, T); q = np.linspace(0, 2 * math.pi, n, endpoint=False)
    V = (C[:, None] + A[:, None] * (np.cos(q)[None, :, None] * S[:, None, :1]) + B[:, None] * (np.sin(q)[None, :, None] * S[:, None, 1:])).reshape(-1, 3); k = len(C)
    F = [t for r in range(k - 1) for c in range(n) for t in ((r * n + c, r * n + (c + 1) % n, (r + 1) * n + c), (r * n + (c + 1) % n, (r + 1) * n + (c + 1) % n, (r + 1) * n + c))]; V = np.concatenate([V, C[:1], C[-1:]]); F += [(k * n, (c + 1) % n, c) for c in range(n)] + [(k * n + 1, (k - 1) * n + c, (k - 1) * n + (c + 1) % n) for c in range(n)]
    F = np.array(F); N = normals(V, F); c = V[:k * n].reshape(k, n, 3).mean(1).repeat(n, 0)
    if ((V[:k * n] - c) * N[:k * n]).sum() < 0: F = F[:, ::-1]
    return Piece.make(V, F, W, color)


def disc(o, n, r, color, W, lift=0., dome=0., inner=0., shift=(0, 0), k=36, up=(0, 0, 1), arc=None):
    n = unit(np.array(n, float)); s = unit(np.cross(up, n)); u = np.cross(n, s); rows = 5; V, F = [], []; q0, q1 = arc or (0, 2 * math.pi); m = k + 1
    for j in range(rows):
        t = inner + (1 - inner) * j / (rows - 1)
        for a in np.linspace(q0, q1, m): V.append(o + n * (lift + dome * (1 - t * t)) + (s * (math.cos(a) * t * r + shift[0]) + u * (math.sin(a) * t * r + shift[1])))
    for j in range(rows - 1):
        for i in range(k): a, b, c, d = j * m + i, j * m + i + 1, (j + 1) * m + i, (j + 1) * m + i + 1; F += [(a, c, b), (b, c, d)]
    return Piece.make(np.array(V), np.array(F), W, color, np.tile(n, (len(V), 1)))


def box(o, axes, half, W, color, edge=.35):
    """A pillow-edged block."""
    n = 7; g = np.linspace(-1, 1, n); V, F = [], []
    for ax in range(3):
        for sg in (-1, 1):
            b = len(V)
            for i in g:
                for j in g: p = np.zeros(3); p[ax] = sg; p[(ax + 1) % 3], p[(ax + 2) % 3] = i, j; q = p / np.linalg.norm(p, 5) * 1.0; V.append(o + (axes * (q * np.array(half))[:, None]).sum(0))
            for i in range(n - 1):
                for j in range(n - 1): a = b + i * n + j; t = [(a, a + n, a + 1), (a + 1, a + n, a + n + 1)]; F += t if sg > 0 else [x[::-1] for x in t]
    return Piece.make(np.array(V), np.array(F), W, color)


# ---------------------------------------------------------------- the body, warped towards a drawing
EYE = 1.50                                                            # how much larger than life the eyes are


def warp(p, J):
    p = np.array(p, float)
    for c, r, k in ((J["l-eye"], .036, EYE), (J["r-eye"], .036, EYE), (J["mouth"] + [.012, 0, -.004], .030, .94), (J["mouth"] + [.030, 0, .021], .022, .80)):
        d = p - c; t = ease(1 - np.linalg.norm(d * [.55, 1, 1.05], axis=1) / r)[:, None]; q = np.where(p[:, :1] > -.02, t, 0); p += d * q * (k - 1) * [.55, 1, 1]
    return p


SMOOTH = int(__import__('os').environ.get('SMOOTH', 14))             # above 14 the front of the chest is ironed: for a tailored coat on the heroic body

MUSCLE = float(__import__('os').environ.get('MUSCLE', 0)); TIMES = int(__import__('os').environ.get('TIMES', 20))
hands_ = lambda W, src: W[:, [i for i, b in enumerate(src) if b.split('_')[0] in ('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')]].sum(1)  # noqa: E731


def iron(V, F, low=.775, high=.985, wide=.150, size=.022):
    """Smooths the front of the chest by distance, not from point to point: the mesh is far denser at the nipples, so relax() leaves them standing as two little points."""
    N = normals(V, F); f = np.where((V[:, 0] > .02) & (V[:, 2] > low - .03) & (V[:, 2] < high + .03) & (np.abs(V[:, 1]) < wide + .02) & (N[:, 0] > -.1))[0]; P = V[f, 1:]
    A = np.zeros(len(V)); a = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); [np.add.at(A, F[:, k], a) for k in range(3)]
    D = ((P[:, None] - P[None]) ** 2).sum(2); G = np.exp(-D / (2 * size ** 2)) * A[f][None]; G /= G.sum(1, keepdims=True)
    q = np.stack([G @ V[f, 0], G @ P[:, 0], G @ P[:, 1]], 1); slope = np.stack([(G * (P[None, :, k] - q[:, None, k + 1])).dot(V[f, 0]) / ((G * (P[None, :, k] - q[:, None, k + 1]) ** 2).sum(1) + 1e-9) for k in (0, 1)], 1)
    x = q[:, 0] + (slope * (P - q[:, 1:])).sum(1)                     # the plane that fits what is around it
    t = ease(np.minimum(np.minimum((P[:, 1] - low) / .03, (high - P[:, 1]) / .03), np.minimum((wide - np.abs(P[:, 0])) / .03, (N[f, 0] + .1) / .4)))
    V = V.copy(); V[f, 0] += (x - V[f, 0]) * t; return V


def plain_chest(V, F, wide=1.):
    """Clothes hide a body: the front of the chest becomes one plain curved surface. wide: how much wider than the first Vesper he is."""
    N = normals(V, F)
    on = (V[:, 0] > .012) & (N[:, 0] > .15) & (V[:, 2] > .775) & (V[:, 2] < .985) & (np.abs(V[:, 1]) < .125 * wide); y, z = V[:, 1] / (.12 * wide), (V[:, 2] - .88) / .1
    B = np.stack([np.ones_like(y), z, z * z, y * y, y * y * z, y ** 4], 1); k = np.linalg.lstsq(B[on], V[on, 0], rcond=None)[0]; edge = np.minimum(np.minimum((V[:, 2] - .775) / .03, (.985 - V[:, 2]) / .03), np.minimum((.125 * wide - np.abs(V[:, 1])) / .03, (N[:, 0] - .15) / .25))
    t = np.where(on, ease(edge), 0.); V = V.copy(); V[:, 0] += (B @ k - V[:, 0]) * t; return iron(relax(V, F, 6, .5 * t), F) if SMOOTH > 14 else relax(V, F, 14, .5 * np.maximum(t, np.where(on, .5, 0)))


FINGERS = None                                                       # a dict here gives him finger joints: human() fills it, export3d.py uses it


def human(path):
    fingers = FINGERS
    d = dict(np.load(path)); SHAPES[:] = [k[5:] for k in d if k.startswith("body_") and k[5:] not in "vfw"]; d = {k: x * .99 if k == "joint_at" or k.endswith("_v") or k.split("_")[-1] in SHAPES else x for k, x in d.items()}; J = dict(zip([str(x) for x in d["joints"]], d["joint_at"])); src = [str(b) for b in d["bones"]]; M = np.zeros((len(src), len(BONES)))
    for i, b in enumerate(src):
        for k, w in MAP.get(b, {}).items(): M[i, BONES.index(k)] = w
    parts = {}
    for k in ("body", "lash"):
        V, W = d[k + "_v"].astype(float), d[k + "_w"].astype(float); W /= W.sum(1, keepdims=True) + 1e-9
        if k == "body":                                              # hands: their left closes, their right stays open
            for s, much in (("l", 46), ("r", 13)) if fingers is None else (("l", 6), ("r", 6)):   # with joints of their own they start open, and a pose closes them
                hand = J[f"{s}-hand"]; sg = 1 if s == "l" else -1; along = unit(J[f"{s}-finger-3-1"] - hand); across = unit(J[f"{s}-finger-2-1"] - J[f"{s}-finger-5-1"]); palm = unit(np.cross(along, across)) * sg; axis = unit(np.cross(along, palm)); base = {}
                for f, name in enumerate(("thumb", "index", "middle", "ring", "pinky"), 1):
                    R, T = np.eye(3), np.zeros(3)
                    for j in (1, 2, 3):
                        a = math.radians(much * ((.35, .5, .6)[j - 1] if f == 1 else (.9, 1.25, 1)[j - 1])); x = axis if f > 1 else unit(axis * .5 + along * .85 * sg * 0 + palm * .0 + across * .0 + axis * .5); K = np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]]); r = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
                        o = J[f"{s}-finger-{f}-{j}"]; T = R @ (o - r @ o) + T; R = R @ r; base[src.index(f"{name}_0{j}_{s}")] = (R.copy(), T.copy())
                w = W; out = V * (1 - w[:, list(base)].sum(1, keepdims=True))
                for b, (R, T) in base.items(): out += (V @ R.T + T) * w[:, b:b + 1]
                V = out; big = w[:, [i for i, b in enumerate(src) if b.endswith('_' + s) and b.split('_')[0] in ('hand', 'thumb', 'index', 'middle', 'ring', 'pinky')]].sum(1, keepdims=True); grow = .17 if fingers is None else -.02; V = V + (V - hand) * grow * big   # with real fingers the hand has its real size: a ninth of his height
                if fingers is not None:                              # where the knuckles are after all that, and whose finger each point is
                    for f, name in enumerate(("thumb", "index", "middle", "ring", "pinky"), 1):
                        for j in (1, 2, 3):
                            o = J[f"{s}-finger-{f}-{j}"]; R, T = base[src.index(f"{name}_0{j}_{s}")]; o = R @ o + T; fingers[f"{s}{name}{j}"] = warp((o + (o - hand) * grow)[None], J)[0]
                    fingers[f"{s}on"] = {f"{name}{j}": W[:, src.index(f"{name}_0{j}_{s}")] for name in ("thumb", "index", "middle", "ring", "pinky") for j in (1, 2, 3)}; fingers[f"{s}all"] = big[:, 0]
            if MUSCLE:                                               # what makes a muscle, its rise and the furrow beside it, a good deal deeper: painted in flat tones, a real one is too shallow to be seen
                z = V[:, 2]; arm_ = W[:, [i for i, b in enumerate(src) if b.split('_')[0] in ('upperarm', 'lowerarm')]].sum(1); on = np.maximum(np.clip(arm_ * 1.5, 0, 1) * ease((.965 - z) / .07), .4 * ease((z - .78) / .05) * ease((.955 - z) / .05)) * (1 - np.clip(hands_(W, src) * 2, 0, 1)); V = V + (V - relax(V, d['body_f'], TIMES, .6 * on)) * (MUSCLE * on)[:, None]   # arms and back. At the shoulder, the belt and the boots the coat tears
            V = plain_chest(V, d['body_f'], 1 if SMOOTH == 14 else 1.25)
        w = W @ M; w /= w.sum(1, keepdims=True) + 1e-9; Q = warp(V, J)
        if k == "body" and fingers is not None: fingers["at"] = Q
        shapes = np.concatenate([warp(V + d[f"{k}_{s}"], J) - Q for s in SHAPES], 1); parts[k] = Piece.make(Q, d[k + "_f"], w, SKIN, None, shapes)
    parts["ball"] = np.linalg.norm(d["eyeL_v"] - d["eyeL_v"].mean(0), axis=1).max(); parts["eye0"] = d["eyeL_v"].mean(0)
    return parts, J


def eye(c, r, side, bone="Head"):
    """A drawn eye, the same on both sides: warm brown and large, a shadow under the lid, and two sparks. Shine .4 tells the shader to leave these colours alone."""
    look = unit(np.array([1, .02 * side, 0.])); s = unit(np.cross([0, 0, 1], look)); u = np.cross(look, s); q = np.linspace(0, 2 * math.pi, 41); out = []

    def ring(a0, a1, color, n=5):
        V = [c + r * (look * math.cos(a) + (s * math.cos(t) + u * math.sin(t)) * math.sin(a)) for a in np.radians(np.linspace(a0, a1, n)) for t in q]; m = len(q); F = [t for j in range(n - 1) for i in range(m - 1) for t in ((j * m + i, (j + 1) * m + i, j * m + i + 1), (j * m + i + 1, (j + 1) * m + i, (j + 1) * m + i + 1))]; V = np.array(V); return Piece.make(V, np.array(F), bone, color, unit(unit(V - c) + look * 2.2))
    iris = ring(15, 34, ("#8a4526", .4)).paint(lambda p: p.v[:, 2] - c[2] + r * .16, ("#c9793c", .4)).paint(lambda p: r * .26 - p.v[:, 2] + c[2], ("#4b2018", .4)); white = ring(37, 100, ("#fffaf2", .4), n=12).paint(lambda p: -(p.v[:, 2] - c[2] - r * .42), ("#d9c6cf", .4)); out += [ring(0, 15, INK), iris, ring(34, 37, "#2a1020"), white]
    for y, z, k in ((.22, .24, .17), (-.20, -.24, .08)): d = unit(look + s * y + u * z); out.append(disc(c + d * r * 1.012, d, r * k, ("#ffffff", .4), bone, k=14))
    return join(*out)


def pieces(path):
    P, J = human(path); body = P["body"]; g = lambda n: J[n]  # noqa: E731
    w = lambda p, *b: p.a[:, [10 + BONES.index(x) for x in b]].sum(1)  # noqa: E731

    def arm(p, s):                                                    # how far down the arm: 0 shoulder, 1 elbow, 2 wrist; and the angle around it
        a, b, c = g(f"{s}-shoulder"), g(f"{s}-elbow"), g(f"{s}-hand"); t = ((p.v - a) @ (b - a)) / ((b - a) @ (b - a)); u = ((p.v - b) @ (c - b)) / ((c - b) @ (c - b)); t = np.where(u > 0, np.maximum(1 + u, t if False else 1 + u), np.minimum(t, 1)); ax = unit(c - a); e1 = unit(np.cross(ax, [0, 0, 1])); e2 = np.cross(ax, e1); near = np.where(t[:, None] < 1, a + (b - a) * t[:, None], b + (c - b) * (t[:, None] - 1)); r = p.v - near; return t, np.arctan2(r @ e2, r @ e1)
    S = {s: {"arm": w(body, *[f"{s}_{b}" for b in ("Upperarm", "Forearm", "Hand")])} for s in "LR"}
    face_center = np.array([J["mouth"][0], 0, J["l-eye"][2]])
    # head: front half is the drawing, the rest is skin and shaved hair
    head, rest = body.cut(lambda p: -(p.v[:, 2] - 1.004 - np.clip(.02 - p.v[:, 0], 0, .03) * 0.)); front, back = head.cut(lambda p: -(p.v[:, 0] - J["head"][0] - .004 + np.clip(1.05 - p.v[:, 2], 0, 1) * .3))
    line = lambda p: J["l-eye"][2] + .036 - np.clip(p.v[:, 0] - .045, -1, 0) * .15 - .030 * ease((J["head"][0] + .018 - p.v[:, 0]) / .05) - .055 * ease((J["head"][0] - .032 - p.v[:, 0]) / .03)  # noqa: E731
    ears = lambda p: np.abs(p.v[:, 1]) > .0665  # noqa: E731
    back = back.paint(lambda p: np.where(ears(p), .01, line(p) - p.v[:, 2]), HAIR)
    for dz in (.0, .012):                                             # two lines of light shaved into the side
        back = back.paint(lambda p: np.where(ears(p) | (np.abs(p.v[:, 1]) < .03), .01, np.abs(p.v[:, 2] - (J["l-eye"][2] + .030 + dz + (J["head"][0] - p.v[:, 0]) * .22)) - .0016), (SUN, 1))
    out = [back]
    # ---- the suit
    suit = rest; suit.a[:, 6:10] = rgb(NAVY); suit = suit.paint(lambda p: -(p.v[:, 2] - .985 + np.clip(p.v[:, 0], 0, 1) * .25), SKIN)
    leg = lambda p, s: (g(f"{s}-upper-leg"), g(f"{s}-knee"), g(f"{s}-ankle"))  # noqa: E731

    def round_leg(p):
        out_ = np.zeros(len(p.v))
        for s, sg in (("l", 1), ("r", -1)):
            a, b, c = leg(p, s); z = p.v[:, 2]; t = np.clip((a[2] - z) / (a[2] - b[2]), -1, 1)[:, None]; u = np.clip((b[2] - z) / (b[2] - c[2]), 0, 1)[:, None]; ax = np.where(z[:, None] > b[2], a + (b - a) * t, b + (c - b) * u); r = p.v - ax; on = p.v[:, 1] * sg > 0; out_ = np.where(on, np.arctan2(r[:, 1] * sg, r[:, 0] + .006), out_)
        return out_
    low = lambda p: p.v[:, 2] < .80  # noqa: E731
    notarm = lambda p: w(p, "L_Upperarm", "L_Forearm", "L_Hand", "R_Upperarm", "R_Forearm", "R_Hand") < .3  # noqa: E731
    stripe = lambda half: (lambda p: np.where(low(p) & notarm(p), np.abs(round_leg(p) - 1.62 - .35 * np.clip(p.v[:, 2] - .62, 0, .2) / .2) - half * (1 + 1.3 * ease((p.v[:, 2] - .55) / .14)), 1))  # noqa: E731
    suit = suit.paint(stripe(.62), (GOLD, .8)).paint(stripe(.53), COBALT)
    inner = lambda p: np.where((p.v[:, 2] < .66) & notarm(p), np.abs(np.abs(round_leg(p)) - 0) * 0 + np.where(p.v[:, 1] * 1 != 0, -np.cos(round_leg(p) + 1.75) * -1 - -.62 * -1, 1), 1)  # noqa: E731
    suit = suit.paint(lambda p: np.where((p.v[:, 2] < .67) & notarm(p), .55 + np.sin(round_leg(p)) * 1 + 0, 1), DEEP)       # darker inside the legs
    # their right arm is light, veined with brighter light; their left hand is gloved
    lit, suit = suit.cut(lambda p: np.where(w(p, "R_Upperarm", "R_Forearm", "R_Hand") > .2, .30 + .06 * np.sin(arm(p, "r")[1] * 5) - arm(p, "r")[0], 1)); lit.a[:, 6:10] = rgb(GOLD, 1); pts = np.random.default_rng(4).random((46, 2)) * [2.7, 1]

    def veins(p):
        t, q = arm(p, "r"); q = q / (2 * math.pi) + .5; D = np.stack([np.hypot((t - a) * 1.0, (((q - b + .5) % 1) - .5) * 1.5) for a, b in pts]); D.sort(0); return D[1] - D[0] - .035
    lit = lit.paint(veins, (WHITE, 1)); out += [lit]
    for a, b in ((1.18, 1.27), (1.36, 1.42), (1.80, 1.95)):           # wraps that keep it from burning
        out.append(lit.cut(near(lambda p: arm(p, "r")[0] - (a + b) / 2 - .02 * np.sin(arm(p, "r")[1] * 2), (b - a) / 2))[0].push(.0055)); out[-1].a[:, 6:10] = rgb(DEEP); out[-1] = out[-1].hem(.004, INK)
    suit = suit.paint(lambda p: np.where(w(p, "L_Hand") > .4, -1., 1.), INK)
    # ---- loose layers are the body, smoothed and grown
    V = relax(body.v, body.f, 26, .55 * (1 - ease((body.v[:, 2] - 1.0) / .02))); loose = Piece(body.a.copy(), body.f); loose.a[:, :3] = V; loose.a[:, 3:6] = normals(V, body.f)
    trunk = lambda p: w(p, "Hip", "Spine1", "Spine2", "Neck", "L_Clavicle", "R_Clavicle", "L_Upperarm", "R_Upperarm", "L_Forearm")  # noqa: E731
    hem_z = lambda p: .800 - .022 * ease(-p.v[:, 0] / .05) + .012 * ease(p.v[:, 0] / .05)  # noqa: E731
    opening = lambda p: np.where(p.v[:, 0] > .0, .009 + .052 * ease((p.v[:, 2] - .81) / .15), -1)  # noqa: E731
    left = lambda p: w(p, "L_Upperarm", "L_Forearm", "L_Hand") > .25  # noqa: E731
    right = lambda p: w(p, "R_Upperarm", "R_Forearm", "R_Hand") > .25  # noqa: E731

    def coat(p, grow=0.):
        d = np.maximum(hem_z(p) - p.v[:, 2], p.v[:, 2] - .992); d = np.maximum(d, opening(p) - np.abs(p.v[:, 1])); d = np.where(left(p), arm(p, "l")[0] - 1.42, d); torn = .34 + .05 * np.sin(arm(p, "r")[1] * 4) + .035 * np.sin(arm(p, "r")[1] * 9 + 1); d = np.where(right(p), (arm(p, "r")[0] - torn) * .1, d); return d
    jacket = loose.cut(lambda p: np.where((p.v[:, 2] > .70) & (p.v[:, 2] < 1.01), 0., 1.) - .5)[0].cut(coat)[0].push(lambda p: .0145 + .006 * ease((.86 - p.v[:, 2]) / .06) * ~left(p) * ~right(p) - .004 * left(p)); jacket.a[:, 3:6] = normals(jacket.v, jacket.f); jacket.a[:, 6:10] = rgb(CREAM)
    body_part = lambda p: ~left(p) & ~right(p)  # noqa: E731
    jacket = jacket.paint(lambda p: np.where(body_part(p), p.v[:, 2] - hem_z(p) - .017, 1), CORAL).paint(lambda p: np.where(body_part(p) & (p.v[:, 0] > 0), np.abs(p.v[:, 1]) - opening(p) - .013, 1), CORAL)
    jacket = jacket.paint(near(lambda p: np.where(left(p), arm(p, "l")[0] - .60, 1), .075), CORAL).paint(near(lambda p: np.where(left(p), arm(p, "l")[0] - .60, 1), .030), CREAM).paint(near(lambda p: np.where(left(p), arm(p, "l")[0] - 1.36, 1), .05), CORAL)
    jacket = jacket.paint(lambda p: np.where(body_part(p) & (p.v[:, 0] < -.02), np.hypot(p.v[:, 1], p.v[:, 2] - .888) - .044, 1), CORAL).paint(lambda p: np.where(body_part(p) & (p.v[:, 0] < -.02), np.hypot(p.v[:, 1] - .010, p.v[:, 2] - .895) - .036, 1), DEEP)
    out.append(jacket.hem(.012, WINE))
    hidden = suit.cut(lambda p: np.where(w(p, "L_Hand") > .3, 1, coat(p) + np.where(left(p) | right(p), .04, .012)))[1]
    # chest: the eclipse, with rays that run down the suit
    c0 = np.array([0, 0, .888])
    chest = lambda p: (p.v[:, 0] > .02) & body_part(p) & (p.v[:, 2] > .68)  # noqa: E731
    hidden = hidden.paint(near(lambda p: np.where(chest(p) & (p.v[:, 2] < .845), p.v[:, 1], 1), .0024), (GOLD, 1))
    for y0, k in ((.017, .30), (.030, .55)):
        for sg in (1, -1): hidden = hidden.paint(near(lambda p: np.where(chest(p) & (p.v[:, 2] < .835 - y0) & (p.v[:, 2] > .735), p.v[:, 1] * sg - y0 - (.83 - p.v[:, 2]) * k * .35, 1), .0016), (GOLD, .8))
    foot_z = .205; hidden = hidden.cut(lambda p: np.where(notarm(p), foot_z - .03 - p.v[:, 2], -1))[0]; out.append(hidden)
    Z = splat(suit.v, suit.f, (0, 1, 0), (0, 0, 1), (-.05, .05, .84, .94), 60)[0]; x0 = np.median(Z[28:36, 26:34]) + .006
    o = np.array([x0, 0, .888]); out += [disc(o, (1, 0, .10), .026, (GOLD, 1), "Spine2", dome=.004), disc(o, (1, 0, .10), .0205, INK, "Spine2", lift=.0035, dome=.003, shift=(.0035, .0028)), disc(o, (1, 0, .10), .031, CREAM, "Spine2", lift=-.002, inner=.86)]
    # ---- a high collar
    q = np.radians(np.linspace(48, 312, 45)); V = []; rows = 7
    for side in (0, 1):
        for j in range(rows):
            t = j / (rows - 1); r = 1 + .30 * t ** 1.5 - .07 * side
            for a in q: back_ = .5 - .5 * math.cos(a); V.append([J["neck"][0] - .004 + math.cos(a) * .050 * r, math.sin(a) * .049 * r, .972 + t * (.030 + .026 * back_) - .012 * math.cos(a)])
    m = len(q); F = [t if s == 0 else t[::-1] for s in (0, 1) for j in range(rows - 1) for i in range(m - 1) for b in [s * rows * m + j * m + i] for t in ((b, b + 1, b + m), (b + 1, b + m + 1, b + m))]; e = (rows - 1) * m; F += [t for i in range(m - 1) for t in ((e + i, e + i + 1, e + rows * m + i), (e + i + 1, e + rows * m + i + 1, e + rows * m + i))]
    F += [t for i, fl in ((0, 0), (m - 1, 1)) for j in range(rows - 1) for x in [((j * m + i, (j + 1) * m + i, (rows + j) * m + i), ((j + 1) * m + i, (rows + j + 1) * m + i, (rows + j) * m + i))] for t in (x if fl else [y[::-1] for y in x])]; V = np.array(V); W = np.zeros((len(V), len(BONES))); W[:, BONES.index("Neck")] = .55; W[:, BONES.index("Spine2")] = .45
    col = Piece.make(V, np.array(F), W, CREAM); col.a[rows * m:, 6:10] = rgb(CORAL); out.append(col.paint(lambda p: -(p.v[:, 2] - .994 - .026 * (.5 - (p.v[:, 0] - J["neck"][0]) / .12) - .008), CORAL))
    # ---- mantle: where the cape hangs
    mantle = loose.cut(lambda p: np.where(notarm(p) | True, np.maximum(np.maximum(.925 + .10 * np.clip(p.v[:, 0] + .01, 0, 1) - p.v[:, 2], p.v[:, 2] - .995), np.maximum(np.abs(p.v[:, 1]) - .132, p.v[:, 0] - .022)), 1))[0]; mantle.push(.0235); mantle.a[:, 3:6] = normals(mantle.v, mantle.f); mantle.a[:, 6:10] = rgb(DEEP)
    edge = lambda p: np.maximum(.925 + .10 * np.clip(p.v[:, 0] + .01, 0, 1) + .006 - p.v[:, 2], 0) * -1  # noqa: E731
    out.append(mantle.hem(.006, GOLD))
    for s in (1, -1): out += [disc(np.array([.036, s * .074, .952]), (.75, s * .22, .62), .0125, (GOLD, 1), "Spine2", dome=.005, lift=.006, k=20), disc(np.array([.036, s * .074, .952]), (.75, s * .22, .62), .0155, INK, "Spine2", lift=.0045, k=20)]
    # ---- shoulder guard and gauntlet, their left
    guard = loose.cut(lambda p: np.where(w(p, "L_Clavicle", "L_Upperarm", "Spine2") > .5, np.linalg.norm((p.v - g("l-shoulder") - [-.002, .022, .020]) * [1, 1, 1], axis=1) - .052, 1))[0].push(.027); guard.a[:, 6:10] = rgb(COBALT)
    guard = guard.paint(lambda p: -(np.linalg.norm(p.v - g("l-shoulder") - [-.002, .034, .032], axis=1) - .046), CREAM); out.append(guard.hem(.014, INK))
    gl = body.cut(lambda p: np.where(w(p, "L_Forearm", "L_Hand") > .4, np.abs(arm(p, "l")[0] - 1.69) - .27, 1))[0].push(lambda p: .013 + .008 * ease((1.62 - arm(p, "l")[0]) / .18)); gl.a[:, 6:10] = rgb(NAVY); gl.a[:, 3:6] = normals(gl.v, gl.f)
    gl = gl.paint(lambda p: np.abs(((arm(p, "l")[1] + 1.1 + math.pi) % (2 * math.pi)) - math.pi) - .85, COBALT).paint(lambda p: np.abs(np.abs(((arm(p, "l")[1] + 1.1 + math.pi) % (2 * math.pi)) - math.pi) - .85) - .07, (GOLD, 1)).paint(lambda p: arm(p, "l")[0] - 1.475, CREAM).paint(lambda p: 1.915 - arm(p, "l")[0], CREAM); gl.a[:, 6:10] = gl.a[:, 6:10]; out.append(gl.hem(.011, INK))
    # ---- belt, buckle, pouches, thigh strap
    band = lambda z0, z1, by, col, side=None, tilt=0.: loose.cut(lambda p: np.where(notarm(p) & (True if side is None else p.v[:, 1] * side > 0), np.maximum(z0 - p.v[:, 2] - tilt * p.v[:, 1], p.v[:, 2] + tilt * p.v[:, 1] - z1), 1))[0]  # noqa: E731
    bl = Piece(body.a.copy(), body.f).cut(lambda p: np.where(notarm(p), np.maximum(.704 - p.v[:, 2] - .10 * p.v[:, 1], p.v[:, 2] + .10 * p.v[:, 1] - .726), 1))[0].push(.0075); bl.a[:, 6:10] = rgb(INK); out.append(bl.hem(.007, INK))
    Z = splat(body.v, body.f, (0, 1, 0), (0, 0, 1), (-.03, .03, .70, .73), 40)[0]; xb = np.median(Z[:, 16:24]) + .009; ob = np.array([xb, 0, .715]); out += [box(ob, np.eye(3), (.006, .021, .0145), "Hip", CREAM), disc(ob, (1, 0, 0), .0095, (GOLD, 1), "Hip", lift=.0062, k=20), disc(ob, (1, 0, 0), .0070, INK, "Hip", lift=.0068, shift=(.0014, .0010), k=20)]
    for y, x, z in ((-.094, .022, .700), (-.104, -.020, .700), (.096, .020, .694)): n = unit(np.array([x * 1.6, y, 0])); out.append(box(np.array([x, y, z]), np.stack([n, np.cross([0, 0, 1], n), [0, 0, 1]]), (.0115, .0175, .021), "Hip", NAVY)); out.append(box(np.array([x, y, z + .012]) + n * .002, np.stack([n, np.cross([0, 0, 1], n), [0, 0, 1]]), (.0125, .0185, .010), "Hip", CORAL))
    st = Piece(body.a.copy(), body.f).cut(near(lambda p: np.where((p.v[:, 1] < 0) & notarm(p), p.v[:, 2] - .555 - .22 * (p.v[:, 1] + .08), 1), .0115))[0].push(.0085); st.a[:, 6:10] = rgb(CORAL); out.append(st.hem(.005, INK))
    # ---- knees and boots
    for s, sg in (("l", 1), ("r", -1)):
        S_ = s.upper(); kn = g(f"{s}-knee"); pad = Piece(body.a.copy(), body.f).cut(lambda p: np.where((p.v[:, 0] > kn[0] - .012) & (p.v[:, 1] * sg > 0) & notarm(p), np.maximum(np.abs(p.v[:, 1] - kn[1]) / .036 + np.abs(p.v[:, 2] - kn[2] - .004) / .058 - 1, np.abs(p.v[:, 1] - kn[1]) / .029 - 1) * .03, 1))[0].push(.0115); pad.a[:, 6:10] = rgb(CREAM); pad = pad.paint(lambda p: (np.abs(p.v[:, 1] - kn[1]) / .036 + np.abs(p.v[:, 2] - kn[2] - .004) / .058 - .52) * .03, CORAL); out.append(pad.hem(.010, INK))
        ft = Piece(body.a.copy(), body.f).cut(lambda p: np.where((p.v[:, 1] * sg > 0) & notarm(p), p.v[:, 2] - foot_z, 1))[0]; V = relax(ft.v, ft.f, 14, .5 * ease((.085 - ft.v[:, 2]) / .04) + .12); V[:, 2] = np.maximum(V[:, 2], .012); ft.a[:, :3] = V; ft.a[:, 3:6] = normals(V, ft.f); toe = ease((V[:, 0] - .06) / .06)
        ft.a[:, :3] += ft.n * (.0125 + .006 * toe + .010 * ease((V[:, 2] - .14) / .06))[:, None]; ft.a[:, 2] = np.maximum(ft.a[:, 2], .014); ft.a[:, 3:6] = normals(ft.v, ft.f); ft.a[:, 6:10] = rgb(CREAM); b = ft; an = g(f"{s}-ankle")
        b = b.paint(lambda p: -(p.v[:, 2] - .176), CORAL).paint(near(lambda p: p.v[:, 2] - .176, .0024), INK).paint(lambda p: np.where(p.v[:, 0] > an[0] + .066, p.v[:, 2] - .060, 1), CORAL).paint(lambda p: np.where(p.v[:, 0] < an[0] - .012, p.v[:, 2] - .075, 1), COBALT)
        b = b.paint(lambda p: np.where((p.v[:, 0] > an[0] + .010) & (p.v[:, 2] < .165), np.abs(p.v[:, 1] - an[1] - (p.v[:, 0] - an[0]) * .12 * sg) - .014, 1), NAVY)
        for z in (.070, .094, .118, .142): b = b.paint((*near(lambda p: np.where(p.v[:, 0] > an[0] + .012, p.v[:, 2] + (p.v[:, 0] - an[0]) * .42 - z - .012, 1), .0036), *near(lambda p: np.where(p.v[:, 0] > an[0] + .012, p.v[:, 1] - an[1] - (p.v[:, 0] - an[0]) * .12 * sg, 1), .017)), WHITE)
        b = b.cut(lambda p: .021 - p.v[:, 2])[0]
        out.append(b.hem(.012, INK)); low_ = b.v[b.v[:, 2] < .040][:, :2]; c = low_.mean(0); a = np.linspace(0, 2 * math.pi, 48, endpoint=False); D = np.stack([np.cos(a), np.sin(a)], 1); sup = (low_ @ D.T).max(0); H = []
        for i in range(48): d1, d2 = D[i], D[(i + 1) % 48]; H.append(np.linalg.solve(np.stack([d1, d2]), [sup[i], sup[(i + 1) % 48]]))
        H = np.array(H); H = (H + np.roll(H, 1, 0) + np.roll(H, -1, 0)) / 3; lv = [(0, 1.02, CREAM), (.007, 1.07, CREAM), (.0071, 1.075, (GOLD, 1)), (.0125, 1.075, (GOLD, 1)), (.0126, 1.07, CREAM), (.026, 1.05, CREAM), (.031, .97, CREAM)]
        V = np.array([[*(c + (h - c) * k), z + .012 * ease((h[0] - c[0] - .055) / .04) * (z < .02)] for z, k, _ in lv for h in H] + [[*c, .002], [*c, .033]]); n = 48; F = [t for j in range(len(lv) - 1) for i in range(n) for t in ((j * n + i, j * n + (i + 1) % n, (j + 1) * n + i), (j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))] + [(len(V) - 2, (i + 1) % n, i) for i in range(n)] + [(len(V) - 1, (len(lv) - 1) * n + i, (len(lv) - 1) * n + (i + 1) % n) for i in range(n)]
        so = Piece.make(V, np.array(F), f"{S_}_Foot", CREAM)
        for j, (_, _, co) in enumerate(lv): so.a[j * n:(j + 1) * n, 6:10] = rgb(*co) if isinstance(co, tuple) else rgb(co)
        out.append(so)
    # ---- hair, eyes, lashes
    out.append(hair(J, head)); out.append(rings(J, back)); r = P["ball"] * EYE * .97
    for s, sg in (("l", 1), ("r", -1)): c = P["eye0"] * [1, sg, 1]; out.append(eye(c - [r - P["ball"] * 1.12, 0, 0], r, sg))
    lash = P["lash"].cut(lambda p: J['l-eye'][2] - .0015 - p.v[:, 2])[0]; lash.push(.0007); lash.f = np.concatenate([lash.f, lash.f[:, ::-1]])
    print("triangles", [len(p.f) for p in out])
    # a drawn face is lit like one smooth shape: creases that the anatomy adds never reach the shading
    front = front.weld(); v = front.v; e = J["l-eye"]; under = np.minimum(1, np.maximum(0, 1 - np.hypot((np.abs(v[:, 1]) - abs(e[1])) / .026, (v[:, 2] - e[2] + .024) / .013)) * 2.2); front.a[:, :3] = relax(v, front.f, 40, .5 * under)
    c = np.array([J["head"][0] - .004, 0, e[2] - .012]); ball = unit((front.v - c) * [1 / .080 ** 2, 1 / .066 ** 2, 1 / .100 ** 2]); own = normals(front.v, front.f); nose = np.clip(1 - np.hypot(front.v[:, 1] / .016, (front.v[:, 2] - e[2] + .028) / .024), 0, 1)[:, None]; keep = ease((front.v[:, 2] - e[2] + .088) / .022)[:, None]; k = (.84 - .30 * nose) * keep; front.a[:, 3:6] = unit(ball * k + own * (1 - k))
    front.a[:, 10 + len(BONES):] *= ease((front.v[:, 2] - front.v[:, 2].min() - .002) / .022)[:, None]                                  # moods fade out before the neck, so no seam opens
    print("eye", (J["l-eye"] * 1000).round(1), "mouth", (J["mouth"] * 1000).round(1), "chin", (front.v[:, 2].min() * 1000).round(1))
    return {"body": join(*out).weld().tidy(), "face": front.tidy(), "lash": lash.weld().tidy(), "beard": beard(front, J).tidy()}, J


def beard(front, J):
    """Short and trimmed: a thin raised layer cut from the face itself, so it moves with every mood. It thins to nothing at its edge."""
    z0 = J["l-eye"][2]                                                # everything hangs from the eyes: lips .050 below, chin .085 below

    def field(p):                                                     # under 0 = bearded
        x, y, z = p.v[:, 0], np.abs(p.v[:, 1]), p.v[:, 2] - z0
        cheek = np.interp(x, [.036, .047, .053, .066, .082, .100], [.030, .016, -.030, -.044, -.050, -.053]); lip = -.0378 - .0060 * (y / .026) ** 2
        top = np.maximum(cheek, np.where(y < .030, lip - np.clip(y - .025, 0, 1) * 2.4, -1)); low = -.087 + np.clip(.090 - x, 0, 1) * .62
        mouth = .0102 * (1 - np.hypot(y / .0215, (z + .0502) / .0088)); patch = np.where(z < -.0575, .0050 - y, -1) * .6     # clear lips, with a small patch under them
        return np.maximum(np.maximum(z - top, low - z), np.minimum(mouth, -patch))
    b = front.cut(field)[0]; b.a[:, 3:6] = unit(normals(b.v, b.f) * .5 + b.n * .5); b.push(lambda p: .0011 + .0028 * ease(-field(p) / .006)); return b


def rings(J, back):
    """A gold hoop in each ear and a stud above the left one."""
    out = []
    for sg in (1, -1):
        v = back.v[(back.v[:, 2] < J["l-eye"][2] + .02) & (back.v[:, 2] > J["l-eye"][2] - .06)]; v = v[v[:, 1] * sg > (v[:, 1] * sg).max() - .012]; lobe = v[np.argsort(v[:, 2])[:12]].mean(0); print("lobe", (lobe * 1000).round(1)); o = lobe + [.001, sg * .0035, -.0072]; side = unit(np.array([.80, sg * .60, 0]))
        q = np.linspace(0, 2 * math.pi, 15); out.append(tube([o + side * math.cos(t) * .0096 + np.array([0, 0, 1]) * math.sin(t) * .0104 for t in q], [(.0022, .0022)] * 15, "Head", (SUN, .75), n=7, sub=2, flat=np.cross(side, [0, 0, 1])))
        if sg > 0: out.append(disc(lobe + [.002, .0035, .012], [.35, 1, 0], .0028, (SUN, .75), "Head", lift=.001, dome=.0022, k=14))
    return join(*out)


def hair(J, head):
    """Soft rounded locks, close at the sides, with a fringe over the forehead and one streak that shines."""
    top = J["head-2"][2]; x0 = J["head"][0]; H = head.v; rng = np.random.default_rng(3); W, out = "Head", []

    def scalp(x, y):                                                 # height of the skull there
        d = np.hypot(H[:, 0] - x, H[:, 1] - y) + (H[:, 2] < J["l-eye"][2] + .015) * 9; i = np.argsort(d)[:4]; k = 1 / (d[i] + 1e-4); return (H[i, 2] * k).sum() / k.sum()
    mid = np.array([x0 - .004, 0, J["l-eye"][2] + .012]); rows = [(.034, 7, .034, 1.25), (.018, 8, .042, 1.35), (.000, 8, .046, 1.32), (-.020, 8, .046, 1.2), (-.040, 7, .042, 1.0), (-.058, 6, .034, .8), (-.072, 4, .024, .62)]
    round_ = lambda P, wd, c, sub=3: tube(P, [(wd * .92, wd * .74), (wd * 1.0, wd * .80), (wd * .86, wd * .70), (wd * .58, wd * .48), (wd * .24, wd * .20)], W, c, n=8, sub=sub, flat=(.3, 0, 1))  # noqa: E731
    shine = lambda t, y: t.paint(lambda p: np.where((p.n[:, 2] > .55), .75 - p.n[:, 2] - .15 * np.sin(p.v[:, 0] * 160 + y * 300), 1), HAIR2)  # noqa: E731
    for r, (dx, n, half, big) in enumerate(rows):                    # soft rounded locks standing off the skull, each leaning over its own way
        for i in range(n):
            y = (i / (n - 1) * 2 - 1) * half + (rng.random() - .5) * .006; x = x0 + dx * (1 - .25 * (y / .05) ** 2) + (rng.random() - .5) * .006; p0 = np.array([x, y, scalp(x, y) - .008]); L = .050 * big * (.84 + .32 * rng.random()) * (1 - .42 * (y / .046) ** 2); d0 = unit(unit(p0 - mid) * [.75, .95, 1] + [.06, 0, .28]); lean = .75 if y > -.012 else -.75; fall = unit(np.array([.30 - .9 * (dx < 0) * min(1, -dx / .05) + .25 * rng.random(), lean + (rng.random() - .5) * .5, -.35]))   # up first, then over: longer on top, short at the sides
            P = [p0, p0 + d0 * L * .34, p0 + d0 * L * .68 + fall * L * .10, p0 + d0 * L * .92 + fall * L * .34, p0 + d0 * L * .96 + fall * L * .72]; wd = .0150 * (1 + .20 * rng.random()); gold = r in (1, 2) and i == 2; t = round_(P, wd, (SUN, .75) if gold else HAIR); out.append(t if gold else shine(t, y))
    e = J["l-eye"][2]; F0 = scalp(x0 + .046, 0)
    for y0, y1, y2, drop, wd, gold in ((.040, .050, .061, .026, .0105, 0), (.026, .034, .045, .034, .0115, 0), (.011, .015, .024, .040, .0120, 0), (-.004, -.006, .003, .037, .0125, 0), (-.018, -.026, -.022, .031, .0120, 1), (-.031, -.043, -.046, .028, .0110, 1), (-.043, -.056, -.066, .020, .0100, 0)):   # and a fringe that falls over the forehead, so the face is framed and never bare
        bend = 1 - .30 * (y1 / .05) ** 2; P = [np.array([x0 + .022, y0 * .9, scalp(x0 + .022, y0 * .9) - .004]), np.array([x0 + .046, y0, F0 + .016 - abs(y0) * .20]), np.array([x0 + .030 + .052 * bend, (y0 + y1) / 2, F0 + .010 - abs(y0) * .25]), np.array([x0 + .034 + .056 * bend, y1, e + .060 - .1 * abs(y1)]), np.array([x0 + .028 + .056 * bend, y2, e + .066 - drop])]; t = round_(P, wd, (SUN, .75) if gold else HAIR, 4); out.append(t if gold else shine(t, y0))
    return join(*out)
