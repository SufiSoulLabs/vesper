"""Draws a character like a comic: flat colours, ink lines where parts meet, and light that glows."""
import math

import bpy
import numpy as np
from charkit import Matrix
from PIL import Image, ImageChops, ImageFilter

INK = (13, 11, 30)


def bend(c, turns):
    """Turn swinging bones by hand: {bone: degrees}, + is backward and up. Parents first."""
    for name, deg in turns.items():
        roll = 0
        if isinstance(deg, tuple):
            deg, roll = deg
        b = c.arm.pose.bones[name]
        p = b.matrix.translation.copy()
        b.matrix = Matrix.Translation(p) @ Matrix.Rotation(math.radians(deg), 4, "Y") @ Matrix.Rotation(math.radians(roll), 4, "X") @ Matrix.Translation(-p) @ b.matrix
        bpy.context.view_layer.update()


def ids(c):
    """Swap every mesh to a flat colour of its own part, so edges between parts can be found."""
    old, groups = {}, {}
    for o in c.scene.objects:
        if o.type != "MESH":
            continue
        g = o.name.split(":")[0]
        if g not in groups:
            k = len(groups) + 1
            n = f"id_{g}"
            bpy.data.materials.get(n) or bpy.data.materials.new(n)
            groups[g] = n
            c.looks[n] = dict(color=[(k * 67) % 200 + 40, (k * 131) % 200 + 40, (k * 197) % 200 + 40], shade=None, rim=None, shade_at=0, rim_at=1, image=None, cut=None)
        old[o.name] = o.data.materials[0]
        o.data.materials[0] = bpy.data.materials[groups[g]]
    return old


def draw(c, frame, size, face="idle", turns=None, line=1.0, rim=None, **view):
    """RGBA picture and a mask of everything that shines."""
    k = 2
    c.view(size=size * k, **view)
    c.scene.frame_set(int(frame))
    c.set_face(face)
    bpy.context.view_layer.update()
    if turns:
        bend(c, turns)
    bpy.context.view_layer.update()
    col = c.picture(smooth=2)[0]
    old = ids(c)
    part = c.picture(smooth=1)[0].astype(np.int16)
    for n, mat in old.items():
        bpy.data.objects[n].data.materials[0] = mat
    e = np.zeros(part.shape[:2], bool)
    for ax in (0, 1):
        d = np.abs(np.diff(part, axis=ax)).sum(-1) > 12
        s = [slice(None)] * 2
        s[ax] = slice(0, -1)
        e[tuple(s)] |= d
        s[ax] = slice(1, None)
        e[tuple(s)] |= d
    unit = size * k / 1000 * line * 1.3 / view.get("scale", 1.3)
    ink = Image.fromarray((e * 255).astype(np.uint8))
    inner = ink.filter(ImageFilter.MaxFilter(2 * max(1, round(1.4 * unit)) + 1))
    solid = Image.fromarray(((part[..., 3] > 128) * 255).astype(np.uint8))
    outer = solid.filter(ImageFilter.MaxFilter(2 * max(1, round(3.6 * unit)) + 1))
    im = Image.new("RGBA", solid.size, INK + (0,))
    im.paste(Image.new("RGBA", solid.size, INK + (255,)), (0, 0), outer)
    if rim:                                                            # low sun from the front: an edge of light, just inside the ink
        w = max(2, round(8.5 * unit))
        on = part[..., 3] > 128
        far = np.zeros_like(on)
        far[int(w * .55):, :-w] = on[:-int(w * .55), w:]
        edge = on & ~far & ~e
        col = col.copy()
        col[edge, :3] = (col[edge, :3] * .18 + np.array(rim) * .82).astype(np.uint8)
    pic = Image.fromarray(col)
    im.alpha_composite(pic)
    im.paste(Image.new("RGBA", solid.size, INK + (255,)), (0, 0), inner)
    names = [n for n in ("light", "hot", "line", "glass", "flame") if n in c.mats]
    glow = np.zeros(solid.size[::-1], bool)
    for n in names:
        for key in ("color", "shade", "rim"):
            v = c.looks[c.mats[n].name][key]
            if v:
                glow |= (np.abs(col[..., :3].astype(np.int16) - v).sum(-1) < 24) & (col[..., 3] > 200)
    mask = Image.fromarray((glow * 255).astype(np.uint8))
    return im.resize((size, size), Image.LANCZOS), mask.resize((size, size), Image.BOX)


def shine(back, mask, colour, radii=((6, .55), (22, .5), (70, .45))):
    """Add the glow of a mask to an RGB picture."""
    for r, a in radii:
        m = mask.filter(ImageFilter.GaussianBlur(r)).point(lambda v, a=a: min(255, int(v * a * 1.6)))
        back = ImageChops.screen(back, Image.merge("RGB", [m.point(lambda v, k=k: v * k // 255) for k in colour]))
    return back
