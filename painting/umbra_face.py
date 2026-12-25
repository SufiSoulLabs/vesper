"""Umbra's face: Vesper's features, drawn colder and sharper. Same millimetres as hero/face3.py, so both sit on the same head.
python painting/umbra_face.py    writes umbra-face.svg, umbra-face.webp and umbra-break.webp beside this file (needs cairosvg and Pillow)
Rules: skin stays bluer than it is red (the shader takes anything clearly orange for fire). One scar, not a net of them."""
import io
import pathlib
SKIN, SIDE, HOLLOW, HIGH, TOP, LID, INK, FIRE, HEART = "#483c6c", "#372c58", "#292046", "#665892", "#9284bb", "#1d1536", "#07040f", "#ff6a2c", "#ffe2a4"
E, M, N = -112, -71.7, -107


def svg():
    o = [f'<rect x="-90" y="-210" width="180" height="230" fill="{SKIN}"/>']
    P = lambda d, f, extra="": o.append(f'<path d="{d}" fill="{f}" {extra}/>')  # noqa: E731
    line = lambda d, c, w, extra="": o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')  # noqa: E731
    for s in (-1, 1):
        o.append(f'<g transform="scale({s} 1)">')
        P(f"M90 {E-78}L64 {E-46}L54 {E-14}L57 {E+8}L50 {E+22}L30 {M-9}L33 {M+6}L40 {M+30}L90 {M+40}Z", SIDE)                   # the side of the head, one clean plane
        P(f"M66 {E+15}Q46 {E+22} 27 {M-13}Q31 {M-6} 32 {M+2}Q42 {E+34} 68 {E+27}Z", HOLLOW)                                     # under the cheekbone
        P(f"M57 {E+7}Q46 {E+15} 30 {E+16.6}Q41 {E+19.4} 50 {E+14}Q55 {E+11} 57 {E+7}Z", HIGH, 'opacity=".55"')                                         # and the light on it
        P(f"M8 {E-13}Q14 {E-19} 27 {E-18.6}Q40 {E-17} 51 {E-14.5}Q45 {E-4} 37 {E+3}Q26 {E+7.4} 15 {E+3.4}Q8 {E-3} 8 {E-13}Z", LID)     # dark round the eye, drawn out to a point
        P(f"M14 {E-14.6}Q26 {E-17.4} 39 {E-13.6}Q27 {E-14.4} 14 {E-12.2}Z", SIDE)
        P(f"M9.6 {E-20.4}L12.6 {E-26.4}Q26 {E-31} 37 {E-33.2}L53 {E-24.6}Q41 {E-27.6} 34 {E-26.4}Q21 {E-22.6} 9.6 {E-20.4}Z", INK)       # the brow: low inside, high outside, long
        line(f"M9.4 {N+20.4}Q7.6 {N+23} 4 {N+22}", INK, 1.3)
        o.append("</g>")
    P(f"M-9 {E-26}Q0 {E-50} 9 {E-26}L4.6 {E-14}L-4.6 {E-14}Z", HIGH, 'opacity=".45"')
    P(f"M2.4 {E-12}L7.6 {E-13}Q4.6 {E+4} 5.6 {N+8}L10 {N+18}Q7 {N+22} 0 {N+20.6}L3 {N+13}Z", HOLLOW)                                # one side of the nose in shade
    P(f"M-2.6 {E-13}L2.2 {E-13}L2 {N+8}L3 {N+14.6}Q0 {N+18.6} -3.6 {N+14.6}L-2.4 {N+7}Z", HIGH); P(f"M-1 {E-8}L.9 {E-8}L.8 {N+7}L-.8 {N+7}Z", TOP); P(f"M-2 {N+11.6}Q0 {N+9.6} 1.8 {N+11.6}Q0 {N+14.6} -2 {N+11.6}Z", TOP)
    P(f"M-3 {M-14}L-1 {M-6.4}M3 {M-14}", SIDE)
    # a full mouth, closed, one corner up
    P(f"M-17 {M+.6}Q-8 {M-5.4} -3 {M-6.4}Q0 {M-4.4} 3 {M-6.6}Q9 {M-6} 18.6 {M-3}Q8 {M+1.2} 0 {M+1}Q-8 {M+1.4} -17 {M+.6}Z", "#5a2f5e"); P(f"M-15 {M+1}Q-7 {M+1.8} 0 {M+1.2}Q8 {M+1.4} 16 {M-1.4}Q9 {M+8.4} 0 {M+8.8}Q-9 {M+8.6} -15 {M+1}Z", "#7d4a80"); P(f"M-6 {M+4}Q0 {M+2.8} 7 {M+3.4}Q1 {M+6.6} -6 {M+4}Z", "#b088b8")
    line(f"M-19 {M+.4}Q-9 {M+1.6} 0 {M+1}Q9 {M+1} 18.6 {M-3}Q20.6 {M-4.4} 21.4 {M-6.4}", INK, 1.5); P(f"M-8 {M+12}Q0 {M+15} 8 {M+12}Q0 {M+18} -8 {M+12}Z", HOLLOW)
    # the break: from the hair through one brow, past the eye, over the cheekbone to the jaw
    for d, w in ((f"M20 {E-92}L25 {E-70}L19 {E-54}L30 {E-41}L27.6 {E-31}L33 {E-20}", 1.9), (f"M35.6 {E+3}L33 {E+13}L41 {E+24}L36.4 {E+36}L43 {E+50}L39 {E+72}", 1.9), (f"M19 {E-54}L8 {E-60}L2 {E-72}", 1.0), (f"M30 {E-41}L44 {E-46}L56 {E-41}", 1.0), (f"M41 {E+24}L55 {E+20}L66 {E+25}", 1.0), (f"M36.4 {E+36}L28 {E+41}", .9)):
        line(d, FIRE, w)
    for d in (f"M20 {E-92}L25 {E-70}L19 {E-54}L30 {E-41}L27.6 {E-31}L33 {E-20}", f"M35.6 {E+3}L33 {E+13}L41 {E+24}L36.4 {E+36}L43 {E+50}"):
        line(d, HEART, .7)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-85 -190 170 190" preserveAspectRatio="none"><!-- made by umbra_face.py --><g transform="translate(0 10) scale(.99)">{"".join(o)}</g><path d="M-85 -190H-78V-183H-85Z" fill="{INK}"/><path d="M-77 -190H-70V-183H-77Z" fill="#120b20"/></svg>'


