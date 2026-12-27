"""Vesper's evening suit: the same body, face, hair and golden arm as vesper3.py, in far fewer and better cut clothes. SUIT=evening python export3d.py ...

An ivory tailcoat closed on a slant with one dark lapel, plain dark trousers with one gold line, tall boots, one glove. Rule: nothing on him that a tailor would not have a word for.
"""
import math
import numpy as np
import vesper3 as V
from splat import splat
from vesper3 import *  # noqa: F401,F403
from vesper3 import BONES, EYE, Piece, beard, box, disc, ease, eye, hair, human, join, near, normals, relax, rgb, rings, unit

IVORY, NIGHT, BLACK, LINING, GOLD, PALE, SKIN, HAIR, SUN = "#f7ecd9", "#1a1f4c", "#11102a", "#8c1f42", "#ffb52e", "#fff3cd", V.SKIN, V.HAIR, V.SUN
METAL = (GOLD, .55)


def piping(P, W, r=.0021):
    """A gold cord sewn along an edge. Paint would bleed over a big triangle; a cord cannot."""
    P, W = np.array(P), np.array(W); t = V.tube(P, [(r, r)] * len(P), "Hip", METAL, n=6); i = np.linalg.norm(t.v[:, None] - P[None], axis=2).argmin(1); t.a[:, 10:10 + len(BONES)] = W[i]; return t


def fine(p, times=2):
    for _ in range(times): p = p.finer()
    return p


def legs(p, J, k=1.):
    """The legs of somebody who runs up walls, under the cloth and the leather: the scan has them as smooth as tubes. Each line is one muscle or bone: how far down (0 hip, 1 knee, 2 ankle), how long, the angle round the leg (0 in front, half a turn behind, plus is outside), how wide, how far out"""
    v = p.v; move = np.zeros(len(v)); arms = p.a[:, [10 + BONES.index(f"{s}_{b}") for s in "LR" for b in ("Upperarm", "Forearm", "Hand")]].sum(1) > .3
    for s, sg in (("l", 1), ("r", -1)):
        a, b, c = J[f"{s}-upper-leg"], J[f"{s}-knee"], J[f"{s}-ankle"]; z = v[:, 2]; t = np.where(z > b[2], (a[2] - z) / (a[2] - b[2]), 1 + (b[2] - z) / (b[2] - c[2])); q = np.clip(t, 0, 2)[:, None]
        r = v - np.where(q < 1, a + (b - a) * q, b + (c - b) * (q - 1)); th = np.arctan2(r[:, 1] * sg, r[:, 0] + .006); d = np.zeros(len(v))
        for at, long, ang, wide, much in ((.50, .30, .75, .60, .0070), (.74, .14, -.62, .42, .0085), (.70, .15, .55, .36, .0040), (.48, .30, 2.70, .60, .0050),      # outside of the thigh; the drop above the knee, inside; the smaller one outside; behind
                                          (.99, .050, 0, .48, .0075), (1.10, .05, 0, .30, .0035), (.98, .085, .95, .30, -.0045), (.98, .085, -.95, .30, -.0045), (.86, .05, 0, .5, -.0030),      # kneecap, the knob under it, a hollow on each side of it and above it
                                          (1.02, .10, 3.14, .55, -.0040), (1.34, .17, -2.45, .62, .0125), (1.28, .15, 2.35, .60, .0100), (1.32, .16, 3.14, .22, -.0030),      # the hollow behind the knee; calf inside, lower and bigger; calf outside, higher; the line between them
                                          (1.36, .26, .62, .34, .0045), (1.42, .28, 0, .20, .0020), (1.72, .17, 1.9, .6, -.0050), (1.72, .17, -1.9, .6, -.0050), (1.70, .16, 3.14, .5, -.0040)):      # beside the shin, the shin; the leg goes in above the ankle
            w = (th - ang + math.pi) % (2 * math.pi) - math.pi; h = (t - at) / long; h = np.where((at > 1.2) & (at < 1.4) & (abs(ang) > 2) & (h > 0), h * 1.35, h); d += much * np.exp(-h * h * 1.4 - (w / wide) ** 2 * 1.4)
        move = np.where((v[:, 1] * sg > 0) & ~arms, d * ease((t - .12) / .2) * ease((1.93 - t) / .12), move)
    n = p.n.copy(); n[:, 2] *= .3; n = unit(n); p.a[:, :3] += n * (move * k)[:, None]; p.a[:, 3:6] = normals(p.v, p.f); return p


