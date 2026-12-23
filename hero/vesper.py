"""Vesper: a hero who drinks the city's light. Built from code with charkit; faces +X, left is +Y.

build(faces, side="give" or "keep") returns the same person after two kinds of choices.
"""
import math
from pathlib import Path

import numpy as np
from charkit import Character, Vector, smooth
from svgpng import svg2png

INK = "#0d0b1e"
SIDES = {
    "give": dict(jacket=("#2b3566", "#1a2047", "#5570c4"), panel=("#3c4a86", "#273264"), scarf=("#ff5b3a", "#c2324a"), light=("#ffd75e", "#ff9d3f", "#fff6cf"),
                 pants=("#1d2140", "#12142b", "#3a4684"), hair=("#1b1833", "#0f0d20"), streak=("#ffe08a", "#ffb04a"), skin=("#b9764f", "#8b4f3f"), eye="#ffc23d", boot=("#30345c", "#1c1f3d")),
    "keep": dict(jacket=("#1c1730", "#100c1e", "#6a3f9c"), panel=("#33244f", "#1f1533"), scarf=("#5b2a86", "#35164f"), light=("#e9c8ff", "#a65cff", "#ffffff"),
                 pants=("#15121f", "#0b0913", "#4a2f73"), hair=("#e8dcf5", "#a992c9"), streak=("#b46bff", "#7a35d6"), skin=("#a26a58", "#744348"), eye="#c17bff", boot=("#231b38", "#130e20")),
}
FACES = ("idle", "blink", "angry", "skeptical", "surprised", "sad", "happy")

# eye: open above, open below, slant (+ lifts the outer end); gaze; brow: height at inner end, height at outer end
LOOK = {
    "idle":      dict(l=(26, 20, 12), r=(26, 20, 12), gaze=(8, 0), size=1, bl=(-58, -82), br=(-58, -84)),
    "angry":     dict(l=(15, 20, 18), r=(15, 20, 18), gaze=(6, 2), size=.9, bl=(-26, -84), br=(-26, -84)),
    "skeptical": dict(l=(17, 18, 10), r=(27, 20, 13), gaze=(-20, 0), size=1, bl=(-46, -66), br=(-78, -116)),
    "surprised": dict(l=(44, 32, 8), r=(44, 32, 8), gaze=(4, 0), size=.72, bl=(-108, -108), br=(-110, -110)),
    "sad":       dict(l=(20, 20, -6), r=(20, 20, -6), gaze=(-6, 9), size=1, bl=(-100, -62), br=(-100, -62)),
}
MOUTHS = {
    "idle": '<path d="M448 806Q506 812 556 796" {l}/>', "blink": '<path d="M448 806Q506 812 556 796" {l}/>',
    "angry": '<path d="M436 796L566 790L556 832L450 836Z" fill="#fff4e6" stroke="{ink}" stroke-width="11" stroke-linejoin="round"/><path d="M444 815L560 811M478 796V834M524 793V832" stroke="{ink}" stroke-width="5"/>',
    "skeptical": '<path d="M446 812Q520 822 578 776" {l}/><path d="M582 760Q594 776 584 792" {l}/>',
    "surprised": '<path d="M470 796Q502 780 534 796Q540 846 502 850Q464 846 470 796Z" fill="#5c1a2c" stroke="{ink}" stroke-width="9"/>',
    "sad": '<path d="M452 822Q504 790 552 820" {l}/>',
    "happy": '<path d="M430 782Q506 806 584 768Q570 852 506 858Q446 854 430 782Z" fill="#5c1a2c" stroke="{ink}" stroke-width="9" stroke-linejoin="round"/><path d="M438 786Q506 808 576 774L570 800Q506 824 446 808Z" fill="#fff4e6"/>',
}


