"""Nine walls of street art, made here with a pretend spray can: python graffiti.py murals.webp [sheet.png] [which,ones] [size]

They have nothing to do with the story. Each is only something good to look at: a line gets wider and softer the further the can is from the wall,
paint misses, paint runs, and a thin dark line goes on last.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
N = 1024; RNG = np.random.default_rng(3); TAU = 2 * np.pi
C = {k: np.array([int(v[i:i + 2], 16) for i in (0, 2, 4)], float) for k, v in dict(ink="1b1433", plum="4a2560", indigo="2c2f7a", blue="3f6fd0", teal="1fa7a8", mint="8fe3c8", sky="8fc7f2", coral="ff6a55", rose="f0608f", pink="ffa9bd", peach="ffbd86", gold="ffc44d", lemon="ffe89a", cream="fff3dd", red="d93a4a", violet="8a5fd0", lilac="c9a9f0", leaf="3c8f6a").items()}
Y, X = np.mgrid[0:N, 0:N].astype(float)
def noise(cell, seed):
    r = np.random.default_rng(seed); n = N // cell + 3; return np.asarray(Image.fromarray((r.random((n, n)) * 255).astype(np.uint8)).resize((n * cell, n * cell), Image.BICUBIC))[:N, :N] / 255.
FINE, MID, WIDE = noise(2, 1), noise(16, 2), noise(110, 3)
soft = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1))  # noqa: E731
col = lambda c: C[c] if isinstance(c, str) else np.asarray(c, float)  # noqa: E731
mixc = lambda a, b, t: col(a) + (col(b) - col(a)) * np.asarray(t)[..., None]  # noqa: E731
def spline(P, n=40, loop=False):
    P = np.array(P, float); P = np.vstack([P[-1:], P, P[:2]]) if loop else np.vstack([P[:1], P, P[-1:]]); o = []
    for k in range(len(P) - 3):
        a, b, c, d = P[k:k + 4]; t = np.linspace(0, 1, n, endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + [P[-2:-1]] if not loop else o)


class Wall:
    def __init__(s): s.rgb, s.a = np.zeros((N, N, 3)), np.zeros((N, N)); s.runs_ = []
    def lay(s, m, c, k=1., grain=.5):            # one colour through one cut-out. c may be a picture of colours
        m = np.clip(m, 0, 1); m = np.clip(m + 4 * m * (1 - m) * (FINE - .5) * grain * 1.7, 0, 1) * k; c = c if getattr(c, "ndim", 0) == 3 else col(c); m3 = m[..., None]; a = s.a[..., None]; o = m + s.a * (1 - m); s.rgb = (c * m3 + s.rgb * a * (1 - m3)) / np.maximum(o[..., None], 1e-4); s.a = o; return m
    def mask(s, f, blur=1.4): im = Image.new("L", (N, N), 0); f(ImageDraw.Draw(im)); return np.asarray(im.filter(ImageFilter.GaussianBlur(blur))) / 255.
    def shape(s, P, c, blur=1.4, k=1., grain=.4): return s.lay(s.mask(lambda d: d.polygon([tuple(p) for p in P], fill=255), blur), c, k, grain)
    def line(s, P, w, c, blur=1.4, k=1., grain=.4, taper=0., raw=False):   # w: one width or one for every point
        P = np.array(P, float); w = np.broadcast_to(np.asarray(w, float), (len(P),)).copy(); t = np.linspace(0, 1, len(P)); w = w * (1 - taper + taper * np.sin(np.pi * t) ** .6) if taper else w
        L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, L[-1], max(2, int(L[-1] / 1.5))); px, py, pw = np.interp(q, L, P[:, 0]), np.interp(q, L, P[:, 1]), np.interp(q, L, w)
        m = s.mask(lambda d: [d.ellipse((x - r, y - r, x + r, y + r), fill=255) for x, y, r in zip(px, py, pw / 2)], blur); return m if raw else s.lay(m, c, k, grain)
    def fog(s, x, y, r, c, k=.8, n=260):          # the can held far away, and the drops that miss
        d = np.hypot(X - x, Y - y) / r * (1 + (WIDE - .5) * .5); s.lay(np.clip(1.15 - d, 0, 1) ** 1.6 * (.75 + .5 * FINE), c, k, 1.); s.dust(x, y, r, c, n)
    def dust(s, x, y, r, c, n=260, big=3.2):
        a, q, z = RNG.random(n) * TAU, r * (.75 + abs(RNG.normal(size=n)) * .42), RNG.random(n) ** 4 * big + .6; s.lay(s.mask(lambda d: [d.ellipse((x + np.cos(i) * j - l, y + np.sin(i) * j - l, x + np.cos(i) * j + l, y + np.sin(i) * j + l), fill=230) for i, j, l in zip(a, q, z)], .5), c, .85, 0)
    def runs(s, m, c, n=8, long=150):             # where it was too wet
        cols = np.where(m.max(0) > .75)[0]
        if len(cols) < 4: return
        def f(d):
            for x in RNG.choice(cols, min(n, len(cols)), replace=False): y = int(np.where(m[:, x] > .7)[0].max()) - 5; l = long * (.2 + RNG.random() ** 1.5); z = 1.4 + RNG.random() * 2.4; d.line([(x, y), (x, y + l)], fill=235, width=int(z * 1.5)); d.ellipse((x - z, y + l - z, x + z, y + l + z * 1.7), fill=245)
        s.lay(s.mask(f, .8), c, .95, .2)
    def edge(s, wild=60, seed=9):                 # nobody paints to a straight edge
        r = noise(70, seed) * .65 + noise(22, seed + 1) * .35; d = np.minimum.reduce([X, N - X, Y, N - Y]) - 8; s.a *= soft(0, 10, d - r * wild) * (1 - .10 * soft(.62, .8, MID))


def koi(w, P, size, body, spot, fin, flip=1):     # one fish along a line, head first
    L = spline(P, 40); L = L[np.linspace(0, len(L) - 1, 120).astype(int)]; T = np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.c_[-T[:, 1], T[:, 0]]; t = np.linspace(0, 1, 120); r = size * (np.sin(np.pi * np.clip(t * .93 + .045, 0, 1)) ** .62 * (1 - .74 * t) + .05)
    def rays(at, ang, long, fan, c, n=11, k=.92):
        i = int(at * 119); o = L[i] + S[i] * r[i] * .7 * np.sign(ang or 1); b = np.arctan2(*(T[i] * -1)[::-1]) - ang; tips = [o + np.array([np.cos(q), np.sin(q)]) * long * (.72 + .28 * np.sin(np.pi * u) + .06 * np.sin(u * 19)) for u in np.linspace(0, 1, 26) for q in (b + (u - .5) * fan,)]; m = w.shape([o, *tips], c, 2, k); [w.line([o + (p - o) * .15, o + (p - o) * .97], 2.6, "cream", 1, .55, .2) for p in tips[::2]]; w.line(tips, 3.2, "cream", 1, .8); return m
    e = L[-1]; b = np.arctan2(*T[-1][::-1])
    for d in (-.52, .52):
        q = [e + np.array([np.cos(b + d * u), np.sin(b + d * u)]) * size * 2.7 * u ** .8 + S[-1] * np.sin(u * 4) * size * .22 * np.sign(d) for u in np.linspace(0, 1, 20)]; z = [e + np.array([np.cos(b + d * .16 * u), np.sin(b + d * .16 * u)]) * size * 1.35 * u for u in np.linspace(0, 1, 20)]; w.shape(q + z[::-1], fin, 2.2, .95); [w.line([e + (q[i] - e) * .1, q[i] * (1 - v) + z[i] * v], 2.2, "cream", 1, .5) for i in range(9, 20, 2) for v in (0, .3, .6)]; w.line(q, 3, "cream", 1, .8)
    rays(.27, 1.25, size * 1.75, 1.05, fin); rays(.27, -1.25, size * 1.75, 1.05, fin); rays(.62, 1.0, size * .95, .8, fin); rays(.62, -1.0, size * .95, .8, fin)
    out = np.vstack([L + S * r[:, None], (L - S * r[:, None])[::-1]]); m = w.mask(lambda d: d.polygon([tuple(p) for p in out], fill=255), 1.6); w.lay(w.mask(lambda d: d.polygon([tuple(p + [10, 14]) for p in out], fill=255), 12), "ink", .45); w.lay(m, body, 1, .3)
    for u, v, a, b_ in ((.10, .1, .75, .62), (.33, -.35, 1.05, .75), (.50, .45, .75, .55), (.70, -.1, .85, .55)): i = int(u * 119); o = L[i] + S[i] * r[i] * v; q = [(o + (T[i] * np.cos(z) * a * size * .62 + S[i] * np.sin(z) * b_ * size * .60) * (1 + .22 * np.sin(z * 3 + u * 40))) for z in np.linspace(0, TAU, 40)]; w.lay(w.mask(lambda d: d.polygon([tuple(p) for p in q], fill=255), 5) * m, spot, .96, .8)
    for i in range(26, 108, 5):                   # scales
        for v in np.arange(-.72, .8, .36) + (.18 if i % 10 == 1 else 0): o = L[i] + S[i] * r[i] * v; z = size * .135 * (1 - .45 * t[i]); w.line([o + T[i] * np.cos(q) * z + S[i] * np.sin(q) * z for q in np.linspace(-1.25, 1.25, 9)], 2.4, "ink", .8, .34, 0)
    w.lay(w.line(L + S * r[:, None] * -.42 * flip, r * .30, "cream", 9, raw=True) * m, "cream", .60, 1.); w.line(L[14:104], np.linspace(9, 2, 90), "ink", 2, .30); w.line(np.vstack([out, out[:1]]), 4.6, "ink", 1, .92, .15)
    for v in (-1, 1): o = L[8] + S[8] * r[8] * .62 * v; w.line([o, o + [.1, .1]], size * .20, "cream", 1); w.line([o, o + [.1, .1]], size * .12, "ink", .8); q = L[1] + S[1] * r[1] * .8 * v; w.line(spline([q, q - T[1] * size * .30 + S[1] * size * .22 * v, q - T[1] * size * .28 + S[1] * size * .46 * v]), 3.4, "cream", 1, .9)


def two_koi(w):
    d = np.hypot(X - 512, Y - 512); a = np.arctan2(Y - 512, X - 512); q = d + 26 * np.sin(a * 3 + d * .013) + 60 * (WIDE - .5); w.lay(np.ones((N, N)), mixc("indigo", "teal", soft(120, 640, q)), 1, .2)
    for k, (r, z) in enumerate(((455, 34), (385, 22), (322, 30), (250, 16), (180, 24), (112, 14))): t = np.linspace(0, TAU * .82, 220) + k * 1.13; w.line(np.c_[512 + np.cos(t) * (r + 18 * np.sin(t * 3 + k)), 512 + np.sin(t) * (r + 18 * np.sin(t * 3 + k))], z, ("mint", "blue", "sky", "teal", "mint", "blue")[k], 4, .72, .9, .9)
    w.fog(512, 512, 180, "lemon", .5); w.fog(180, 850, 150, "violet", .6); w.fog(860, 160, 150, "violet", .6)
    koi(w, [(235, 500), (262, 340), (400, 236), (575, 238), (700, 318)], 92, "cream", "coral", "peach"); koi(w, [(792, 520), (764, 684), (626, 786), (450, 784), (326, 706)], 92, "gold", "red", "rose")
    for x, y, z in ((512, 512, 40), (598, 470, 22), (440, 566, 26), (150, 180, 34), (880, 840, 36), (905, 600, 18), (118, 430, 20)): t = np.linspace(0, TAU, 60); w.line(np.c_[x + np.cos(t) * z, y + np.sin(t) * z], 5, "cream", 1.4, .85)
    w.edge()
def marble(w):                                    # paint poured on water and combed
    x, y = X / N * 4.4 + .6, Y / N * 4.4 + 1.1
    for k, (a, f, q) in enumerate(((.62, 1.5, .4), (.40, 2.3, 1.9), (.24, 3.7, 4.1), (.13, 6.1, 2.6))): x, y = x + a * np.sin(f * y + q + .6 * np.cos(f * .7 * x + k)), y + a * np.cos(f * x * .9 + q * 1.7 + .5 * np.sin(f * .8 * y - k))
    v = (x * .62 + y * .48 + .30 * np.sin(x * 1.7 + y)) * 3.4; pal = ("indigo", "blue", "teal", "mint", "cream", "gold", "coral", "rose", "plum", "ink", "violet", "lilac", "pink", "cream", "sky", "indigo", "teal"); i = np.floor(v).astype(int); f = v - i; g = np.hypot(*np.gradient(v)) + 1e-6; P = np.array([C[c] for c in pal]); here, near_ = P[i % len(pal)], P[(i + 1) % len(pal)]
    w.lay(np.ones((N, N)), here + (near_ - here) * (soft(.55, 1., f) * .28)[..., None], 1, .2); d = np.minimum(f, 1 - f) / g; w.lay(soft(3.2, 1.8, d), "gold", .95, .3); w.lay(soft(16, 2, f / g), "ink", .24, .8)
    for t in (.36, .68): w.lay(soft(1.5, .7, abs(f - t) / g) * soft(26, 50, 1 / g), "cream", .55, .2)
    r = np.random.default_rng(8); [w.dust(r.uniform(150, 870), r.uniform(150, 870), 130, c, 220, 6) for c in ("cream", "gold", "cream", "pink")]; w.edge()
def bloom(w, x, y, R, cols, n=5, seed=1, turn=0.):  # a flower that is mostly petals
    r = np.random.default_rng(seed); w.lay(np.clip(1.25 - np.hypot(X - x - R * .1, Y - y - R * .14) / R, 0, 1) ** .8, "ink", .5, .6)
    for k in range(n):
        q = R * (1 - k / n * .80); m = 9 - k; light = k / (n - 1)
        for j in range(m):
            a = turn + (j + .5 * (k % 2)) / m * TAU + r.normal() * .10; l = q * (.92 + .12 * r.random()); wide = TAU / m * .74; pts = [(x + np.cos(a + u * wide) * l * p, y + np.sin(a + u * wide) * l * p) for u, p in [(0, .10)] + [(u, .60 + .40 * (1 - abs(u) ** 2.6) + .035 * np.sin(u * 14 + j)) for u in np.linspace(-1, 1, 24)]]
            f = w.mask(lambda d: d.polygon(pts, fill=255), 1.4); d_ = np.hypot(X - x, Y - y) / l; w.lay(f, mixc(cols[1], cols[0], np.clip(soft(.25, .98, d_) * (.55 + .45 * light) + (MID - .5) * .12, 0, 1)), 1, .25); w.lay(f * soft(.82, 1.0, d_), cols[2], .75, 1.); w.line(pts[1:], 3.4, "ink", 1, .72, .1); [w.line([(x + np.cos(a + u) * l * .42, y + np.sin(a + u) * l * .42), (x + np.cos(a + u * 1.25) * l * .80, y + np.sin(a + u * 1.25) * l * .80)], 2.2, cols[2], 1, .5) for u in (-wide * .4, 0, wide * .4)]
    for _ in range(44): a, l = r.random() * TAU, R * .13 * r.random() ** .5; w.line([(x + np.cos(a) * l, y + np.sin(a) * l), (x + np.cos(a) * l + .1, y + np.sin(a) * l)], 7, "gold" if r.random() < .7 else "cream", .8)
def leaf(w, P, wide, a, b):
    L = spline(P, 30); T = np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.c_[-T[:, 1], T[:, 0]]; t = np.linspace(0, 1, len(L)); z = wide * np.sin(np.pi * t ** .8)[:, None]; w.shape(np.vstack([L + S * z, (L - S * z)[::-1]]), a, 1.4); w.shape(np.vstack([L, (L - S * z)[::-1]]), b, 1.4); w.line(np.vstack([L + S * z, (L - S * z)[::-1], L[:1]]), 3.4, "ink", 1, .8); w.line(L, 3, "cream", 1, .7); [w.line([L[i], L[min(len(L) - 1, i + 7)] + S[i] * z[i] * v * .8], 2, "cream", 1, .4) for i in range(8, len(L) - 8, 7) for v in (-1, 1)]
def peonies(w):
    w.lay(np.ones((N, N)), mixc("mint", "indigo", soft(80, 1000, Y + 200 * (WIDE - .5))), 1, .2); w.fog(760, 250, 280, "lemon", .8, 600); w.fog(200, 720, 260, "teal", .7, 600)
    for P, z, a, b in (([(500, 560), (330, 380), (150, 150)], 62, "teal", "leaf"), ([(560, 520), (760, 330), (960, 270)], 60, "mint", "teal"), ([(420, 660), (230, 800), (70, 940)], 62, "leaf", "teal"), ([(650, 720), (820, 860), (980, 960)], 60, "teal", "leaf"), ([(330, 420), (170, 420), (40, 480)], 46, "mint", "leaf"), ([(560, 760), (560, 900), (490, 1010)], 46, "mint", "teal"), ([(600, 320), (570, 180), (610, 40)], 50, "leaf", "teal")): leaf(w, P, z, a, b)
    bloom(w, 725, 640, 262, ("cream", "rose", "coral"), 6, 2, .3); bloom(w, 385, 470, 300, ("pink", "red", "cream"), 6, 5); bloom(w, 660, 262, 165, ("lemon", "coral", "cream"), 5, 8, .5); bloom(w, 262, 800, 128, ("lilac", "violet", "cream"), 5, 4)
    w.runs(w.a * (np.hypot(X - 385, Y - 470) < 280), "red", 5, 170); w.runs(w.a * (np.hypot(X - 725, Y - 640) < 240), "rose", 6, 160); w.edge()
def window(w):                                    # a rose window with no church round it
    R = np.hypot(X - 512, Y - 512); A = np.arctan2(Y - 512, X - 512); w.lay(np.ones((N, N)), mixc("indigo", "ink", soft(150, 720, R + 120 * (WIDE - .5))), 1, .2); w.fog(512, 512, 440, "plum", .8, 900)
    def petals(n, r0, r1, fat, a, b, turn=0., eye=None):   # one ring, all at once: how far round the nearest petal, and how far out
        th = (A / TAU * n + turn) % 1 - .5; u = (R - r0) / (r1 - r0); side = abs(th) * TAU / n * R; half = fat * TAU / n * (r0 + r1) / 2 * np.sin(np.pi * np.clip(u, 0, 1) ** 1.25) ** .75; d = half - side; m = soft(-1.5, 1.5, d) * (u > 0) * (u < 1); w.lay(soft(-16, 4, d) * (u > -.03) * (u < 1.03), "ink", .5, .7); w.lay(m, mixc(a, b, soft(.05, .95, u + (MID - .5) * .14)), 1, .3); w.lay(m * soft(14, 3, d), "cream", .38, 1.); w.lay(soft(3.4, 2.0, abs(d)) * (u > 0) * (u < 1), "ink", .95, .1); w.lay(m * soft(2.4, 1.2, side) * (u > .16) * (u < .72), "ink", .55, .1); w.lay(m * soft(2., 1., abs(d - half * .42)) * (half > 10), "cream", .6, .1)
        if eye: w.lay(soft(11, 9, np.hypot(side, R - (r0 + (r1 - r0) * .70))), eye, 1, .2)
    def ring(r, z, c, k=1.): w.lay(soft(z / 2 + 1, z / 2 - 1, abs(R - r - 2.2 * np.sin(A * 7))), c, k, .3)
    def beads(n, r, z, c, turn=0.): th = ((A / TAU * n + turn) % 1 - .5) * TAU / n * r; w.lay(soft(z + 1, z - 1, np.hypot(th, R - r)), c, 1, .3)
    petals(24, 372, 484, .46, "gold", "coral", 0, "cream"); petals(24, 350, 452, .30, "teal", "mint", .5); ring(362, 13, "ink"); ring(362, 6, "gold"); beads(48, 340, 6, "cream"); petals(16, 206, 356, .46, "rose", "plum", 0, "lemon"); petals(16, 190, 318, .32, "sky", "blue", .5, "gold"); ring(212, 15, "ink"); ring(212, 7, "lemon"); beads(32, 193, 5.5, "mint"); petals(12, 74, 206, .48, "lemon", "coral", 0, "plum"); petals(12, 60, 158, .34, "mint", "teal", .5); petals(8, 18, 98, .47, "cream", "rose", .25); w.lay(soft(27, 24, R), "ink"); w.lay(soft(20, 17, R), "gold"); beads(8, 34, 5, "cream")
    r = np.random.default_rng(3); [w.dust(512 + np.cos(q) * 470, 512 + np.sin(q) * 470, 40, c, 60, 5) for q, c in zip(r.random(12) * TAU, ("gold", "coral", "mint", "cream") * 3)]; w.runs(soft(484, 470, R) * (Y > 760), "coral", 7, 90); w.runs(soft(484, 470, R) * (Y > 760), "gold", 6, 80); w.edge()
def feather(w):                                   # one feather, four storeys tall
    w.lay(np.ones((N, N)), mixc("peach", "rose", soft(60, 1000, Y + 200 * (WIDE - .5) - X * .2)), 1, .2); w.fog(690, 270, 330, "lemon", .85, 800); w.fog(170, 860, 260, "violet", .6, 500); r = np.random.default_rng(4)
    L = spline([(90, 1010), (230, 800), (420, 560), (612, 362)], 60); T = np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); S = np.c_[-T[:, 1], T[:, 0]]; n = len(L); c0 = np.array([640., 330.])
    for i in range(6, n, 2):                      # loose barbs first, then the crown round the eye
        u = i / n; l = 90 + 260 * u ** 1.1
        for v in (-1, 1): b = r.normal() * .10; e = L[i] + (S[i] * v * (.80 + b) + T[i] * (.95 - b)) * l * r.uniform(.86, 1.05); m = L[i] + (S[i] * v * .62 + T[i] * .30) * l * .5; w.line(spline([L[i], m, e], 14), np.linspace(9, 2.4, 29), ("teal", "leaf", "gold", "mint", "blue", "indigo")[(i // 2 + (v > 0)) % 6], 1.1, .95, .3)
    ax = np.arctan2(T[-1][1], T[-1][0])
    for z in range(3):
        for k in range(104): q = ax + (k / 103 - .5) * TAU * (.93 - z * .03) + r.normal() * .012; l = (330, 292, 254)[z] * (.80 + .20 * np.cos(q - ax)) * r.uniform(.93, 1.04); bend = .16 * np.sin(q - ax); w.line(spline([c0 + np.array([np.cos(q), np.sin(q)]) * 60, c0 + np.array([np.cos(q - bend * .4), np.sin(q - bend * .4)]) * l * .6, c0 + np.array([np.cos(q - bend), np.sin(q - bend)]) * l], 10), np.linspace(13, 2.6, 21), (("indigo", "teal", "blue"), ("teal", "leaf", "mint"), ("gold", "leaf", "lemon"))[z][k % 3], 1.1, .96, .25)
    A, B = (X - c0[0]) * np.cos(ax) + (Y - c0[1]) * np.sin(ax), -(X - c0[0]) * np.sin(ax) + (Y - c0[1]) * np.cos(ax)
    for ra, rb, off, c in ((205, 172, 0, "gold"), (176, 146, -4, "coral"), (150, 122, -8, "mint"), (124, 98, -14, "blue"), (88, 72, -24, "indigo")): d = np.hypot((A - off) / ra, B / rb) - .20 * np.exp(-((B / rb) / .20) ** 2) * (A < off) * (ra < 130) * 1.6; w.lay(soft(1.02, .985, d), c, .97, .5); w.lay(soft(1.02, .985, d) * soft(.72, 1., d), "ink", .20, .9)
    w.lay(np.clip(1.1 - np.hypot(A - 52, B + 34) / 44, 0, 1), "cream", .75, 1.); [w.line([c0 + np.array([np.cos(q), np.sin(q)]) * 130, c0 + np.array([np.cos(q), np.sin(q)]) * 202], 1.8, "ink", .8, .30) for q in np.linspace(0, TAU, 80)]
    w.line(L, np.linspace(17, 6, n), "ink", 1.1, .9); w.line(L - S * 2, np.linspace(9, 3, n), "cream", 1, 1); w.runs(w.a * (np.hypot(X - 640, Y - 330) < 300), "teal", 8, 150); w.edge()
def swallow(w, x, y, s, a, dark, light, flap=1.):
    c, q = np.cos(a), np.sin(a); f = lambda P: [(x + (u * c - v * q) * s, y + (u * q + v * c) * s) for u, v in P]  # noqa: E731
    for v in (1, -1): up = spline([(.24, .05 * v), (.18, .42 * v * flap), (-.20, .95 * v * flap), (-.72, 1.28 * v * flap)], 14); lo = spline([(-.72, 1.28 * v * flap), (-.30, .72 * v * flap), (-.20, .36 * v * flap), (-.22, .06 * v)], 14); w.shape(f(np.vstack([up, lo])), dark, 1.2); w.line(f(up), s * .035, light, 1, .9, taper=.8); [w.line(f([lo[i], up[len(up) - 1 - i] * .4 + lo[i] * .6]), 2.4, light, 1, .5) for i in range(5, 40, 5)]; w.shape(f(spline([(-.35, .04 * v), (-.72, .10 * v), (-1.25, .34 * v), (-.70, .0), (-.35, 0)], 10)), dark, 1.2)
    w.shape(f(spline([(.62, 0), (.44, .12), (.10, .15), (-.40, .06), (-.40, -.06), (.10, -.15), (.44, -.12)], 12, True)), dark, 1.2); w.shape(f(spline([(.34, .0), (.18, .085), (-.12, .06), (-.12, -.06), (.18, -.085)], 10, True)), light, 2, .95); w.line(f([(.50, 0), (.36, 0)]), s * .10, "coral", 2, .95); w.line(f([(.60, 0), (.74, .01)]), s * .03, "ink", .8)
def flock(w):                                     # a splash of paint that turned out to be birds
    w.lay(np.ones((N, N)), mixc("sky", "lilac", soft(900, 80, Y + 240 * (WIDE - .5) + X * .3)), 1, .2)
    for x, y, r, c, k in ((190, 850, 330, "rose", .95), (330, 700, 280, "coral", .95), (470, 560, 230, "gold", .95), (610, 430, 170, "lemon", .9), (740, 320, 110, "cream", .9), (110, 640, 180, "violet", .8), (440, 850, 180, "violet", .75)): w.fog(x, y, r, c, k, 900)
    r = np.random.default_rng(21)
    for _ in range(30): t = r.random(); a = -.78 + r.normal() * .32; x, y = 200 + 520 * t, 850 - 520 * t; l = 90 + r.random() * 260; o = np.array([x + r.normal() * 80, y + r.normal() * 80]); w.line(spline([o, o + [np.cos(a) * l * .5, np.sin(a) * l * .5 + r.normal() * 26], o + [np.cos(a) * l, np.sin(a) * l]]), 5 + r.random() * 26, ("coral", "gold", "rose", "cream", "indigo", "violet")[r.integers(6)], 3, .85, 1., .95)
    m = w.a * (np.hypot(X - 250, Y - 790) < 250); w.runs(m, "rose", 12, 150)
    for x, y, s, a, f in ((330, 690, 150, -.95, 1.), (545, 520, 172, -.62, .92), (250, 480, 104, -1.15, .8), (690, 640, 116, -.35, 1.05), (770, 300, 126, -.70, .8), (480, 280, 92, -.98, 1.), (890, 480, 74, -.42, .9), (900, 150, 64, -.62, 1.), (660, 130, 60, -.88, .8), (330, 210, 52, -1.1, 1.)): swallow(w, x, y, s, a, ("ink", "indigo", "plum")[int(x) % 3], ("cream", "sky", "pink")[int(y) % 3], f)
    w.edge()
def moth(w):
    w.lay(np.ones((N, N)), mixc("teal", "ink", soft(120, 700, np.hypot(X - 512, Y - 500) + 160 * (WIDE - .5))), 1, .2); w.fog(512, 470, 400, "mint", .5, 900); r = np.random.default_rng(9)
    for k in range(40): a = k / 40 * TAU; w.line([(512 + np.cos(a) * 330, 480 + np.sin(a) * 330), (512 + np.cos(a) * (430 + 60 * (k % 2)), 480 + np.sin(a) * (430 + 60 * (k % 2)))], 6, "lemon", 1.5, .55, taper=.9)
    for v in (-1, 1):
        F = lambda P: [(512 + v * x, y) for x, y in P]  # noqa: E731
        hind = spline([(20, 540), (150, 560), (290, 640), (330, 770), (262, 880), (190, 960), (180, 850), (100, 800), (36, 680)], 24, True); fore = spline([(16, 420), (120, 250), (290, 150), (448, 132), (470, 200), (420, 330), (372, 470), (250, 560), (110, 560), (26, 520)], 24, True)
        for P, a, b, cx, cy, sc in ((hind, "coral", "gold", 200, 720, 1.), (fore, "rose", "peach", 262, 356, 1.18)):
            m = w.mask(lambda d: d.polygon([tuple(p) for p in F(P)], fill=255), 1.4); w.lay(w.mask(lambda d: d.polygon([(x + 12, y + 16) for x, y in F(P)], fill=255), 10), "ink", .6); w.lay(m, mixc(b, a, soft(60, 380, np.hypot(X - 512, Y - 520) + 40 * (MID - .5))), 1, .3); o = np.array([20, 510.]); P = np.array(P)
            for z, c, l in ((.93, "plum", 26), (.84, "cream", 9), (.74, "violet", 16), (.62, "lemon", 7)): Q = o + (P - o) * z; Q = Q + np.c_[np.sin(np.arange(len(Q)) * .9), np.cos(np.arange(len(Q)) * .9)] * 5; w.lay(w.line(F(np.vstack([Q, Q[:1]])), l, c, 1.6, raw=True) * m, c, .92, .5)
            for z in np.linspace(.08, .92, 11): i = int(z * (len(P) - 1)); w.lay(w.line(F([o, P[i]]), 4, "ink", 1, raw=True, taper=.5) * m, "ink", .55, .1)
            for R, c in ((62, "ink"), (52, "gold"), (39, "indigo"), (24, "sky"), (12, "ink")): t = np.linspace(0, TAU, 50); w.shape(F(np.c_[cx + np.cos(t) * R * sc, cy + np.sin(t) * R * sc * .92]), c, 1.4)
            w.line(F([(cx - 12, cy - 14), (cx - 11, cy - 13)]), 13, "cream", .8); w.line(F(np.vstack([P, P[:1]])), 7, "ink", 1.1, 1, .1)
        w.line(F(spline([(8, 380), (50, 270), (120, 190), (180, 170)], 20)), 6, "ink", 1); [w.line(F([(8 + 172 * t ** 1.2, 380 - 220 * t ** .7), (30 + 172 * t ** 1.2, 360 - 220 * t ** .7)]), 3, "ink", .8, .9) for t in np.linspace(.15, 1, 14)]
    body = spline([(512, 372), (545, 420), (552, 510), (540, 620), (512, 760), (484, 620), (472, 510), (479, 420)], 20, True); m = w.shape(body, "plum", 1.4); [w.lay(w.line([(470, y), (512, y + 10), (554, y)], 11, "peach", 1.6, raw=True) * m, "peach", .9) for y in range(540, 750, 34)]; w.lay(np.clip(1.2 - np.hypot(X - 512, (Y - 450)) / 62, 0, 1) * m, "cream", .9, 1.); w.line(np.vstack([body, body[:1]]), 6, "ink", 1)
    w.runs(w.a * (np.hypot(X - 330, Y - 800) < 120), "coral", 5, 130); w.runs(w.a * (np.hypot(X - 700, Y - 800) < 120), "gold", 5, 130); w.edge()
def jelly(w, x, y, s, a, b, lean=.0, seed=1):
    r = np.random.default_rng(seed)
    for k in range(13):
        u = (k / 12 - .5) * 1.7; o = np.array([x + u * s, y + s * .18]); L = [o]
        for j in range(1, 7): L.append(o + [lean * s * j * .5 + np.sin(j * 1.25 + k * .8) * s * (.10 + .05 * j), s * (.52 + .12 * r.random()) * j])
        w.line(spline(L, 24), np.linspace(s * .10 if 3 < k < 9 else s * .035, 2, 145), (a, "cream", b)[k % 3], 2, .82 if 3 < k < 9 else .95, .6)
    t = np.linspace(np.pi, TAU, 60); dome = np.c_[x + np.cos(t) * s, y + np.sin(t) * s * .92]; hem = [(x + s * (1 - 2 * q), y + s * (.10 + .10 * abs(np.sin(q * np.pi * 7)))) for q in np.linspace(0, 1, 90)]; P = np.vstack([dome, hem]); m = w.mask(lambda d: d.polygon([tuple(p) for p in P], fill=255), 1.6); w.lay(m, mixc(a, b, soft(y - s, y + s * .2, Y + 30 * (MID - .5))), .97, .3); w.lay(m * np.clip(1.1 - np.hypot(X - x + s * .35, Y - y + s * .55) / (s * .42), 0, 1), "cream", .85, 1.)
    for q in np.linspace(-.8, .8, 7): w.lay(w.line(spline([(x, y - s * .88), (x + q * s * .75, y - s * .5), (x + q * s * 1.02, y + s * .12)], 20), s * .035, "cream", 1, raw=True) * m, "cream", .6)
    [w.shape([(x + np.cos(e) * s * .13 + d * s * .30, y - s * .22 + np.sin(e) * s * .10) for e in np.linspace(0, TAU, 24)], b, 3, .8) for d in (-1.2, 0, 1.2)]; w.line(np.vstack([P, P[:1]]), s * .03 + 1.5, "ink", 1, .85)
def deep(w):
    w.lay(np.ones((N, N)), mixc("violet", "ink", soft(60, 960, Y + 200 * (WIDE - .5))), 1, .2); w.fog(420, 260, 360, "blue", .75, 700); w.fog(800, 760, 240, "teal", .55, 500); r = np.random.default_rng(5)
    jelly(w, 820, 250, 92, "mint", "blue", -.10, 4); jelly(w, 205, 610, 80, "lemon", "coral", .12, 6); jelly(w, 470, 330, 212, "pink", "rose", .04, 2); jelly(w, 755, 660, 66, "lilac", "sky", -.16, 8)
    for _ in range(90): x, y, z = r.uniform(30, 990), r.uniform(30, 990), r.random() ** 3 * 13 + 2; w.line([(x, y), (x + .1, y)], z, ("cream", "mint", "lemon")[r.integers(3)], 1.4, .8)
    w.edge()
def hills(w):                                     # long bands of colour, the kind that make a wall look further away
    w.lay(np.ones((N, N)), mixc("lemon", "pink", soft(40, 640, Y + 90 * (WIDE - .5))), 1, .2)
    for k, c in enumerate(("cream", "gold", "peach", "coral", "rose")[::-1]): R = 330 - k * 58; w.lay(soft(R + 4, R - 4, np.hypot(X - 640, Y - 430)), c, 1, .6)
    x = np.arange(N); pal = ("coral", "gold", "cream", "mint", "teal", "blue", "indigo", "violet", "rose", "peach", "lemon", "teal", "indigo", "plum")
    for k, c in enumerate(pal):
        v = k / (len(pal) - 1); y = 470 + v * 540 + (1 - v * .6) * (120 * np.sin(x * .0062 + v * 3.4 + .4) + 46 * np.sin(x * .0135 - v * 5)); m = soft(-2, 2, Y - y[None, :]); w.lay(np.clip(soft(-26, 4, Y - y[None, :]) - m, 0, 1), "ink", .16, .6); w.lay(m, mixc(c, mixc(c, "ink", np.array(.30)), soft(0, 150, Y - y[None, :])), 1, .35); w.line(np.c_[x[::8], y[::8]], 4, "cream", 1.2, .8, .3)
    for bx, by, s, a in ((250, 190, 40, -.3), (345, 145, 30, -.25), (180, 280, 26, -.35), (430, 230, 24, -.2)): [w.line(spline([(bx, by), (bx + v * s * .6, by - s * .5), (bx + v * s * 1.5, by - s * .1)], 10), 6, "plum", 1, .95, taper=.7) for v in (-1, 1)]
    w.runs(w.a * (abs(Y - 700) < 60) * (X > 100), "coral", 9, 140); w.edge()
NINE = [peonies, two_koi, marble, feather, moth, window, flock, deep, hills]


if __name__ == "__main__":
    only = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(9); Z = int(sys.argv[4]) if len(sys.argv) > 4 else 512; sheet = Image.new("RGB", (Z * 3, Z * 3), (66, 56, 104)); atlas = Image.new("RGBA", (Z * 3, Z * 3))
    for i in only:
        w = Wall(); NINE[i](w); im = Image.fromarray(np.dstack([w.rgb, w.a * 255]).clip(0, 255).astype(np.uint8)).resize((Z, Z), Image.LANCZOS); atlas.paste(im, (i % 3 * Z, i // 3 * Z)); sheet.paste(im, (i % 3 * Z, i // 3 * Z), im)
    atlas.save(sys.argv[1], quality=84, method=6, exact=False); len(sys.argv) > 2 and sheet.save(sys.argv[2])
