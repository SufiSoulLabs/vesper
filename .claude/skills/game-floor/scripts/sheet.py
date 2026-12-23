"""Puts screenshots side by side so one look judges them all: python3 sheet.py OUT.png IN.png IN.png ... (needs Pillow)"""
import sys
from PIL import Image

out, *names = sys.argv[1:]
pics = [Image.open(n).convert("RGB") for n in names]
w, h = pics[0].size
sheet = Image.new("RGB", (w * 2, h * ((len(pics) + 1) // 2)))
for i, p in enumerate(pics):
    p.thumbnail((w, h))
    sheet.paste(p, (i % 2 * w, i // 2 * h))
sheet.save(out)
