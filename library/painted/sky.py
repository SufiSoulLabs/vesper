"""Paints a sky all the way round, in any colours, for library/parts/painted.js. Free, ours, nothing fetched. Needs numpy and Pillow.
   python3 library/painted/sky.py OUT.jpg [--mood dusk] [--seed 3] [--sun .30] [--clouds 1] [--size 4096]        about half a minute.   --mood list shows the moods
The left edge meets the right one. The bottom is the horizon, the top is straight above. --sun: where it stands, 0 to 1 from left to right.
How: a gradient that knows where the sun is, wisps, heaps of cloud built from balls that carry smaller balls, each lit from the sun's side. Then all of it is painted over with some 150,000 strokes, large ones first, that follow the edges:
that last step is what makes it a painting. A new mood is seven colours: MOODS. Look at three or four seeds and take the best; the one subject is the tallest heap, so keep --clouds near 1."""
import sys, argparse, numpy as np
from PIL import Image, ImageFilter
#         high above        halfway          at the horizon    round the sun     cloud in light    cloud's own       cloud in shade
MOODS = {
 'dusk':  [(58, 72, 140), (128, 118, 186), (232, 164, 178), (255, 204, 138), (255, 238, 206), (196, 186, 218), (112, 122, 172)],
 'noon':  [(38, 104, 176), (92, 160, 212), (196, 222, 226), (255, 236, 176), (255, 252, 240), (214, 226, 238), (134, 164, 200)],
 'gold':  [(70, 86, 112), (168, 150, 138), (244, 196, 132), (255, 226, 150), (255, 240, 204), (222, 182, 152), (136, 112, 122)],
 'rain':  [(66, 80, 98), (108, 126, 140), (168, 180, 180), (206, 212, 200), (208, 214, 210), (146, 160, 168), (84, 98, 116)],
 'night': [(12, 18, 50), (28, 40, 86), (70, 84, 134), (150, 160, 196), (164, 176, 214), (72, 86, 138), (30, 40, 84)],
 'rose':  [(116, 92, 146), (198, 132, 160), (250, 190, 178), (255, 226, 190), (255, 240, 226), (232, 176, 186), (164, 118, 156)],
}
def noise(w, h, cells, rng, rows=None):                              # soft noise that joins left and right
    rows = rows or max(2, round(cells * h / w)); g = rng.random((rows + 2, cells)); g = np.concatenate([g, g[:, :2]], 1)
    x = np.linspace(0, cells, w, endpoint=False); y = np.linspace(0, rows, h, endpoint=False); i, j = x.astype(int), y.astype(int); f, k = x - i, y - j; f = f * f * (3 - 2 * f); k = (k * k * (3 - 2 * k))[:, None]
    a = g[j][:, i] * (1 - f) + g[j][:, i + 1] * f; b = g[j + 1][:, i] * (1 - f) + g[j + 1][:, i + 1] * f; return a * (1 - k) + b * k
