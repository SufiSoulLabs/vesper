"""The wanderer: a small person in an inherited coat, with a lantern hanging from the tip of the hood.

Built from code with charkit (see .claude/skills/character-animation-pipeline). About 1 unit tall, faces +X, left is +Y.
"""
import math
from pathlib import Path

import numpy as np
from charkit import Character, Vector, smooth
from svgpng import svg2png

SKIN, INK = "#dda379", "#2b1a2c"
RED, RED_D, RED_L = "#d8492f", "#a52f2b", "#ee6f47"
LIP = "#8a3a35"
FACES = ("idle", "blink", "curious", "surprised", "happy", "sad", "skeptical")

# ------------------------------------------------------------------ face, drawn by hand in a 1000 x 1000 square
# eye: (open above, open below, lid tilt: + lifts the inner end), gaze (x, y), pupil size, light in the eye, brow (height, tilt, bend)
LOOK = {
    "idle":      dict(l=(50, 46, 0), r=(58, 48, 0), gaze=(12, -2), size=1, light=1, bl=(-112, 6, 12), br=(-122, 8, 14)),
    "curious":   dict(l=(62, 52, 0), r=(80, 54, 0), gaze=(24, -20), size=1, light=1.2, bl=(-116, -4, 10), br=(-162, 6, 26)),
    "surprised": dict(l=(92, 66, 0), r=(96, 68, 0), gaze=(8, -6), size=.72, light=1.3, bl=(-168, 8, 26), br=(-176, 8, 28)),
    "sad":       dict(l=(34, 44, 24), r=(38, 44, 24), gaze=(-8, 26), size=1, light=0, bl=(-104, 40, 4), br=(-108, 42, 4)),
    "skeptical": dict(l=(20, 42, -6), r=(34, 44, -8), gaze=(-34, 2), size=.95, light=.6, bl=(-78, -14, 4), br=(-120, -4, 16)),
}


def _eye(x, side, spec, gaze, size, light, uid):
    up, low, tilt = spec
    w, y = 64, 590
    a, b = (x - w, y - side * tilt * (1 if side > 0 else 1)), (x + w, y + side * tilt)      # side: -1 is on the left of the picture
    if side > 0:
        a, b = (x - w, y - tilt), (x + w, y + tilt)
    else:
        a, b = (x - w, y + tilt), (x + w, y - tilt)
    top = f"C{a[0] + 14} {a[1] - up * 1.36} {b[0] - 14} {b[1] - up * 1.36} {b[0]} {b[1]}"
    under = f"C{b[0] - 10} {b[1] + low * 1.3} {a[0] + 10} {a[1] + low * 1.3} {a[0]} {a[1]}"
    gx, gy = x + gaze[0], y + gaze[1]
    out = (f'<clipPath id="{uid}"><path d="M{a[0]} {a[1]}{top}{under}Z"/></clipPath>'
           f'<path d="M{a[0]} {a[1]}{top}{under}Z" fill="#fff4e2"/><g clip-path="url(#{uid})">'
           f'<ellipse cx="{gx}" cy="{gy}" rx="{43 * size}" ry="{56 * size}" fill="{INK}"/>')
    if light:                                                        # their own lantern, reflected
        out += (f'<path d="M{gx - 29 * size} {gy + 14 * size}Q{gx} {gy + 62 * size} {gx + 29 * size} {gy + 14 * size}Q{gx} {gy + 34 * size} '
                f'{gx - 29 * size} {gy + 14 * size}Z" fill="#f2a33a" opacity="{min(1, .85 * light)}"/>'
                f'<circle cx="{gx + 14 * size}" cy="{gy - 22 * size}" r="{12 * light}" fill="#ffe9b0"/>')
    else:
        out += f'<circle cx="{gx + 12}" cy="{gy - 16}" r="7" fill="#b9a7b8"/>'
    out += '</g>'
    lash = a if side < 0 else b
    out += (f'<path d="M{a[0]} {a[1]}{top}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/>'
            f'<path d="M{lash[0]} {lash[1]}l{side * 20} -14" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>')
    return out


def _brow(x, side, spec):
    h, tilt, bend = spec
    y = 590 + h
    inner, outer = (x - side * 52, y - tilt), (x + side * 62, y + tilt * .7)
    mid = (x, y - bend)
    return (f'<path d="M{inner[0]} {inner[1] - 13}Q{mid[0]} {mid[1] - 17} {outer[0]} {outer[1]}Q{mid[0]} {mid[1] + 13} {inner[0]} {inner[1] + 13}'
            f'Q{inner[0] - side * 9} {inner[1]} {inner[0]} {inner[1] - 13}Z" fill="{INK}"/>')