def face_svg(name, p):
    skin, shade = p["skin"]
    out = [f'<rect width="1000" height="1000" fill="{skin}"/>',
           f'<path d="M0 700Q180 760 300 1000H0ZM1000 700Q820 760 700 1000H1000Z" fill="{shade}"/><rect y="940" width="60" height="60" fill="{skin}"/>',                    # the jaw turns away
           f'<path d="M512 560L546 716Q520 736 478 724L500 712Z" fill="{shade}"/>'                                       # nose: a plane of shadow
           f'<path d="M470 722Q506 744 544 716" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>',
           f'<path d="M476 868Q506 882 534 866" fill="none" stroke="{shade}" stroke-width="12" stroke-linecap="round"/>']
    glow = p["light"]
    crack = "M300 1000L262 880L226 806L300 742L262 676L318 628M226 806L188 770M300 742L372 748L398 792M262 880L340 902"   # light under the skin
    out.append(f'<path d="{crack}" fill="none" stroke="{glow[1]}" stroke-width="26" stroke-linejoin="round"/>'
               f'<path d="{crack}" fill="none" stroke="{glow[2]}" stroke-width="11" stroke-linejoin="round"/>')
    for x, s in ((325, -1), (675, 1)):
        y, w = 588, 78
        lit = s < 0 or p is SIDES["keep"]
        if name in ("blink", "happy"):
            d = f"M{x - w} {y - 4}Q{x} {y + 34} {x + w} {y - 4}" if name == "blink" else f"M{x - w} {y + 14}Q{x} {y - 50} {x + w} {y + 14}"
            out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
            b = (-58, -82) if name == "blink" else (-92, -100)
        else:
            k = LOOK[name]
            up, low, sl = k["l" if s < 0 else "r"]
            inner, outer = (x - s * w, y + sl), (x + s * w, y - sl)
            lid = f"M{inner[0]} {inner[1]}C{x - s * 34} {y - up * 1.75} {x + s * 40} {y - up * 1.75 - sl} {outer[0]} {outer[1]}"
            under = f"C{x + s * 40} {y + low * 1.5} {x - s * 26} {y + low * 1.6} {inner[0]} {inner[1]}Z"
            gx, gy, z = x + k["gaze"][0], y + k["gaze"][1] - 4, k["size"]
            out.append(f'<clipPath id="c{x}"><path d="{lid}{under}"/></clipPath><path d="{lid}{under}" fill="{glow[2] if lit else "#fff4e6"}"/><g clip-path="url(#c{x})">')
            out.append(f'<circle cx="{gx}" cy="{gy}" r="{40 * z}" fill="{glow[1] if lit else INK}"/><circle cx="{gx}" cy="{gy}" r="{24 * z}" fill="{"#ffffff" if lit else p["eye"]}"/>'
                       + ("" if lit else f'<circle cx="{gx}" cy="{gy}" r="{14 * z}" fill="{INK}"/><circle cx="{gx + 12}" cy="{gy - 13}" r="7" fill="#fff"/>') + "</g>")
            out.append(f'<path d="{lid}l{s * 26} {-10}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>')
            b = k["bl" if s < 0 else "br"]
        i, o = (x - s * 78, y + b[0]), (x + s * 98, y + b[1])
        m = (x + s * 40, min(i[1], o[1]) - 14 + (abs(i[1] - o[1]) * .1))
        out.append(f'<path d="M{i[0]} {i[1] - 18}L{m[0]} {m[1] - 14}L{o[0]} {o[1] + 10}L{m[0]} {m[1] + 14}L{i[0] + s * 6} {i[1] + 18}Z" fill="{p["hair"][0] if p is SIDES["give"] else INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    line = f'fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"'
    out.append(MOUTHS[name].replace("{l}", line).replace("{ink}", INK))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{"".join(out)}</svg>'


def make_faces(folder, pixel=False, side="give"):
    folder = Path(folder) / side
    folder.mkdir(parents=True, exist_ok=True)
    out = {}
    for n in FACES:
        out[n] = folder / f"{n}.png"
        svg2png(bytestring=face_svg(n, SIDES[side]).encode(), write_to=str(out[n]), output_width=1000, output_height=1000)
    return out


HZ, HH = .845, .112                                                   # head: middle and half height


def head(q, v):
    h = math.cos(math.pi * v)
    s = max(1e-4, math.sin(math.pi * v)) ** .78
    jaw = max(0, -h)
    y = .094 * s * (1 - .40 * jaw ** 1.4) * math.sin(q)
    x = .098 * s * (1 - .16 * jaw) * math.cos(q) + (.016 * jaw ** 2 if math.cos(q) > 0 else -.004 * jaw)
    return Vector((x, y, HZ + HH * h))


def surface(c, name, f, nu, nv, mat, weights, closed=False, uv=None):
    us = [i / (nu if closed else nu - 1) for i in range(nu)]
    verts = [f(u, j / (nv - 1)) for j in range(nv) for u in us]
    faces = [(j * nu + i, (j + 1) * nu + i, (j + 1) * nu + (i + 1) % nu, j * nu + (i + 1) % nu) for j in range(nv - 1) for i in range(nu if closed else nu - 1)]
    return c.mesh(name, verts, faces, mat, weights, uv)


def lock(c, name, pts, width, thick, mat, bone="Head"):
    """A pointed, flat lock of hair."""
    n = len(pts)
    prof = [math.sin(math.pi * min(1, .30 + .70 * i / (n - 1))) ** .8 + .02 for i in range(n)]
    c.tube(name, pts, [(max(.0015, thick * p), max(.0015, width * p)) for p in prof], mat, bone, n=14, sub=7)


SCARF = {"A": [(-.045, .030, .700), (-.110, .040, .565), (-.145, .050, .405), (-.175, .055, .235)],
         "B": [(-.045, -.022, .700), (-.100, -.034, .590), (-.135, -.042, .465), (-.165, -.048, .335)]}


def scarf_weights(k):
    P = [Vector(p) for p in SCARF[k]]

    def f(v):
        z = v[2]
        for i in range(3):
            if z >= P[i + 1].z:
                t = smooth((P[i].z - z) / (P[i].z - P[i + 1].z))
                here, nxt = f"Sc{k}{i + 1}", f"Sc{k}{min(3, i + 2)}"
                return {here: 1} if here == nxt else {here: 1 - t * .5, nxt: t * .5} if t < 1 else {nxt: 1}
        return {f"Sc{k}3": 1}
    return f


def hand(c, s, sign, mat, spread):
    """Palm, four fingers and a thumb, along the line of the forearm."""
    e, h = c.joint(f"{s}_Forearm"), c.joint(f"{s}_Hand")
    ax = (h - e).normalized()
    fwd = Vector((1, 0, 0))
    out = ax.cross(fwd).normalized()
    b = f"{s}_Hand"
    c.tube(f"hand{s}:palm", [h - ax * .004, h + ax * .016, h + ax * .036], [(.0175, .0125), (.021, .0135), (.020, .012)], mat, b, n=18)
    for k in range(4):
        o = (k - 1.5) * .0105
        root = h + ax * .032 + fwd * o
        L = (.030, .036, .034, .026)[3 - k]
        if spread:
            d = (ax + fwd * o * 26 * spread).normalized()
            pts = [root, root + d * L * .55 - out * sign * .003, root + d * L * 1.15 + out * sign * .003]
        else:                                                      # a fist
            pts = [root, root + ax * .013 - out * sign * -.010, root + ax * .002 - out * sign * -.021]
        c.tube(f"hand{s}:f{k}", pts, [.0072, .0066, .0045], mat, b, n=10, sub=5)
    t = h + ax * .010 + fwd * .017
    c.tube(f"hand{s}:thumb", [t, t + fwd * .015 + ax * .010, t + fwd * (.024 if spread else .010) + ax * .026], [.008, .0075, .005], mat, b, n=10, sub=5)


def build(faces, pixel=False, side="give"):
    p = SIDES[side]
    bones = []
    for k in "AB":
        for i in range(3):
            bones.append((f"Sc{k}{i + 1}", "Spine2" if i == 0 else f"Sc{k}{i}", SCARF[k][i], SCARF[k][i + 1]))
    c = Character(extra_bones=bones)
    m = c.material
    m("skin", *p["skin"])
    m("jacket", p["jacket"][0], p["jacket"][1], p["jacket"][2], rim_at=.80)
    m("panel", *p["panel"])
    m("scarf", *p["scarf"])
    m("light", *p["light"], rim_at=.62)
    m("hot", p["light"][2])
    m("line", p["light"][0])
    m("pants", p["pants"][0], p["pants"][1], p["pants"][2], rim_at=.82)
    m("hair", *p["hair"])
    m("streak", *p["streak"])
    m("boot", *p["boot"])
    m("black", INK)
    m("plate", p["panel"][0], p["jacket"][1], p["jacket"][2], rim_at=.7)
    c.load_faces(faces)
    c.part("base", "body")

    # ---- head
    surface(c, "head:face", lambda u, v: head(2 * math.pi * u, v), 64, 40, "face", "Head", closed=True, uv=lambda v: ((v.y + .105) / .21, (v.z - HZ + .112) / .224))
    c.tube("head:nose", [(.094, 0, .848), (.104, 0, .830), (.110, 0, .815), (.098, 0, .806)], [(.004, .006), (.006, .009), (.008, .012), (.004, .008)], "skin", "Head", n=14)
    c.tube("neck:neck", [(-.008, 0, .655), (-.010, 0, .700), (-.006, 0, .765)], [.038, .035, .037], "skin", c.by_height((.75, "Head"), (.69, "Neck"), (.66, "Spine2")))
    for sign in (1, -1):
        c.ball(f"ear{sign}:ear", (-.008, sign * .092, .835), (.018, .010, .026), "skin", "Head", n=18)
    # hair: shaved low, swept up and over from their left to their right
    c.ball("hair:cap", (-.010, 0, HZ + .006), (.101, .098, .114), "hair", "Head", n=90,
           keep=lambda q: q.z > .846 + max(0, q.x - .040) * 1.25 + (0 if q.x > -.03 else (q.x + .03) * .9))
    rows = [(-.070, .074, .030, .7), (-.045, .088, .036, 1.0), (-.016, .092, .040, 1.15), (.015, .090, .038, 1.1), (.044, .080, .034, .9), (.068, .062, .028, .6)]
    for i, (y, x, w, k) in enumerate(rows):                       # front row: up off the forehead, then back
        z = .925 - abs(y) * .35
        lock(c, f"h{i}:lock", [(x - .020, y, z - .012), (x + .014 * k, y - .010, z + .040 * k), (x - .022, y - .030, z + .086 * k), (x - .085, y - .055, z + .112 * k), (x - .135, y - .062, z + .090 * k)],
             w * .80, .020, "streak" if i == 2 else "hair")
    for i, (y, w, k) in enumerate(((-.062, .034, .8), (-.024, .042, 1.0), (.018, .042, 1.0), (.056, .034, .8))):      # crown
        lock(c, f"g{i}:lock", [(.030, y, .935), (-.010, y - .010, .985 + .018 * k), (-.070, y - .022, 1.000 + .016 * k), (-.130, y - .034, .975 + .012 * k), (-.172, y - .030, .930)], w, .024, "hair")
    for i, (y, w) in enumerate(((-.060, .032), (-.012, .038), (.040, .034))):                                          # back
        lock(c, f"b{i}:lock", [(-.060, y, .965), (-.110, y, .925), (-.128, y - .006, .870), (-.150, y - .012, .835)], w, .022, "hair")
    lock(c, "fall1:lock", [(.074, -.030, .950), (.112, -.048, .940), (.116, -.070, .900), (.096, -.080, .862)], .017, .009, "streak")   # one lock that never stays up
    lock(c, "fall2:lock", [(.076, -.052, .940), (.100, -.074, .922), (.094, -.092, .888)], .013, .008, "hair")

    # ---- torso
    spine = c.by_height((.64, "Spine2"), (.57, "Spine2"), (.52, "Spine1"), (.46, "Hip"))
    prof = [(.430, .056, .050), (.452, .050, .040), (.480, .045, .030), (.520, .049, .032), (.565, .060, .052), (.612, .066, .078), (.648, .056, .080), (.676, .040, .052), (.695, .032, .034)]

    def torso(q, z, lift=0.0):
        a, b = (np.interp(z, [r[0] for r in prof], [r[i] for r in prof]) for i in (1, 2))
        cq, sq = math.cos(q), math.sin(q)
        e = .86                                                       # a little boxier than an ellipse
        return Vector((math.copysign(abs(cq) ** e, cq) * (a + lift) + .004, math.copysign(abs(sq) ** e, sq) * (b + lift), z))
    zs = lambda v, a=.430, b=.695: a + (b - a) * v  # noqa: E731
    surface(c, "torso:jacket", lambda u, v: torso(2 * math.pi * u, zs(1 - v)), 64, 40, "jacket", spine, closed=True)
    # a yoke that comes to a point, a lit seam below it, and darker flanks
    low = lambda q: .606 - .040 * max(0, math.cos(q)) ** 6 + .014 * math.cos(2 * q) * -1  # noqa: E731
    surface(c, "yoke:panel", lambda u, v: torso(2 * math.pi * u, low(2 * math.pi * u) + (.688 - low(2 * math.pi * u)) * (1 - v), .0038), 72, 12, "panel", spine, closed=True)
    surface(c, "seam:light", lambda u, v: torso((u - .5) * (.13 - .05 * v), zs(1 - v, .432, .575), .0050), 5, 24, "line", spine)
    for sign in (1, -1):
        surface(c, f"flank{sign}:p", lambda u, v: torso(sign * (.62 + .25 * v + u * (1.25 - .35 * v)), zs(1 - v, .470, .588 - .012 * u), .0030)
                if sign < 0 else torso(sign * (.62 + .25 * v + (1 - u) * (1.25 - .35 * v)), zs(1 - v, .470, .588 - .012 * (1 - u)), .0030), 14, 12, "pants", spine)
    # sign on the back and chest: a dark sun with a bright edge
    for tag, q0, z0, r in (("f", 0, .612, .030), ("b", math.pi, .598, .036)):
        n = torso(q0, z0) - torso(q0, z0, -.02)
        n.normalize()
        up = Vector((0, 0, 1))
        sd = up.cross(n).normalized()
        o = torso(q0, z0, .0125)
        for nm, rr, off, mat, dx in (("sun", 1.0, 0, "light", 0), ("moon", .80, .002, "black", .13)):
            surface(c, f"{nm}{tag}:disc", lambda u, v: o + n * (off - .010 * v * v * (r / .036)) + (sd * math.cos(2 * math.pi * u) + up * math.sin(2 * math.pi * u)) * (r * rr * v + 1e-5) + (sd + up) * dx * r, 30, 5, mat, spine, closed=True)
    # belt
    c.tube("belt:belt", [(.002, 0, .446), (.002, 0, .466)], [(.0560, .0480), (.0535, .0430)], "black", "Hip", n=48, sub=3)
    c.ball("buckle:b", (.057, 0, .456), (.006, .017, .013), "line", "Hip", n=16)
    c.ball("pouch:p", (.012, -.056, .432), (.022, .012, .024), "panel", "Hip", n=18)

    # ---- scarf
    ring = [(.062 * math.cos(a) - .006, .064 * math.sin(a), .708 + .010 * math.cos(a) * -1 + .006 * math.sin(3 * a)) for a in np.linspace(0, 2 * math.pi, 25)]
    c.tube("scarf1:wrap", ring, [(.019, .023)] * 25, "scarf", c.by_height((.74, "Neck"), (.68, "Spine2")), n=16, sub=2, caps=False)
    ring = [(.066 * math.cos(a) - .010, .070 * math.sin(a), .690 - .010 * math.cos(a) + .008 * math.sin(2 * a + 1)) for a in np.linspace(0, 2 * math.pi, 25)]
    c.tube("scarf2:wrap", ring, [(.015, .022)] * 25, "scarf", "Spine2", n=16, sub=2, caps=False)
    for k in "AB":
        P = [Vector(q) for q in SCARF[k]]

        def tail(u, v, P=P, k=k):
            f = v * 3
            i = min(2, int(f))
            t = f - i
            a, b, d, e = P[max(0, i - 1)], P[i], P[i + 1], P[min(3, i + 2)]
            q = .5 * ((2 * b) + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3)
            w = (.018 + .036 * smooth(v * 1.5)) * (1 - .55 * max(0, v - .72) / .28) * (1 if k == "A" else .82)
            ragged = .030 * v ** 6 * (1 if u < .5 else -1.2) * (1 - abs(2 * u - 1) * .2)
            return q + Vector((.010 * math.sin(6 * u + 5 * v), (u - .5) * 2 * w, ragged))
        surface(c, f"scarf{k}:tail", tail, 12, 34, "scarf", scarf_weights(k))

    # ---- arms: their left is dressed, their right is light
    for s, sign in (("L", 1), ("R", -1)):
        sh, el, h = c.joint(f"{s}_Upperarm"), c.joint(f"{s}_Forearm"), c.joint(f"{s}_Hand")
        w = c.arm_weights(s)
        a = sh + Vector((0, -sign * .004, .000))
        if s == "L":
            c.ball("armL:shoulder", a, (.040, .038, .040), "jacket", "L_Clavicle", n=30)
            c.tube("armL:sleeve", [a, sh.lerp(el, .5), el, el.lerp(h, .45), el.lerp(h, .86)], [.036, .034, .028, .031, .025], "jacket", w, n=28)
            c.tube("bandL:band", [sh.lerp(el, .42), sh.lerp(el, .60)], [.0365, .0350], "panel", w, n=28, sub=4)
            c.tube("cuffL:cuff", [el.lerp(h, .60), el.lerp(h, .96)], [.0335, .0290], "black", "L_Forearm", n=28, sub=4)
            c.tube("cuffL2:cuff", [el.lerp(h, .60), el.lerp(h, .66)], [.0350, .0350], "line", "L_Forearm", n=28, sub=2)
            c.ball("guard:g", a + Vector((-.002, .006, .008)), (.052, .046, .046), "black", "L_Clavicle", n=60, keep=lambda q, a=a: q.z > a.z - .006 + (q.y - a.y) * .25)
            c.ball("guard2:g", a + Vector((-.002, .006, .008)), (.0545, .0485, .0485), "line", "L_Clavicle", n=80, keep=lambda q, a=a: 0 < q.z - (a.z - .006 + (q.y - a.y) * .25) < .008)
            hand(c, s, sign, "black", 0)
        else:
            c.ball("armR:shoulder", a, (.035, .034, .036), "light", "R_Clavicle", n=30)
            c.tube("armR:arm", [a, sh.lerp(el, .5), el, el.lerp(h, .40), h], [.032, .0315, .0245, .0285, .0165], "light", w, n=28)
            # what is left of the sleeve: torn plates that hold on
            c.ball("plateR0:p", a + Vector((-.002, -.004, .006)), (.046, .043, .043), "plate", "R_Clavicle", n=60,
                   keep=lambda q, a=a: q.z > a.z - .004 + .016 * math.sin(150 * q.x) + (.010 if q.x > 0 else -.010))
            ax = (h - sh).normalized()
            for i, (t0, t1, q0, q1, r) in enumerate(((.22, .40, -2.6, .2, .0385), (.60, .80, -1.2, 1.7, .0345), (.74, .95, 2.2, 4.2, .0290))):
                u1 = Vector((1, 0, 0)).cross(ax).normalized()
                u2 = ax.cross(u1)

                def plate(u, v, t0=t0, t1=t1, q0=q0, q1=q1, r=r):
                    q = q0 + (q1 - q0) * u
                    t = t0 + (t1 - t0) * v + .035 * (abs(((u * 3) % 1) - .5) - .25) * (1 if v > .5 else -1)
                    return sh.lerp(h, t) + (u1 * math.cos(q) + u2 * math.sin(q)) * r
                surface(c, f"plateR{i + 1}:p", plate, 25, 7, "plate", w)
            hand(c, s, sign, "light", .55)

    # ---- legs
    c.ball("legR:h", (-.002, 0, .428), (.053, .046, .044), "pants", "Hip", n=32)
    for s, sign in (("L", 1), ("R", -1)):
        w = c.by_height((.44, "Hip"), (.375, f"{s}_Thigh"), (.29, f"{s}_Thigh"), (.19, f"{s}_Calf"), (0, f"{s}_Calf"))
        c.tube(f"leg{s}:leg", [(0, sign * .034, .432), (.004, sign * .042, .345), (.004, sign * .046, .245), (-.008, sign * .048, .185), (0, sign * .050, .085)],
               [(.048, .036), (.043, .035), (.029, .025), (.032, .026), (.021, .020)], "pants", w, n=30)
        c.ball(f"knee{s}:k", (.018, sign * .046, .246), (.018, .021, .030), "panel", w, n=20)
        c.tube(f"boot{s}:shaft", [(-.006, sign * .049, .172), (-.006, sign * .050, .115), (.000, sign * .050, .050)], [.036, .029, .025], "boot", f"{s}_Calf", n=26)
        c.tube(f"bootc{s}:cuff", [(.012, sign * .049, .158), (.000, sign * .049, .180)], [.0365, .0385], "black", f"{s}_Calf", n=26, sub=3)
        c.tube(f"boots{s}:strap", [(-.003, sign * .050, .082), (-.003, sign * .050, .092)], [.0295, .0300], "line", f"{s}_Calf", n=26, sub=2)
        c.ball(f"boot{s}:foot", (.022, sign * .053, .034), (.056, .028, .030), "boot", f"{s}_Foot", n=30)
        c.ball(f"boot{s}:toe", (.060, sign * .055, .026), (.040, .027, .020), "boot", f"{s}_Foot", n=26)
        c.ball(f"sole{s}:sole", (.034, sign * .054, .008), (.070, .031, .010), "line", f"{s}_Foot", n=30)

    c.proportions(legs=1.46, wide=.042)
    c.scale_head(.755, pivot=(0, 0, .845))
    c.wear()
    return c
