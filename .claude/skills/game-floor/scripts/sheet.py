"""Puts screenshots side by side so one look judges them all: python3 sheet.py OUT.png IN.png IN.png ... (needs Pillow). COLS=4 before it for four in a row"""
import os
import sys
from PIL import Image

out, *names = sys.argv[1:]
pics = [Image.open(n).convert("RGB") for n in names]
n = int(os.environ.get("COLS", 2))
w, h = pics[0].size
w, h = w * 2 // max(2, n), h * 2 // max(2, n)
sheet = Image.new("RGB", (w * n, h * ((len(pics) + n - 1) // n)))
for i, p in enumerate(pics):
    p.thumbnail((w, h))
    sheet.paste(p, (i % n * w, i // n * h))
sheet.save(out)