MOUTH = {
    "idle": f'<path d="M462 782Q506 800 546 774" fill="none" stroke="{LIP}" stroke-width="14" stroke-linecap="round"/>',
    "blink": f'<path d="M462 782Q506 800 546 774" fill="none" stroke="{LIP}" stroke-width="14" stroke-linecap="round"/>',
    "curious": f'<path d="M484 786Q508 762 534 780Q534 812 508 812Q486 810 484 786Z" fill="{LIP}"/>',
    "surprised": f'<path d="M470 796Q474 756 506 756Q540 758 540 800Q538 846 504 846Q470 842 470 796Z" fill="{LIP}"/>'
                 f'<path d="M482 826Q506 806 530 826Q520 844 504 844Q490 842 482 826Z" fill="#d9776a"/>',
    "happy": f'<path d="M418 752Q500 790 588 742Q584 852 506 858Q428 854 418 752Z" fill="{LIP}"/>'
             f'<path d="M430 760Q500 790 578 752L574 780Q540 796 512 797V776L500 777V798Q464 797 436 786Z" fill="#fff4e2"/>'
             f'<path d="M452 834Q504 800 556 832Q536 858 506 858Q472 856 452 834Z" fill="#d9776a"/>',
    "sad": f'<path d="M456 808Q482 776 508 788Q532 780 550 804" fill="none" stroke="{LIP}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
    "skeptical": f'<path d="M456 790Q512 798 560 764" fill="none" stroke="{LIP}" stroke-width="14" stroke-linecap="round"/><path d="M566 750Q576 764 566 780" fill="none" stroke="{LIP}" stroke-width="9" stroke-linecap="round"/>',
}


def face_svg(name):
    out = [f'<rect width="1000" height="1000" fill="{SKIN}"/>']
    warm = {"happy": .95, "sad": .35}.get(name, .6)
    for x in (238, 762):
        out.append(f'<ellipse cx="{x}" cy="716" rx="72" ry="44" fill="#e3765a" opacity="{warm}"/>')
    for x, y in ((352, 700), (322, 722), (374, 728), (640, 698), (668, 722), (618, 726)):
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#a9623f"/>')
    for x, s in ((325, -1), (675, 1)):
        if name in ("blink", "happy"):
            d = f"M{x - 62} 600Q{x} 652 {x + 62} 600" if name == "blink" else f"M{x - 64} 626Q{x} 518 {x + 64} 626"
            out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
            out.append(_brow(x, s, (-112, 6, 12) if name == "blink" else (-136, 6, 26)))
        else:
            k = LOOK[name]
            out.append(_eye(x, s, k["l" if s < 0 else "r"], k["gaze"], k["size"], k["light"], f"e{x}"))
            out.append(_brow(x, s, k["bl" if s < 0 else "br"]))
    out.append(MOUTH[name])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{"".join(out)}</svg>'


def make_faces(folder, pixel=False):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = {}
    for n in FACES:
        out[n] = folder / f"{n}.png"
        svg2png(bytestring=face_svg(n).encode(), write_to=str(out[n]), output_width=1000, output_height=1000)
    return out


# ------------------------------------------------------------------ coat: one surface, so pockets and patches can sit on it
TOP, HEM = .725, .185


def coat(q, t, lift=0.0):
    """q: angle from the front, + toward the character's left. t: 0 at the neck, 1 at the hem."""
    r = np.interp(t, [0, .10, .22, .45, .7, .9, 1], [.050, .083, .101, .124, .160, .198, .212])
    k = smooth((t - .2) / .8)
    r *= 1 + k * (.060 * math.cos(6 * q + .7) + .035 * math.cos(3 * q - 1.1))
    r += lift
    z = TOP + (HEM - TOP) * t - k * (.022 * math.cos(q + math.pi) + .012 * math.sin(3 * q + .6))
    return Vector((r * .93 * math.cos(q) - .02 * k, r * math.sin(q), z))