def torso(p, J, k=1.):
    """Chest, back and sleeves of the coat: cloth drawn tight over somebody who trains. The coat was ironed smooth, and with it went everything under it. Heights are along the surface, so what is wide stays wide and only the edges show"""
    v, n = p.v, p.n; x, y, z = v[:, 0], np.abs(v[:, 1]), v[:, 2]; G = lambda q, at, wide: np.exp(-((q - at) / wide) ** 2 * 1.4); up = lambda q, a, b: ease((q - a) / (b - a))  # noqa: E731
    arms = p.a[:, [10 + BONES.index(f"{s}_{b}") for s in "LR" for b in ("Upperarm", "Forearm", "Hand")]].sum(1); trunk = 1 - up(arms, .25, .75); fr, bk = up(n[:, 0], -.05, .35), up(-n[:, 0], -.05, .35)
    low = .872 - .13 * np.clip(y, 0, .085) + 1.1 * np.clip(y - .085, 0, 1)                                                    # the lower edge of the chest is nearly straight, a little lower outside, with a corner there and then steeply up into the armpit. Round, it is a breast
    front = .0092 * up(z, low - .008, low + .014) * (1 - up(z, .888, .958)) * up(y, .002, .024) * (1 - up(y, .112, .142)) - .0034 * G(z, low - .016, .012) * up(y, .010, .03) * (1 - up(y, .085, .11))
    front += -.0035 * G(y, 0, .010) * up(z, .755, .78) * (1 - up(z, .93, .95)) + .0040 * G(y, .024, .016) * up(z, .745, .77) * (1 - up(z, .835, .855)) - .0045 * G(y, .052, .013) * up(z, .75, .78) * (1 - up(z, .825, .85))   # the line down the middle, the long muscles beside it, the hollow outside those
    front += .0050 * G(z, .826 - .30 * np.clip(y - .05, 0, 1), .016) * up(y, .050, .075)                                        # the lowest ribs
    edge = .035 + .085 * up(z, .765, .875); lat = .0095 * up(z, .765, .84) * (1 - up(z, .885, .925)) * up(y, edge - .022, edge + .012)
    back = lat - .0085 * G(y, 0, .013) * up(z, .735, .77) * (1 - up(z, .925, .95)) + .0065 * G(y, .030, .016) * (1 - up(z, .80, .865)) * up(z, .735, .755)      # the furrow of the spine and the two cords beside it
    back += .0090 * G(z, .903, .034) * G(y, .078 - .25 * (z - .903), .030) - .0045 * G(z, .862 + .25 * (y - .07), .010) * G(y, .070, .030) - .0040 * G(y, .040, .012) * G(z, .905, .035)     # shoulder blade, the edge under it, the hollow between it and the spine
    d = (front * fr + back * bk) * trunk
    for s, sg in (("l", 1), ("r", -1)):                               # the arm: how far down it is (0 shoulder, 1 elbow, 2 wrist) and where round it (0 in front, a quarter turn is outside, half a turn is behind)
        a, b, c = J[f"{s}-shoulder"], J[f"{s}-elbow"], J[f"{s}-hand"]; t = ((v - a) @ (b - a)) / ((b - a) @ (b - a)); u = ((v - b) @ (c - b)) / ((c - b) @ (c - b)); low_ = u > 0; ax = np.where(low_[:, None], unit(c - b), unit(b - a)); r = v - np.where(low_[:, None], b, a); r = r - (r * ax).sum(1)[:, None] * ax
        side = np.cross(ax, [1, 0, 0]); side *= np.sign(side[:, 2:3] + 1e-9); face = np.cross(side, ax); face *= np.sign(face[:, :1] + 1e-9); th = np.arctan2((r * side).sum(1), (r * face).sum(1)); t = np.where(low_, 1 + u, np.minimum(t, 1)); e = np.zeros(len(v))
        for at, long, ang, wide, much in ((.20, .24, 1.45, 1.10, .0085), (.53, .10, 1.45, .75, -.0060),                        # the cap of the shoulder, and the notch where it ends
                                          (.60, .24, .05, .70, .0085), (.92, .10, .05, .70, -.0030), (.46, .26, 2.75, .70, .0090), (.80, .12, 3.0, .50, -.0045), (.60, .28, 1.45, .26, -.0035),      # biceps, triceps, the flat above the elbow, the line between the two
                                          (1.18, .20, .95, .65, .0070), (1.22, .22, -.90, .75, .0060), (1.60, .20, 0, 9., -.0030)):
            w = (th - ang + math.pi) % (2 * math.pi) - math.pi; e += much * np.exp(-((t - at) / long) ** 2 * 1.4 - (w / wide) ** 2 * 1.4)
        d = d + e * np.where(v[:, 1] * sg > 0, np.clip(arms * 1.3, 0, 1), 0)
    d *= (1 - ease((z - .955) / .03)) * ease((z - .722) / .025) + (arms > .5) * (1 - ease((z - .722) / .025)); p.a[:, :3] += n * (d * k)[:, None]; p.a[:, 3:6] = normals(p.v, p.f); return p


