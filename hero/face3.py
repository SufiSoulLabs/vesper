"""The drawn face, as SVG in millimetres seen from the front: across = left of Vesper, up = height above z 1.0 (before the .99 fit in vesper3)."""
W, H = 170, 190
INK, SKIN, SHADE, DARK, LIGHT, GLOW, BROW = "#0d0b1e", "#bd7850", "#a86345", "#6d3230", "#d08f62", "#eab488", "#37192c"
E, M, N = -112, -71.7, -107                                                    # eyes, mouth and nose, in the drawing's millimetres


def uv(p): return (p[:, 1] * 1000 + W / 2) / W, (p[:, 2] - 1.0) * 1000 / H


def svg():
    o = [f'<rect x="-90" y="-210" width="180" height="230" fill="{SKIN}"/>']; P = lambda d, f, extra="": o.append(f'<path d="{d}" fill="{f}" {extra}/>')  # noqa: E731
    line = lambda d, c, w, extra="": o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')  # noqa: E731
    # E is the height of the eyes and M of the mouth on the sculpted head: the drawing hangs from those two numbers
    for s in (-1, 1):
        o.append(f'<g transform="scale({s} 1)">')
        P(f"M90 {E-70}L70 {E-40}L62 {E-8}L66 {E+22}L58 {E+44}L90 {E+80}Z", SHADE, 'opacity=".55"'); o.append(f'<ellipse cx="34" cy="{E+19}" rx="12.5" ry="7" fill="#cc6048" opacity=".20"/>')       # one quiet plane at the side, and warm cheeks
        P(f"M12 {E-12.5}Q25 {E-20.5} 41 {E-10.5}L40 {E-9.2}Q25 {E-18.3} 12.6 {E-11.2}Z", DARK, 'opacity=".8"')                                                                                    # the fold of the lid
        P(f"M10.5 {E-20.5}L12.2 {E-27.2}Q27 {E-31.8} 35 {E-29.4}L42.5 {E-23.4}Q35 {E-24.6} 26 {E-23.4}Q17 {E-22.2} 10.5 {E-20.5}Z", BROW); line(f"M23.6 {M-3.4}Q25.4 {M-1.6} 25 {M+.8}", DARK, .9)          # strong brows, level and relaxed, and a dimple
        line(f"M9.5 {N+21}Q7.4 {N+23.4} 3.8 {N+22.4}", DARK, 1.2); o.append("</g>")
    P(f"M-2 {E-8}L2 {E-8}L1.6 {N+7}L3.8 {N+15}Q0 {N+19} -3.8 {N+15}L-1.6 {N+7}Z", LIGHT, 'opacity=".75"'); o.append(f'<ellipse cx="1.2" cy="{N+14}" rx="2.3" ry="1.7" fill="{GLOW}"/>')
    P(f"M-15.5 {M-.6}Q-6 {M-5.2} -2 {M-4.2}Q0 {M-3.4} 2 {M-4.2}Q6 {M-5.2} 15.5 {M-.6}Q0 {M+2.6} -15.5 {M-.6}Z", "#8f4a40"); P(f"M-14 {M+.2}Q0 {M+3} 14 {M+.2}Q8 {M+8.4} 0 {M+8.6}Q-8 {M+8.4} -14 {M+.2}Z", "#a85b4a"); P(f"M-5.5 {M+4}Q0 {M+5.2} 5.5 {M+4}Q0 {M+6.8} -5.5 {M+4}Z", "#c98068")
    line(f"M-20.5 {M-3.6}Q-17 {M-.4} -9 {M+.8}Q0 {M+2} 9 {M+.8}Q17 {M-.4} 20.5 {M-3.6}", "#3a1722", 1.5)                                                                                                # a real smile, both corners up
    for x, y, r in ((19, 15, .75), (25, 18.5, 1.0), (31, 14.5, .85), (36.5, 19, .7), (28, 23.5, .65)):                                                                                       # freckles: this is where the light lives
        for s in (-1, 1): o.append(f'<circle cx="{x * s}" cy="{E + y}" r="{r * 1.1}" fill="#ffe27a"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-85 -190 170 190" preserveAspectRatio="none"><g transform="translate(0 10) scale(.99)">{"".join(o)}</g><path d="M-85 -190H-78V-183H-85Z" fill="{INK}"/><path d="M-77 -190H-70V-183H-77Z" fill="#2b2046"/></svg>'      # the corner squares are the ink of the lashes and the beard