def fbm(w, h, cells, rng, n=5, rows=None): return sum(noise(w, h, cells * 2 ** i, rng, rows and rows * 2 ** i) * .5 ** i for i in range(n)) / sum(.5 ** i for i in range(n))
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def mix(a, b, k): return a + (b - a) * k[..., None]
def underpaint(W, H, mood, sun, clouds, rng):
    top, half, low, glow, lit, own, shade = [np.array(c, float) / 255 for c in MOODS[mood]]; X = np.arange(W) / W; e = 1 - (np.arange(H) + .5) / H; E = np.repeat(e[:, None], W, 1)      # e: 0 horizon, 1 above
    away = np.abs((X - sun + .5) % 1 - .5) * 2; A = np.repeat(away[None], H, 0)                                                                                                    # 0 at the sun, 1 behind you
    img = np.ones((H, W, 3)) * low; img = mix(img, half, step(.02, .42 , E + .10 * A)); img = mix(img, top, step(.30, .95, E + .16 * A)); img = mix(img, glow, np.exp(-(A / .34) ** 2 - (E / .20) ** 2) * .95); img = mix(img, np.minimum(1, glow * .75 + .28), np.exp(-(A / .085) ** 2 - ((E - .035) / .085) ** 2) * .9)
    wisp = fbm(W, H, 5, rng, 5, 14); lean = np.stack([np.roll(wisp[r], int((1 - e[r]) * W * .16)) for r in range(H)]); img = mix(img, half * .45 + low * .35 + lit * .20, step(.56, .80, lean) * step(.22, .5, E) * (1 - step(.75, .98, E)) * .62)
    rough = fbm(W, H, 26, rng, 4) - .5; fine = fbm(W, H, 90, rng, 3) - .5
    def heap(cx, base, wide, tall, far):                             # far: 0 near, 1 lost in the air
        balls = []; ratio = W / H
        def tower(x0, w, t, lift):                                   # rows of balls from the top down, each row wider and overlapping the last
            v = 1.
            while v > 0:
                r = w * (.62 - .16 * v) * rng.uniform(.8, 1.2); span = w * min(1, .30 + (1 - v) ** .5 * .85) * (1 + .26 * np.sin(v * 7 + x0 * 50)) - r * .35; u = -span + rng.random() * r * .6
                while u <= span:
                    q = r * rng.uniform(.72, 1.2); y = v * t - (u / max(span, .001)) ** 2 * r * ratio * .7 + rng.uniform(-.25, .25) * r * ratio; balls.append((lift + v, x0 + u, base + y, q))
                    for _ in range(5): a = rng.uniform(-.2, 3.34); z = q * rng.uniform(.22, .55); balls.append((lift + v - .002, x0 + u + np.cos(a) * q * .84, base + y + np.sin(a) * q * .84 * ratio, z))
                    u += r * rng.uniform(.75, 1.05)
                v -= r * ratio * .62 / t
        tower(cx, wide * .62, tall, 2)
        for q in rng.permutation([-1, 1]): tower(cx + q * wide * rng.uniform(.62, .85), wide * rng.uniform(.42, .58), tall * rng.uniform(.38, .66), 1)
        tower(cx + rng.uniform(-.3, .3) * wide, wide * .8, tall * rng.uniform(.22, .34), 0)
        for v, x, y, r in sorted(balls, key=lambda b: -b[0]):       # the high and distant ones first, the front ones over them
            R = int(r * W * 1.3) + 2; px, py = int(x * W), int((1 - y) * H); y0, y1 = max(0, py - R), min(H, py + R)
            if y1 <= y0: continue
            ix = np.arange(px - R, px + R) % W; iy = np.arange(y0, y1); gx, gy = np.meshgrid(np.arange(-R, R) / (r * W), (iy - py) / (r * W)); wob = rough[np.ix_(iy, ix)] * .62 + fine[np.ix_(iy, ix)] * .30; d = np.hypot(gx, gy * 1.08) + wob
            z = np.sqrt(np.clip(1 - np.clip(d, 0, 1) ** 2, 0, 1)); side = (sun - x + .5) % 1 - .5; lx = np.clip(side * 5, -.8, .8); small = gx * lx - gy * .74 + z * .30; bx = np.clip((((ix / W - cx + .5) % 1) - .5) / wide, -1.2, 1.2)[None]; by = np.clip((e[iy][:, None] - base) / tall, 0, 1); big = bx * (1 if side > 0 else -1) * .80 + (by - .42) * .85      # the whole heap has a light side and a dark one; each ball only ruffles that
            L = big * .78 + small * .46 + wob * .42 + .06 + .16 * step(.25, 0, big) * z
            c = mix(np.broadcast_to(shade, gx.shape + (3,)), own, step(-.16, .12, L)); warm = lit * (1 - .30 * abs(side) * 2) + own * .30 * abs(side) * 2; c = mix(c, warm, step(.30, .52, L)); c = mix(c, np.minimum(1, warm * 1.06 + .02), step(.74, .92, L))
            foot = step(0, tall * .55 + .02, np.repeat(e[iy][:, None], 2 * R, 1) - base + .015); c = mix(mix(np.broadcast_to(low * .72 + shade * .28, c.shape), c, .30 + .70 * foot), low, np.full(gx.shape, far * .62)); a = (1 - step(.93, 1.0, d)) * (.25 + .75 * foot); view = img[np.ix_(iy, ix)]; img[np.ix_(iy, ix)] = mix(view, c, a)
    for i in range(int(20 * clouds)): heap(rng.random(), .01 + rng.random() * .02, rng.uniform(.016, .040), rng.uniform(.03, .07), .72)
    for i in range(int(11 * clouds)): heap((i + rng.uniform(.1, .9)) / 11, .012, rng.uniform(.022, .050), rng.uniform(.07, .16), .34)
    for x, t in [(sun + .072, .32), (sun - .13, .22), (sun + .25, .27), (sun + .45, .33), (sun - .34, .25)][:max(1, round(5 * clouds))]: heap((x + rng.uniform(-.012, .012)) % 1, .012, rng.uniform(.040, .056), t * rng.uniform(.9, 1.1), 0)      # the subject stands beside the sun, not in front of it. A game shows a sixth of the way round at once: one whole heap must fit in that
    return np.clip(img, 0, 1), top
