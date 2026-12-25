"""Nine paintings for nine walls, and one poem: python murals.py MPFB2_DATA_FOLDER murals.webp SEDGWICK_AVE_DISPLAY.woff [sheet.png] [which,ones]

The people come from shadows.py, lit from one side and cut into three tones like a stencil. Paint is sprayed: grain, soft edges, runs.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, str(Path(__file__).parent)); from shadows import BONES, FACE, STILL, W, Person, ids  # noqa: E402
N = 1024; FONT = sys.argv[3]; RNG = np.random.default_rng(5)
INK, CREAM, CORAL, PEACH, ROSE, BLUE, GOLD, NIGHT = (30, 18, 48), (255, 240, 214), (240, 98, 84), (255, 178, 128), (226, 128, 150), (122, 158, 214), (250, 190, 84), (58, 52, 120)
BODY = np.zeros(len(W), bool); BODY[ids("body")] = 1; EYES = np.zeros(len(W), bool); EYES[ids("helper-l-eye")] = EYES[ids("helper-r-eye")] = 1; SKIRT = np.zeros(len(W), bool); SKIRT[ids("helper-skirt")] = 1
SKIN = W[:, [k for k, b in enumerate(BONES) if b.split("_")[0] in ("head", "neck", "hand", "index", "middle", "ring", "pinky", "thumb")]].sum(1) > .5


def noise(cell, seed=0):
    r = np.random.default_rng(seed); n = N // cell + 3; a = Image.fromarray((r.random((n, n)) * 255).astype(np.uint8)).resize((n * cell, n * cell), Image.BICUBIC); return np.asarray(a)[:N, :N] / 255.
FINE, MID, WIDE = noise(3, 1), noise(14, 2), noise(90, 3); ROLL = np.repeat(noise(7, 4)[:, ::1].mean(0, keepdims=True), N, 0); ROLL = np.clip((ROLL - ROLL.min()) / np.ptp(ROLL) * .5 + noise(40, 6) * .7, 0, 1)   # long strokes of a roller


class Wall:
    def __init__(s): s.rgb, s.a = np.zeros((N, N, 3)), np.zeros((N, N))
    def lay(s, m, col, k=1., spray=.5):           # one can, through one cut-out: m is 0..1
        m = np.clip(m, 0, 1); edge = m * (1 - m) * 4; m = np.clip(m + edge * (FINE - .5) * spray * 1.6, 0, 1) * k * (1 - .20 * np.clip(ROLL - .35, 0, 1) * spray); m = m[..., None]; a = s.a[..., None]; out = m[..., 0] + s.a * (1 - m[..., 0])
        s.rgb = (np.array(col, float) * m + s.rgb * a * (1 - m)) / np.maximum(out[..., None], 1e-4); s.a = out
    def cut(s, draw, col, soft=1.2, k=1., spray=.5): im = Image.new("L", (N, N), 0); draw(ImageDraw.Draw(im)); m = np.asarray(im.filter(ImageFilter.GaussianBlur(soft))) / 255.; s.lay(m, col, k, spray); return m
    def disc(s, x, y, r, col, soft=.10, k=1.): Y, X = np.mgrid[0:N, 0:N]; d = np.hypot(X - x, Y - y) / r + (WIDE - .5) * .06; m = np.clip((1 - d) / soft + .5, 0, 1); s.lay(m, col, k, 1.2); s.dust(x, y, r, col); return m
    def dust(s, x, y, r, col, n=500):             # what misses
        def f(d):
            for _ in range(n): a, q = RNG.random() * 6.283, r * (1 + abs(RNG.normal()) * .16); z = RNG.random() ** 3 * 3 + .6; px, py = x + np.cos(a) * q, y + np.sin(a) * q; d.ellipse((px - z, py - z, px + z, py + z), fill=int(90 + RNG.random() * 160))
        s.cut(f, col, .5, .8, 0)
    def runs(s, m, col, n=9, long=150):           # where the paint was too wet
        cols = np.where(m.max(0) > .6)[0]
        def f(d):
            for x in RNG.choice(cols, min(n, len(cols)), replace=False):
                y = int(np.where(m[:, x] > .6)[0].max()) - 6; l = long * (.25 + RNG.random()); z = 1.6 + RNG.random() * 2.6; d.line([(x, y), (x, y + l)], fill=230, width=int(z * 1.4)); d.ellipse((x - z, y + l - z, x + z, y + l + z * 1.6), fill=240)
        s.cut(f, col, .8, .95, .3)
    def words(s, lines, x, y, size, col=CREAM, turn=-3, shade=INK, mid=True, gap=.92):
        while max(ImageFont.truetype(FONT, size).getlength(l) for l in lines) > 930: size -= 2
        f = ImageFont.truetype(FONT, size); im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im)
        for k, l in enumerate(lines): d.text((x, y + k * size * gap), l, font=f, fill=255, anchor="mm" if mid else "lm")
        m = im.rotate(-turn, center=(x, y), resample=Image.BICUBIC); a = np.asarray(m) / 255.
        if shade: s.lay(np.asarray(m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(5))) / 255., shade, .72, .6)
        s.lay(a, col, 1., .35); return a
    def flip(s): s.rgb, s.a = s.rgb[::-1].copy(), s.a[::-1].copy()


class Cut:                                       # everybody in one stencil, sorted from far to near, lit from the upper left
    def __init__(s, cx, foot, px, key=(-.62, .55, .56)): s.cx, s.foot, s.px, s.t = cx, foot, px, []; s.key = np.array(key) / np.linalg.norm(key)
    def tri(s, P, n, tone): s.t.append((P[:, 2].mean(), P, n, tone))
    def mesh(s, v, faces, tone, smooth=True):
        n = np.zeros_like(v)
        for f in faces: c = np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]]); n[f] += c
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
        for f in faces: s.tri(v[f], n[f].mean(0), tone[f].mean() if isinstance(tone, np.ndarray) else tone)
    def tube(s, P, R, tone, k=14):
        P = np.array(P, float); v, f = [], []
        for i, p in enumerate(P):
            t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t); a = np.cross(t, (0, 0, 1)); a = a / (np.linalg.norm(a) + 1e-9) if np.linalg.norm(a) > .05 else np.array([1., 0, 0]); b = np.cross(a, t)
            for j in range(k): q = j / k * 2 * np.pi; v.append(p + (a * np.cos(q) + b * np.sin(q)) * R[i])
        for i in range(len(P) - 1):
            for j in range(k): f.append([i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j])
        v = np.array(v); o = v[f[0]].mean(0) - P[:2].mean(0); c = np.cross(v[f[0][1]] - v[f[0][0]], v[f[0][2]] - v[f[0][0]]); s.mesh(v, [np.array(q if o @ c > 0 else q[::-1]) for q in f], tone)
    def ball(s, p, r, tone): u = np.linspace(-1, 1, 8) * np.pi / 2; s.tube([p + np.array([0, np.sin(x) * r, 0]) for x in u], [max(1e-3, np.cos(x) * r) for x in u], tone, 12)
    def person(s, a, top=.55, legs=.35, hair=.10, skin=1., rise=None):
        v = a.out; tone = np.where(SKIN, skin, np.where(W[:, [BONES.index(b) for b in ("thigh_l", "thigh_r", "calf_l", "calf_r")]].sum(1) > .5, legs, top)); q = (a.v - a.mid) / a.k; scalp = (W[:, BONES.index("head")] > .6) & (q[:, 2] < .035) & (q[:, 1] > -.055) & (q[:, 1] - q[:, 2] > -.02); tone = np.where(scalp, hair, tone)
        s.mesh(v, [np.array(f) for f in FACE if BODY[f[0]] and all(BODY[i] for i in f)], tone); s.mesh(v, [np.array(f) for f in FACE if all(EYES[i] for i in f)], .15)
        if a.skirt: s.mesh(v, [np.array(f) for f in FACE if all(SKIRT[i] for i in f)], legs)
        J, k = a.spot, a.k
        for x in ("_l", "_r"):
            h, e, w = J("upperarm" + x), J("lowerarm" + x), J("hand" + x); s.tube([h, h * .5 + e * .5, e, e * .5 + w * .5, e * .1 + w * .9], [r * k for r in (.066, .064, .060, .054, .050)], top)
            if not a.skirt: h, e, w = J("thigh" + x), J("calf" + x), J("foot" + x); s.tube([h, h * .5 + e * .5, e, e * .5 + w * .5, w], [r * k for r in (.100, .098, .086, .084, .080)], legs)
        if a.hair == "curls": [s.ball(a.onhead((np.cos(2.4 * n) * np.sqrt(max(0, 1 - y * y)) * .085, .035 + y * .075, -.035 + np.sin(2.4 * n) * np.sqrt(max(0, 1 - y * y)) * .08)), .036 * k, hair) for n in range(26) for y in (1 - 1.25 * n / 25,)]
        if a.hair == "bun": s.ball(a.onhead((0, .085, -.105)), .058 * k, hair)
        if rise: s.t = [(z, P, n, 1. if P[:, 1].mean() < rise + .05 * np.sin(P[:, 0].mean() * 60) else t * .42) for z, P, n, t in s.t]   # gold, this high
        return a
    def at(s, p): return s.cx + p[0] * s.px, s.foot - p[1] * s.px
    def spray(s, wall, dark, mid, light, a=.30, b=.62, soft=2.2, alpha=1.):
        im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im); cov = Image.new("L", (N, N), 0); e = ImageDraw.Draw(cov)
        for _, P, n, tone in sorted(s.t, key=lambda t: t[0]):
            xy = [s.at(p) for p in P]; e.polygon(xy, fill=255)
            if n[2] > -.15: d.polygon(xy, fill=int(255 * np.clip(max(0, .16 + .84 * (n @ s.key)) * tone, 0, 1)))
        cov = np.asarray(cov.filter(ImageFilter.GaussianBlur(1.2))) / 255.; L = np.asarray(im.filter(ImageFilter.GaussianBlur(soft))) / 255. + (MID - .5) * .03; cutm = lambda t: np.clip((L - t) / .02 + .5, 0, 1) * cov  # noqa: E731
        wall.lay(cov, dark, alpha, .4); wall.lay(cutm(a), mid, alpha, .4); wall.lay(cutm(b), light, alpha, .4); return cov


def boat(w, x, y, k, col=CREAM, shade=ROSE, dark=NIGHT):
    p = lambda *q: [(x + a * k, y - b * k) for a, b in q]  # noqa: E731
    w.cut(lambda d: d.polygon(p((-.22, .10), (.22, .10), (0, .50)), fill=255), col); w.cut(lambda d: d.polygon(p((0, .10), (.22, .10), (0, .50)), fill=255), shade); m = w.cut(lambda d: d.polygon(p((-.52, .24), (-.22, .10), (.22, .10), (.52, .24), (.28, -.10), (-.28, -.10)), fill=255), col); w.cut(lambda d: d.polygon(p((0, .02), (.22, .10), (.52, .24), (.28, -.10), (0, -.10)), fill=255), shade); w.cut(lambda d: d.polygon(p((-.22, .10), (.22, .10), (0, .0)), fill=255), dark); return m


exec(open(Path(__file__).with_name("murals_nine.py")).read())
if __name__ == "__main__":
    only = [int(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else range(9); sheet = Image.new("RGB", (1536, 1536), (66, 56, 104)); atlas = Image.new("RGBA", (1536, 1536))
    for i in only:
        w = Wall(); NINE[i](w); im = Image.fromarray(np.dstack([w.rgb, w.a * 255]).clip(0, 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS); atlas.paste(im, (i % 3 * 512, i // 3 * 512)); sheet.paste(im, (i % 3 * 512, i // 3 * 512), im)
    atlas.save(sys.argv[2], quality=86, method=6, exact=False); len(sys.argv) > 4 and sheet.save(sys.argv[4])