# the cracks that are still to come in the fight: when (0 first blow, 1 last), where
LATER = [(.10, f"M35.6 {E+3}L47 {E+4}L58 {E-4}"), (.21, f"M41 {E+24}L30 {E+22}L20 {E+27}L12 {E+22}"), (.32, f"M2 {E-72}L-9 {E-64}L-13 {E-50}L-6 {E-40}"), (.43, f"M39 {E+72}L26 {E+62}L15 {E+68}L6 {E+60}"), (.54, f"M-6 {E-40}L-18 {E-36}L-26 {E-22}M-13 {E-50}L-30 {E-58}L-42 {E-50}"),
         (.65, f"M12 {E+22}L4 {E+30}L-3 {E+26}M20 {E+27}L22 {E+38}"), (.76, f"M-26 {E+4}L-34 {E+14}L-29 {E+27}L-40 {E+38}L-37 {E+54}"), (.86, f"M-42 {E-50}L-52 {E-34}L-48 {E-16}L-58 {E-4}M-6 {E-40}L0 {E-28}L-3 {E-16}"), (.95, f"M-29 {E+27}L-15 {E+25}L-7 {E+32}M-40 {E+38}L-54 {E+34}M-34 {E+14}L-50 {E+10}")]


def later():
    def lay(width, tone): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-85 -190 170 190" preserveAspectRatio="none"><rect x="-90" y="-200" width="180" height="210" fill="#000"/><g transform="translate(0 10) scale(.99)" fill="none" stroke-linejoin="round" stroke-linecap="round">' + "".join(f'<path d="{d}" stroke="{tone(k)}" stroke-width="{width}"/>' for k, d in reversed(LATER)) + "</g></svg>"
    return lay(1.7, lambda k: "#fff"), lay(7, lambda k: "#" + f"{round(k * 255):02x}" * 3)


if __name__ == "__main__":
    import cairosvg
    from PIL import Image
    def pic(s): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=1024, output_height=1024))).convert("RGB")
    here = pathlib.Path(__file__).parent
    (here / "umbra-face.svg").write_text(svg())
    line, when = [pic(s).getchannel(0) for s in later()]
    Image.merge("RGB", (line, when, Image.new("L", line.size))).resize((512, 512), Image.LANCZOS).save(here / "umbra-break.webp", lossless=True)
    pic(svg()).save(here / "umbra-face.webp", quality=92)
