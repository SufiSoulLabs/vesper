"""The drawn face, as SVG in millimetres seen from the front: across = left of Vesper, up = height above z 1.0 (before the .99 fit in vesper3)."""
W, H = 170, 190
INK, SKIN, SHADE, DARK, LIGHT, GLOW = "#0d0b1e", "#b8734c", "#a05c40", "#7b3f35", "#cd8a5c", "#dca070"


def uv(p): return (p[:, 1] * 1000 + W / 2) / W, (p[:, 2] - 1.0) * 1000 / H


def svg():
    o = [f'<rect x="-90" y="-210" width="180" height="230" fill="{SKIN}"/>']; P = lambda d, f, extra="": o.append(f'<path d="{d}" fill="{f}" {extra}/>')  # noqa: E731
    line = lambda d, c, w, extra="": o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')  # noqa: E731
    for s in (-1, 1):                                                 # planes: temple, under the cheekbone, side of the nose, lids, cheek
        o.append(f'<g transform="scale({s} 1)">')
        P("M90 -200L62 -160L53 -136L56 -118L90 -112Z", SHADE); P("M90 -96L54 -92L42 -80L38 -66L36 -52L30 -40L90 -30Z", SHADE); P("M24 -100L44 -101L47 -94L38 -85L25 -86L19 -92Z", LIGHT); P("M30 -97.5L42 -98L43 -94L35 -90L29 -92Z", GLOW)
        P("M3.8 -117L7.6 -121L8 -110L6.6 -98L10.5 -89L8.5 -84.5L5.4 -88L4.4 -99Z", SHADE); P("M8 -114Q21 -129 38 -113.5L36.5 -112Q22 -123.5 9.5 -112.5Z", SHADE); P("M12 -129Q24 -134 38 -128L37 -124Q24 -127.5 12 -124Z", LIGHT)
        line("M9.6 -83.6Q7.4 -81.8 4.8 -83.4", INK, 1.4); line("M11.4 -89Q12.8 -86 10.8 -84.4", DARK, .9)
        P("M8.4 -124.4L8.9 -131.6Q24 -138.2 37 -134.4L44.5 -128.4Q34 -131.2 25 -130.6Q16 -129.6 8.4 -124.4Z", INK)                             # a level, open brow: thick at the nose, lifted, and no frown
        line("M21.5 -67.8Q23.6 -66.4 23.2 -63.6", DARK, 1.0); o.append("</g>")
    P("M-2.8 -134L2.8 -134L2.4 -108L3.2 -94L0 -90.5L-3.2 -94L-2.4 -108Z", LIGHT); P("M-2.8 -95L2.8 -95L1.8 -91L-1.8 -91Z", GLOW); P("M-20 -158L20 -158L13 -142L-13 -142Z", LIGHT)
    P("M-9 -50.4Q0 -46.6 9 -50.4L6 -47Q0 -45 -6 -47Z", DARK); P("M-8 -42L8 -42L5 -36.5L-5 -36.5Z", LIGHT); P("M-2.4 -80L2.4 -80L3 -72.4L0 -73.4L-3 -72.4Z", SHADE)
    P("M-18.5 -66.6L-5.5 -70.4L0 -69.2L5.5 -70.4L18.5 -66.6Q0 -61.8 -18.5 -66.6Z", "#8f4a3c"); P("M-16 -65.6Q0 -61.8 16 -65.6Q9 -54.4 0 -54.2Q-9 -54.4 -16 -65.6Z", "#a9614a"); P("M-6 -59.6Q0 -58.2 6 -59.6L3.6 -57Q0 -56.4 -3.6 -57Z", "#c98264")
    line("M-21.6 -69.2Q-18.4 -66.4 -9 -65Q0 -63.6 9 -65Q18.4 -66.4 21.6 -69.2", INK, 1.5)                                                  # both corners up
    for x, y, r in ((17, -93, 1.0), (22.5, -89, 1.35), (28, -92.5, 1.0), (32.5, -87.5, .9), (25.5, -83.5, .9), (12.8, -96.5, .8), (2.6, -101, .75)):                                 # freckles: this is where the light lives
        for s in (-1, 1): o.append(f'<circle cx="{x * s}" cy="{y}" r="{r * 1.75}" fill="#f08a2e"/><circle cx="{x * s}" cy="{y}" r="{r * 1.15}" fill="#ffe27a"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-85 -190 170 190" preserveAspectRatio="none"><g transform="translate(0 10) scale(.99)">{"".join(o)}</g><path d="M-85 -190H-78V-183H-85Z" fill="{INK}"/></svg>'      # the corner square is the ink of the lashes