def strokes(img, rng):
    H, W, _ = img.shape; out = np.asarray(Image.fromarray((img * 255).astype('u1')).filter(ImageFilter.GaussianBlur(W / 170))).astype(float) / 255; k = W / 2048 * .62
    soft = np.asarray(Image.fromarray((img.mean(2) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(3 * k + .5))).astype(float); gy, gx = np.gradient(soft); hard = np.hypot(gx, gy)
    brushes = {}
    def brush(L, B, a):                                              # a worn flat brush: hairs along it, a dry end
        key = (L, B, a)
        if key in brushes: return brushes[key]
        n = int(np.hypot(L, B)) + 2; y, x = np.mgrid[-n:n + 1, -n:n + 1]; t = a * np.pi / 16; u, v = (x * np.cos(t) + y * np.sin(t)) / L, (-x * np.sin(t) + y * np.cos(t)) / B; hair = np.random.default_rng(a * 7 + L).random(41)[np.clip(((v + 1) * 20).astype(int), 0, 40)]
        m = np.clip((1 - np.abs(v) ** 3) * 1.4, 0, 1) * np.clip((1 - np.abs(u) ** 5) * 1.2 - hair * .75 * np.clip(u + .35, 0, 1), 0, 1) * (np.abs(u) < 1) * (np.abs(v) < 1) * (.72 + .28 * hair); brushes[key] = (n, m); return brushes[key]
    for L, B, count, only in [(34, 11, 20000, 0), (19, 6, 44000, 0), (10, 3.4, 60000, 1.1), (5.5, 1.9, 60000, 2.6)]:      # the small ones only where there is something to draw
        xs, ys = rng.integers(0, W, count), rng.integers(0, H, count)
        for x, y in zip(xs, ys):
            if only and hard[y, x] < only / k * .6: continue
            a = np.arctan2(gy[y, x], gx[y, x]) + np.pi / 2 if hard[y, x] > .35 / k else -.12 + .5 * np.sin(x / W * 12.566 + y / H * 5); n, m = brush(max(3, round(L * k)), max(1.2, B * k), int(round(a / np.pi * 16)) % 16); y0, y1 = max(0, y - n), min(H, y + n + 1); ix = np.arange(x - n, x + n + 1) % W
            al = m[y0 - y + n:y1 - y + n][..., None] * .86; c = img[y, x] * (1 + rng.normal(0, .016)) + rng.normal(0, .007, 3); s = np.s_[y0:y1]
            if ix[0] < ix[-1]: q = out[s, ix[0]:ix[-1] + 1]; q += (c - q) * al
            else: out[s, ix] += (c - out[s, ix]) * al
    return np.clip(out, 0, 1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--mood', default='dusk'); p.add_argument('--seed', type=int, default=3); p.add_argument('--sun', type=float, default=.30); p.add_argument('--clouds', type=float, default=1); p.add_argument('--size', type=int, default=4096); a = p.parse_args()
    if a.mood == 'list': print(' '.join(MOODS)); sys.exit()
    rng = np.random.default_rng(a.seed); under, top = underpaint(a.size, a.size * 3 // 8, a.mood, a.sun % 1, a.clouds, rng); img = strokes(under, rng)
    if a.mood in ('night', 'dusk'):                                  # stars last, or the brush smears them. Only where the sky is open and deep
        H, W, _ = img.shape
        for _ in range(700 if a.mood == 'night' else 170):
            x, y = rng.integers(1, W - 1), rng.integers(1, int(H * .6)); b = rng.random() ** 3
            if np.abs(under[y, x] - top).sum() < .36: img[y, x] += (1 - img[y, x]) * (.35 + .65 * b); img[y, x - 1:x + 2] += .22 * b; img[y - 1:y + 2, x] += .22 * b
    img = np.clip(img, 0, 1); Image.fromarray((img * 255).astype('u1')).save(a.out, quality=88, subsampling=0); print(a.out)