def coat_weights(v):
    z = v[2]
    if z > .47:
        return Character.by_height((.66, "Spine2"), (.56, "Spine1"), (.47, "Hip"))(v)
    a = smooth((.47 - z) / .24)
    q = math.atan2(v[1], v[0] + .02)
    w = {n: max(0, math.cos(q - m)) ** 2 for n, m in (("HemF", 0), ("HemL", math.pi / 2), ("HemB", math.pi), ("HemR", -math.pi / 2))}
    return {"Hip": 1 - a, **{n: a * x for n, x in w.items() if x > 1e-4}}


def sheet(c, name, f, nu, nv, mat, weights, closed=False):
    """A surface f(u, v) with u, v from 0 to 1."""
    us = [i / (nu if closed else nu - 1) for i in range(nu)]
    verts = [f(u, j / (nv - 1)) for j in range(nv) for u in us]
    faces = [(j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i)[::-1]
             for j in range(nv - 1) for i in range(nu if closed else nu - 1)]
    return c.mesh(name, verts, faces, mat, weights)


TAIL = [(-.055, 0, 1.00), (-.105, 0, 1.105), (-.085, 0, 1.22), (.02, 0, 1.30), (.135, 0, 1.285), (.205, 0, 1.20)]
TIP = Vector(TAIL[-1])


def tail_weights(v):
    keys = [(Vector(TAIL[0]), "Head"), (Vector(TAIL[1]), "Tail1"), (Vector(TAIL[2]), "Tail1"), (Vector(TAIL[3]), "Tail2"),
            (Vector(TAIL[4]), "Tail3"), (TIP, "Tail3")]
    w = {}
    for p, b in keys:
        w[b] = w.get(b, 0) + 1 / ((Vector(v) - p).length ** 4 + 1e-7)
    s = sum(w.values())
    return {b: x / s for b, x in w.items() if x / s > .01}