def pieces(path):
    P, J = human(path); body = legs(P["body"], J); g = lambda n: J[n]  # noqa: E731
    w = lambda p, *b: p.a[:, [10 + BONES.index(x) for x in b]].sum(1)  # noqa: E731

    def arm(p, s):                                                    # how far down the arm: 0 shoulder, 1 elbow, 2 wrist; and the angle around it
        a, b, c = g(f"{s}-shoulder"), g(f"{s}-elbow"), g(f"{s}-hand"); t = ((p.v - a) @ (b - a)) / ((b - a) @ (b - a)); u = ((p.v - b) @ (c - b)) / ((c - b) @ (c - b)); t = np.where(u > 0, 1 + u, np.minimum(t, 1)); ax = unit(c - a); e1 = unit(np.cross(ax, [0, 0, 1])); e2 = np.cross(ax, e1); r = p.v - np.where(t[:, None] < 1, a + (b - a) * t[:, None], b + (c - b) * (t[:, None] - 1)); return t, np.arctan2(r @ e2, r @ e1)
    z_eye = J["l-eye"][2]; copy = lambda: Piece(body.a.copy(), body.f)  # noqa: E731
    # ---- the head, as it was
    head, suit = body.cut(lambda p: 1.004 - p.v[:, 2]); front, back = head.cut(lambda p: -(p.v[:, 0] - J["head"][0] - .004 + np.clip(1.05 - p.v[:, 2], 0, 1) * .3)); ears = lambda p: np.abs(p.v[:, 1]) > .0665  # noqa: E731
    line = lambda p: z_eye + .036 - np.clip(p.v[:, 0] - .045, -1, 0) * .15 - .030 * ease((J["head"][0] + .018 - p.v[:, 0]) / .05) - .055 * ease((J["head"][0] - .032 - p.v[:, 0]) / .03)  # noqa: E731
    back = back.paint(lambda p: np.where(ears(p), .01, line(p) - p.v[:, 2]), HAIR)
    for dz in (.0, .012): back = back.paint(lambda p: np.where(ears(p) | (np.abs(p.v[:, 1]) < .03), .01, np.abs(p.v[:, 2] - (z_eye + .030 + dz + (J["head"][0] - p.v[:, 0]) * .22)) - .0016), (SUN, 1))
    out = [back]; notarm = lambda p: w(p, "L_Upperarm", "L_Forearm", "L_Hand", "R_Upperarm", "R_Forearm", "R_Hand") < .3  # noqa: E731
    left = lambda p: w(p, "L_Upperarm", "L_Forearm", "L_Hand") > .25  # noqa: E731
    right = lambda p: w(p, "R_Upperarm", "R_Forearm", "R_Hand") > .25  # noqa: E731

    def round_leg(p):                                                 # the angle around whichever leg this is: 0 in front, half a turn behind
        o = np.zeros(len(p.v))
        for s, sg in (("l", 1), ("r", -1)): a, b, c = g(f"{s}-upper-leg"), g(f"{s}-knee"), g(f"{s}-ankle"); z = p.v[:, 2]; t = np.clip((a[2] - z) / (a[2] - b[2]), -1, 1)[:, None]; u = np.clip((b[2] - z) / (b[2] - c[2]), 0, 1)[:, None]; r = p.v - np.where(z[:, None] > b[2], a + (b - a) * t, b + (c - b) * u); o = np.where(p.v[:, 1] * sg > 0, np.arctan2(r[:, 1] * sg, r[:, 0] + .006), o)
        return o
    # ---- trousers, and the high neck of the shirt. One gold line down the outside of each leg
    suit.a[:, 6:10] = rgb(NIGHT); suit = suit.paint(lambda p: -(p.v[:, 2] - .990 + np.clip(p.v[:, 0], 0, 1) * .25), SKIN)
    side_, suit = suit.cut(lambda p: np.where((p.v[:, 2] < .80) & notarm(p), np.abs(round_leg(p) - 1.62) - .45, 1)); suit = join(suit, fine(side_, 1).paint(near(lambda p: round_leg(p) - 1.62, .085), METAL))
    # ---- the arm that holds the light, bare, with one cuff
    lit, suit = suit.cut(lambda p: np.where(right(p), .26 - arm(p, "r")[0], 1)); lit.a[:, 6:10] = rgb(GOLD, 1); pts = np.random.default_rng(4).random((46, 2)) * [2.7, 1]

    def veins(p):
        t, q = arm(p, "r"); q = q / (2 * math.pi) + .5; D = np.stack([np.hypot((t - a) * 1.0, (((q - b + .5) % 1) - .5) * 1.5) for a, b in pts]); D.sort(0); return D[1] - D[0] - .035
    out.append(lit.paint(veins, (PALE, 1))); cuff = lit.cut(near(lambda p: arm(p, "r")[0] - 1.80, .085))[0].push(.0060); cuff.a[:, 6:10] = rgb(BLACK); cuff = cuff.paint(lambda p: .062 - np.abs(arm(p, "r")[0] - 1.80), METAL); out.append(cuff.hem(.004, BLACK))
    suit = suit.paint(lambda p: np.where(w(p, "L_Hand") > .4, -1., 1.), BLACK)
    # ---- the coat: one loose layer, smoothed from the body
    keep = 1 - ease((body.v[:, 2] - 1.0) / .02); seat = ease((.80 - body.v[:, 2]) / .06); U = relax(body.v, body.f, 10 if V.MUSCLE else 34, .55 * keep); U = V.iron(U, body.f) if V.SMOOTH > 14 else U; loose = Piece(body.a.copy(), body.f); loose.a[:, :3] = U; loose.a[:, 3:6] = normals(U, body.f); loose = torso(loose, J)
    waist = .726; slant = lambda z: -.034 + .066 * np.clip((.985 - z) / (.985 - waist), 0, 1.0) ** 1.15  # noqa: E731
    tail = lambda p: .700 + 0 * p.v[:, 0]  # noqa: E731

    def coat(p):
        z, y = p.v[:, 2], p.v[:, 1]; d = np.maximum(tail(p) - z, z - .992); 
        d = np.where(left(p), arm(p, "l")[0] - 1.80, d); return np.where(right(p), (arm(p, "r")[0] - .37) * .1, d)
    jk = loose.cut(lambda p: np.where((p.v[:, 2] > .60) & (p.v[:, 2] < 1.01), 0., 1.) - .5)[0].cut(coat)[0]; trunk = lambda p: ~left(p) & ~right(p)  # noqa: E731
    jk.push(lambda p: .0135 + .0075 * ease((.73 - p.v[:, 2]) / .06) * trunk(p) - .002 * ease(1 - np.abs(p.v[:, 2] - .755) / .05) * trunk(p) - .003 * left(p) + .0055 * ease(1 - np.abs(arm(p, 'l')[0] - .06) / .16) * (p.v[:, 2] > .9) * (p.v[:, 1] > .06) + .0045 * ease((arm(p, "l")[0] - 1.36) / .02) * left(p)); jk.a[:, 3:6] = normals(jk.v, jk.f); jk.a[:, 6:10] = rgb(IVORY)
    chest = lambda p: trunk(p) & (p.v[:, 0] > .012) & (p.v[:, 2] > waist)  # noqa: E731
    jk = jk.paint(near(lambda p: np.where(chest(p), p.v[:, 1] - slant(p.v[:, 2]), 1), .0026), METAL)                                                      # the closing edge, piped
    lap = lambda p: np.where(chest(p) & (p.v[:, 2] > .868), np.maximum(slant(p.v[:, 2]) - p.v[:, 1], p.v[:, 1] - slant(p.v[:, 2]) - .098 * np.clip((p.v[:, 2] - .868) / .058, 0, 1) + .9 * np.clip(p.v[:, 2] - .930, 0, 1)), 1)  # noqa: E731
    lapel = fine(jk.cut(lap)[0]).push(.0042); lapel.a[:, 6:10] = rgb(NIGHT); lapel = lapel.paint(lambda p: -lap(p) - .0038, METAL); out.append(lapel.hem(.0045, NIGHT))   # one lapel, folded back over the heart
    jk = jk.paint(lambda p: np.where(left(p), 1.40 - arm(p, "l")[0], 1), NIGHT).paint(near(lambda p: np.where(left(p), arm(p, "l")[0] - 1.40, 1), .016), METAL).paint(lambda p: np.where(right(p), .335 - arm(p, "r")[0], 1), METAL)
    eclipse = lambda p, r, y, z: np.where(trunk(p) & (p.v[:, 0] < -.02), np.hypot(p.v[:, 1] - y, p.v[:, 2] - z) - r, 1)  # noqa: E731
    jk = jk.paint(lambda p: eclipse(p, .036, 0, .858), METAL).paint(lambda p: eclipse(p, .0315, .0062, .8625), IVORY)                                      # a thin new moon on his back: it is what we look at most
    jk = jk.paint(near(lambda p: np.where(trunk(p) & (p.v[:, 0] < -.01) & (p.v[:, 2] > .705) & (p.v[:, 2] < .806), p.v[:, 1], 1), .0009), "#c9b9a4"); out.append(jk.hem(.010, LINING))
    out.append(suit.cut(lambda p: np.where(w(p, "L_Hand") > .3, 1, coat(p) + np.where(left(p) | right(p), .05, .014)))[1].cut(lambda p: np.where(notarm(p), .215 - p.v[:, 2], -1))[0])

    def on(y, z, lift=0.):                                            # the point of the coat's front at (y, z), and which way it faces
        d = np.hypot(jk.v[:, 1] - y, jk.v[:, 2] - z) + (jk.v[:, 0] < .01) * 9; i = np.argsort(d)[:6]; k = 1 / (d[i] + 1e-4); n = unit((jk.n[i] * k[:, None]).sum(0)); o = np.array([(jk.v[i, 0] * k).sum() / k.sum(), y, z]); return o + n * lift, n
    for z in (.905, .862, .819, .776): o, n = on(slant(z) + .0125, z, .001); out += [disc(o, n, .0058, BLACK, "Spine2" if z > .84 else "Spine1", k=16), disc(o, n, .0047, METAL, "Spine2" if z > .84 else "Spine1", dome=.0028, lift=.0010, k=16)]
    o, n = on(.0, .940, .003); o, n = on(slant(.948) + .001, .948, .0035); out += [disc(o, n, .0190, BLACK, "Spine2", k=36), disc(o, n, .0170, (GOLD, 1), "Spine2", lift=.0014, dome=.003, k=36), disc(o, n, .0128, BLACK, "Spine2", lift=.0036, dome=.002, shift=(.0026, .0020), k=36)]   # the eclipse, small, where the coat closes
    # ---- the skirts: two long tails, open in front, that hang from the waist and follow each leg
    ring = jk.v[(np.abs(jk.v[:, 2] - .722) < .006) & trunk(jk)]; ang = np.arctan2(ring[:, 1], ring[:, 0] - .0); rad = np.hypot(ring[:, 0], ring[:, 1]); o_ = np.argsort(ang); ang, rad = ang[o_], rad[o_]
    for sg in (1, -1):
        n, rows = 27, 15; a0, a1 = math.radians(52), math.radians(179.4); q = np.linspace(a0, a1, n); hip_ = suit.v[(suit.v[:, 1] * sg > 0) & notarm(suit)]; ha, hr = np.arctan2(np.abs(hip_[:, 1]), hip_[:, 0]), np.hypot(hip_[:, 0], hip_[:, 1]); R, W = [], []; th = f"{'L' if sg > 0 else 'R'}_Thigh"
        back_ = ease((q - a0) / (a1 - a0) * 1.25); t = np.linspace(0, 1, rows)[:, None]; drop = (.050 + .205 * back_) * t; rr = np.interp(q * sg, ang, rad, period=2 * math.pi) + .002 + .030 * t ** .8 * (.55 + .45 * back_)
        for j in range(rows):                                         # wide enough for whoever is wearing it, then ironed smooth
            for i in range(n):
                on_ = (np.abs(hip_[:, 2] - .728 + drop[j, i]) < .014) & (np.abs(ha - q[i]) < .14)
                if 1 < j < 10 and on_.any(): rr[j, i] = max(rr[j, i], hr[on_].max() + .012)
        for _ in range(8): g_ = np.pad(rr, 1, mode="edge"); rr[1:] = ((g_[:-2, 1:-1] + g_[2:, 1:-1] + g_[1:-1, :-2] + g_[1:-1, 2:]) / 4 * .6 + rr * .4)[1:]
        rr = rr - .0045 * (1 - ease(t * 6)) + .003 * ease(t * 2) + .0035 * np.sin(q * 9 + sg) * t
        for side in (0, 1):
            for j in range(rows):
                for i, a in enumerate(q):
                    u_ = t[j, 0]; r_ = rr[j, i] - .0045 * side; R.append([math.cos(a) * r_, math.sin(a) * r_ * sg + sg * .004 * u_, .728 - drop[j, i]]); m_ = .62 * float(ease(u_ * 1.5 * (.4 + .6 * back_[i]))); w_ = np.zeros(len(BONES)); w_[BONES.index(th)] = m_; w_[BONES.index("Hip")] = 1 - m_; W.append(w_)
        k_ = rows * n; F = [t if (s == 0) == (sg > 0) else t[::-1] for s in (0, 1) for j in range(rows - 1) for i in range(n - 1) for b in [s * k_ + j * n + i] for t in ((b, b + n, b + 1), (b + 1, b + n, b + n + 1))]
        rim = [(j * n, (j + 1) * n) for j in range(rows - 1)] + [((rows - 1) * n + i, (rows - 1) * n + i + 1) for i in range(n - 1)] + [((j + 1) * n + n - 1, j * n + n - 1) for j in range(rows - 1)]; F += [t if sg > 0 else t[::-1] for a, b in rim for t in ((a, b, a + k_), (b, b + k_, a + k_))]
        sk = Piece.make(np.array(R), np.array(F), np.array(W), IVORY); V_ = np.array(R[:k_]).reshape(rows, n, 3); du, dv = np.gradient(V_, axis=1), np.gradient(V_, axis=0); N_ = unit(np.cross(dv, du) * sg).reshape(-1, 3); sk.a[:, 3:6] = np.concatenate([N_, -N_]); sk.a[k_:, 6:10] = rgb(LINING); path_ = [j * n for j in range(rows)] + [(rows - 1) * n + i for i in range(1, n)] + [j * n + n - 1 for j in range(rows - 2, -1, -1)]; out += [sk, piping([R[i] for i in path_], [W[i] for i in path_])]
    # ---- collar: high, close, open at the throat, lined in wine
    q = np.radians(np.linspace(40, 320, 49)); m = len(q); rows = 7; R = []
    for side in (0, 1):
        for j in range(rows):
            t = j / (rows - 1); r = 1.0 + .20 * t ** 1.6 - .065 * side
            for a in q: b = .5 - .5 * math.cos(a); R.append([J["neck"][0] - .004 + math.cos(a) * .050 * r, math.sin(a) * .049 * r, .970 + t * (.030 + .026 * b) - .012 * math.cos(a)])
    F = [t if s == 0 else t[::-1] for s in (0, 1) for j in range(rows - 1) for i in range(m - 1) for b in [s * rows * m + j * m + i] for t in ((b, b + 1, b + m), (b + 1, b + m + 1, b + m))]; e = (rows - 1) * m; F += [t for i in range(m - 1) for t in ((e + i, e + i + 1, e + rows * m + i), (e + i + 1, e + rows * m + i + 1, e + rows * m + i))]
    F += [t for i, fl in ((0, 0), (m - 1, 1)) for j in range(rows - 1) for x in [((j * m + i, (j + 1) * m + i, (rows + j) * m + i), ((j + 1) * m + i, (rows + j + 1) * m + i, (rows + j) * m + i))] for t in (x if fl else [y[::-1] for y in x])]; W = np.zeros((len(R), len(BONES))); W[:, BONES.index("Neck")] = .55; W[:, BONES.index("Spine2")] = .45
    col = Piece.make(np.array(R), np.array(F), W, IVORY); col.a[rows * m:, 6:10] = rgb(LINING); path_ = [j * m for j in range(rows)] + [e + i for i in range(1, m)] + [j * m + m - 1 for j in range(rows - 2, -1, -1)]; out += [col, piping([R[i] for i in path_], [W[i] for i in path_], .0017)]
    # ---- where a cape hangs: a narrow dark yoke behind, and two small clasps
    top = lambda p: .938 + .30 * np.clip(p.v[:, 0] + .012, 0, 1)  # noqa: E731
    yoke = loose.cut(lambda p: np.maximum(np.maximum(top(p) - p.v[:, 2], p.v[:, 2] - .995), np.maximum(np.abs(p.v[:, 1]) - .108, p.v[:, 0] - .014)))[0]; yoke.push(.0190); yoke.a[:, 3:6] = normals(yoke.v, yoke.f); yoke.a[:, 6:10] = rgb(NIGHT); yoke = fine(yoke, 1).paint(lambda p: p.v[:, 2] - top(p) - .0040, METAL); out.append(yoke.hem(.005, GOLD))
    # ---- a slim belt over the coat
    bl = jk.cut(lambda p: np.where(trunk(p), np.abs(p.v[:, 2] - .737 + .05 * p.v[:, 1]) - .0072, 1))[0].push(.0040); bl.a[:, 6:10] = rgb(BLACK); out.append(bl.hem(.005, BLACK)); o, n = on(slant(.737) - .004, .737, .0065); n = unit(n * [1, 1, 0]); out += [disc(o, n, .0128, METAL, "Hip", dome=.002, k=28), disc(o, n, .0092, BLACK, "Hip", lift=.0022, dome=.001, shift=(.0019, .0014), k=28)]
    # ---- tall boots, plain, with a small heel. They end under the knee, lower behind, so that it can bend. The top edge is cut last: smoothed after the cut it was in tatters
    for s, sg in (("l", 1), ("r", -1)):
        S_ = s.upper(); an, kn = g(f"{s}-ankle"), g(f"{s}-knee"); cut_ = lambda p: kn[2] - .062 + .026 * ease((p.v[:, 0] - kn[0]) / .035) - .012 * ease((kn[0] - p.v[:, 0]) / .03)  # noqa: E731
        ft = copy().cut(lambda p: np.where((p.v[:, 1] * sg > 0) & notarm(p), p.v[:, 2] - cut_(p) - .022, 1))[0]; Q = relax(ft.v, ft.f, 16, .5 * ease((.085 - ft.v[:, 2]) / .04) + .05 + .09 * ease((.10 - ft.v[:, 2]) / .04)); Q[:, 2] = np.maximum(Q[:, 2], .012); ft.a[:, :3] = Q; ft.a[:, 3:6] = normals(Q, ft.f); toe = ease((Q[:, 0] - .06) / .06)
        ft.a[:, :3] += ft.n * (.0078 + .0030 * toe + .0017 * ease((.11 - Q[:, 2]) / .05) + .0014 * ease((Q[:, 2] - cut_(ft) + .012) / .012))[:, None]; ft.a[:, 2] = np.maximum(ft.a[:, 2], .014); ft.a[:, 3:6] = normals(ft.v, ft.f); ft.a[:, 6:10] = rgb(BLACK); ft = ft.tidy()
        high, low_b = ft.cut(lambda p: cut_(p) - .04 - p.v[:, 2]); b = join(fine(high, 2).cut(lambda p: p.v[:, 2] - cut_(p))[0].paint(lambda p: cut_(p) - .0062 - p.v[:, 2], METAL), low_b).paint(near(lambda p: np.where(p.v[:, 0] > an[0] - .01, p.v[:, 2] - .098 + (p.v[:, 0] - an[0]) * .35, 1), .0013), "#3a3768").cut(lambda p: .021 - p.v[:, 2])[0]; out.append(b.hem(.009, BLACK))
        low_ = b.v[b.v[:, 2] < .040][:, :2]; c = low_.mean(0); a = np.linspace(0, 2 * math.pi, 48, endpoint=False); D = np.stack([np.cos(a), np.sin(a)], 1); sup = (low_ @ D.T).max(0); H = np.array([np.linalg.solve(np.stack([D[i], D[(i + 1) % 48]]), [sup[i], sup[(i + 1) % 48]]) for i in range(48)]); H = (H + np.roll(H, 1, 0) + np.roll(H, -1, 0)) / 3
        lv = [(0, .97, BLACK), (.012, 1.01, BLACK), (.0121, 1.02, METAL), (.0165, 1.02, METAL), (.0166, 1.01, BLACK), (.030, .96, BLACK)]; n = 48; arch = lambda x: ease((x - c[0] + .020) / .02) * (1 - ease((x - c[0] - .030) / .04))  # noqa: E731
        R = np.array([[*(c + (h - c) * k), z + .010 * arch(h[0]) * (z < .012) + .010 * ease((h[0] - c[0] - .055) / .04) * (z < .012)] for z, k, _ in lv for h in H] + [[*c, .008], [*c, .032]]); F = [t for j in range(len(lv) - 1) for i in range(n) for t in ((j * n + i, j * n + (i + 1) % n, (j + 1) * n + i), (j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))] + [(len(R) - 2, (i + 1) % n, i) for i in range(n)] + [(len(R) - 1, (len(lv) - 1) * n + i, (len(lv) - 1) * n + (i + 1) % n) for i in range(n)]
        so = Piece.make(R, np.array(F), f"{S_}_Foot", BLACK)
        for j, (_, _, co) in enumerate(lv): so.a[j * n:(j + 1) * n, 6:10] = rgb(*co) if isinstance(co, tuple) else rgb(co)
        out.append(so)
    # ---- hair, eyes, lashes and the smooth light on his face, exactly as in vesper3.py
    out.append(hair(J, head)); out.append(rings(J, back)); r = P["ball"] * EYE * .97
    for s, sg in (("l", 1), ("r", -1)): c = P["eye0"] * [1, sg, 1]; c = c - [r - P["ball"] * 1.12, 0, 0]; b_ = f"{s.upper()}_Eye" if f"{s.upper()}_Eye" in BONES else "Head"; V.EYES[b_] = c; out.append(eye(c, r, sg, b_))
    lash = P["lash"].cut(lambda p: z_eye - .0015 - p.v[:, 2])[0]; lash.push(.0007); lash.f = np.concatenate([lash.f, lash.f[:, ::-1]]); print("triangles", [len(p.f) for p in out])
    front = front.weld(); v = front.v; e = J["l-eye"]; under = np.minimum(1, np.maximum(0, 1 - np.hypot((np.abs(v[:, 1]) - abs(e[1])) / .026, (v[:, 2] - e[2] + .024) / .013)) * 2.2); front.a[:, :3] = relax(v, front.f, 40, .5 * under)
    c = np.array([J["head"][0] - .004, 0, e[2] - .012]); ball = unit((front.v - c) * [1 / .080 ** 2, 1 / .066 ** 2, 1 / .100 ** 2]); own = normals(front.v, front.f); nose = np.clip(1 - np.hypot(front.v[:, 1] / .016, (front.v[:, 2] - e[2] + .028) / .024), 0, 1)[:, None]; keep = ease((front.v[:, 2] - e[2] + .088) / .022)[:, None]; k = (.84 - .30 * nose) * keep; front.a[:, 3:6] = unit(ball * k + own * (1 - k))
    front.a[:, 10 + len(BONES):] *= ease((front.v[:, 2] - front.v[:, 2].min() - .002) / .022)[:, None]
    return {"body": join(*out).weld().tidy(), "face": front.tidy(), "lash": lash.weld().tidy(), "beard": beard(front, J).tidy()}, J