def build(faces, pixel=False):
    c = Character(extra_bones=[
        ("Tail1", "Head", TAIL[1], TAIL[2]), ("Tail2", "Tail1", TAIL[2], TAIL[3]), ("Tail3", "Tail2", TAIL[3], TAIL[4]),
        ("Lamp", "Tail3", TIP, TIP - Vector((0, 0, .12))),
        ("HemF", "Hip", (.09, 0, .44), (.15, 0, .2)), ("HemB", "Hip", (-.11, 0, .44), (-.19, 0, .2)),
        ("HemL", "Hip", (-.01, .11, .44), (-.01, .19, .2)), ("HemR", "Hip", (-.01, -.11, .44), (-.01, -.19, .2))])
    for n, col, shade, rim in (
            ("skin", SKIN, "#bd7e5b", None), ("nose", "#d38a66", "#b96f52", None), ("red", RED, RED_D, None), ("hood", RED, RED_D, None),
            ("rim", RED_L, "#c94631", None), ("inside", "#5c1d2c", "#4a1626", None), ("hair", "#3d2440", INK, None),
            ("patch", "#e9b44c", "#c48a35", None), ("patch2", "#4f8f8b", "#38706f", None), ("thread", "#fff0d4", None, None),
            ("sockl", "#e9b44c", "#c48a35", None), ("sockr", "#4f8f8b", "#38706f", None), ("boot", "#4a2c33", "#331d28", None),
            ("sole", "#c99a72", "#a87c5b", None), ("iron", "#3a2433", "#2b1a2c", None), ("glass", "#ffe08a", None, "#ffc04d"),
            ("flame", "#fff8dc", None, None), ("feather", "#f7ead2", "#cfc0b4", None)):
        c.material(n, col, shade, rim)
    c.load_faces(faces)

    # ---- head and face
    c.part("base", "body")
    H = Vector((0, 0, .885))
    c.ball("face", H, (.150, .160, .150), "face", "Head", n=72, uv=lambda v: ((v.y + .17) / .34, (v.z - .715) / .34))
    c.ball("nose", (.151, 0, .852), (.024, .025, .019), "nose", "Head", n=24)

    # hood: a shell with an opening, a rolled edge, and the long tip
    hc, hr, oc, orad = Vector((-.022, 0, .895)), (.176, .190, .178), (0, .868), (.136, .134)
    c.ball("hood", hc, hr, "hood", "Head", n=128,
           keep=lambda p: p.x < .0 or ((p.y - oc[0]) / orad[0]) ** 2 + ((p.z - oc[1]) / orad[1]) ** 2 > 1)
    edge = []
    for q in np.linspace(0, 2 * math.pi, 49):
        y, z = oc[0] + orad[0] * math.sin(q), oc[1] + orad[1] * math.cos(q)
        s = max(0, 1 - (y / hr[1]) ** 2 - ((z - hc.z) / hr[2]) ** 2)
        edge.append((hc.x + hr[0] * math.sqrt(s), y, z))
    c.tube("hood_edge", edge, [.0135] * 49, "rim", "Head", n=14, sub=2, caps=False)
    c.tube("tail", TAIL, [.128, .088, .058, .040, .026, .012], "hood", tail_weights, n=36, sub=10)
    c.tube("tail_band", [Vector(TAIL[3]).lerp(Vector(TAIL[4]), t) + Vector((0, 0, .012 * math.sin(math.pi * t))) for t in (.32, .42, .52)],
           [.0385, .0385, .036], "patch", tail_weights, n=28)

    # lantern
    c.tube("string", [TIP, TIP - Vector((0, 0, .022)), TIP - Vector((0, 0, .044))], [.004] * 3, "iron", "Lamp", n=8)
    L = TIP - Vector((0, 0, .088))
    c.ball("lamp_glass", L, (.034, .034, .036), "glass", "Lamp", n=28)
    c.tube("lamp_cap", [L + Vector((0, 0, .050)), L + Vector((0, 0, .038)), L + Vector((0, 0, .026))], [.008, .020, .032], "iron", "Lamp", n=20)
    c.tube("lamp_base", [L - Vector((0, 0, .028)), L - Vector((0, 0, .040))], [.027, .023], "iron", "Lamp", n=20)
    for k in range(4):
        d = Vector((math.cos(k * math.pi / 2 + .5), math.sin(k * math.pi / 2 + .5), 0))
        c.tube(f"lamp_rib{k}", [L + d * .029 + Vector((0, 0, .028)), L + d * .037, L + d * .026 - Vector((0, 0, .03))], [.0032] * 3, "iron", "Lamp", n=8)

    # hair escaping from the hood: uneven on purpose
    for k, (y0, y1, z1, r) in enumerate(((.02, -.075, .945, .030), (.035, -.018, .950, .028), (.05, .050, .965, .024),
                                         (-.05, -.112, .905, .024), (.08, .100, .925, .020))):
        x = lambda y, z, e=0: .150 * math.sqrt(max(.02, 1 - (y / .16) ** 2 - ((z - .885) / .15) ** 2)) + e  # noqa: E731
        ym, zm = (y0 + y1) / 2 + .008, .992
        c.tube(f"lock{k}", [(x(y0, 1.012, .012), y0, 1.012), (x(ym, zm, .014), ym, zm), (x(y1, z1 + .02, .012), y1 * .92, z1 + .02), (x(y1, z1, .006), y1, z1)],
               [(r * .5, r), (r * .5, r), (r * .35, r * .62), .002], "hair", "Head", n=16)

    # ---- coat
    sheet(c, "coat", lambda u, v: coat(2 * math.pi * u, v), 120, 44, "red", coat_weights, closed=True)
    sheet(c, "coat_in", lambda u, v: coat(2 * math.pi * u, .3 + .69 * v, -.006), 120, 24, "inside", coat_weights, closed=True)
    c.tube("hem", [coat(2 * math.pi * k / 72, 1, -.002) for k in range(73)], [.0075] * 73, "rim", coat_weights, n=10, sub=2, caps=False)
    # the closing edge runs down the front, off centre, with two big buttons that do not match
    seam = lambda t: .16 + .10 * t  # noqa: E731
    sheet(c, "placket", lambda u, v: coat(seam(.14 + .85 * v) + (u - .5) * (.17 - .08 * v), .14 + .85 * v, .0045), 6, 40, "rim", coat_weights)
    for k, (t, m) in enumerate(((.27, "patch"), (.43, "thread"))):
        c.ball(f"button{k}", coat(seam(t), t, .009), (.010, .019, .019), m, coat_weights, n=20)
    # cowl
    c.tube("cowl", [(.0, 0, .665), (.0, 0, .700), (-.005, 0, .735), (-.01, 0, .770)], [(.085, .092), (.122, .134), (.128, .138), (.098, .112)], "hood",
           c.by_height((.78, "Neck"), (.68, "Spine2")), n=44)

    # pocket on the right, too full; patches from other people's clothes
    def pad(name, q, t, dq, dt, mat, puff=0.0, lift=.005):
        def f(u, v):
            b = puff * (math.sin(math.pi * u) ** .6) * (math.sin(math.pi * min(1, v * .85 + .15)) ** .6)
            return coat(q + (u - .5) * dq * (1 - .06 * abs(v - .5)), t + (v - .5) * dt, lift + b)
        sheet(c, name, f, 14, 14, mat, coat_weights)
    pad("pocket", -.78, .60, .62, .17, "red", .022)
    pad("pocket_lip", -.78, .515, .66, .035, "rim", .010, .016)
    top = coat(-.78, .50, .012)
    c.tube("feather", [top, top + Vector((.006, -.016, .055)), top + Vector((-.004, -.046, .100))], [.003, (.004, .018), .002], "feather", coat_weights, n=12)
    c.tube("feather2", [top + Vector((0, .02, 0)), top + Vector((.004, .024, .03)), top + Vector((.004, .036, .045))], [.004, .010, .003], "patch2", coat_weights, n=12)
    pad("patch_a", .92, .77, .40, .15, "patch")
    pad("patch_b", 2.5, .62, .46, .17, "patch2")
    pad("patch_c", -2.2, .85, .34, .13, "patch")
    for name, q, t, dq, dt in (("a", .92, .77, .40, .15), ("b", 2.5, .62, .46, .17), ("c", -2.2, .85, .34, .13)):
        for k in range(12):
            side, f = divmod(k, 3)
            f = (f + .5) / 3 - .5
            qq, tt, d = ((q + f * dq, t - dt / 2, (0, .022)), (q + f * dq, t + dt / 2, (0, .022)),
                         (q - dq / 2, t + f * dt, (.07, 0)), (q + dq / 2, t + f * dt, (.07, 0)))[side]
            c.tube(f"st_{name}{k}", [coat(qq - d[0] / 2, tt - d[1] / 2, .008), coat(qq + d[0] / 2, tt + d[1] / 2, .008)], [.0030] * 2, "thread", coat_weights, n=6, sub=1)

    # ---- sleeves that hide the hands
    for s, sign in (("L", 1), ("R", -1)):
        sh, h = c.joint(f"{s}_Upperarm"), c.joint(f"{s}_Hand")
        ax = (h - sh).normalized()
        w = c.arm_weights(s)
        a = sh - ax * .012 - Vector((0, sign * .012, 0))
        c.ball(f"{s}_shoulder", a, .046, "red", f"{s}_Clavicle", n=28)
        c.tube(f"{s}_sleeve", [a, sh.lerp(h, .35), sh.lerp(h, .7), sh.lerp(h, 1.0), sh.lerp(h, 1.18)], [.046, .045, .050, .060, .066], "red", w, n=36)
        c.tube(f"{s}_cuff", [sh.lerp(h, 1.10), sh.lerp(h, 1.20)], [.0675, .0700], "rim" if s == "R" else "patch2", f"{s}_Forearm", n=36, sub=3)
        c.tube(f"{s}_dark", [sh.lerp(h, 1.195), sh.lerp(h, 1.207)], [.060, .060], "inside", f"{s}_Forearm", n=30, sub=2)
        c.ball(f"{s}_hand", sh.lerp(h, 1.22), (.026, .026, .030), "skin", f"{s}_Hand", n=20)

        # ---- thin legs, odd socks, boots a size too big
        leg = c.by_height((.42, "Hip"), (.36, f"{s}_Thigh"), (.28, f"{s}_Thigh"), (.2, f"{s}_Calf"), (0, f"{s}_Calf"))
        c.tube(f"{s}_leg", [(0, sign * .044, .42), (0, sign * .047, .24), (0, sign * .05, .07)], [.034, .027, .024], "sockl" if s == "L" else "sockr", leg)
        c.tube(f"{s}_shaft", [(-.002, sign * .05, .055), (-.004, sign * .05, .10), (-.006, sign * .05, .135)], [.040, .038, .044], "boot", f"{s}_Calf", n=26)
        c.tube(f"{s}_turn", [(-.006, sign * .05, .125), (-.006, sign * .05, .148)], [.0475, .0475], "sole", f"{s}_Calf", n=26, sub=3)
        c.ball(f"{s}_boot", (.032, sign * .054, .040), (.082, .048, .042), "boot", f"{s}_Foot")
        c.ball(f"{s}_toe", (.074, sign * .056, .040), (.046, .047, .038), "boot", f"{s}_Foot")
        c.ball(f"{s}_sole", (.036, sign * .054, .011), (.088, .051, .015), "sole", f"{s}_Foot")
    c.wear()
    return c
