# Does the hero still stand out without colour, and at thumbnail size?
# python value.py out.png picture1.png picture2.png ...   each row: colour, grey, tiny
import sys
from PIL import Image
out, *files = sys.argv[1:]
rows = []
for f in files:
    im = Image.open(f).convert('RGB')
    at = lambda w: im.resize((w, round(im.height * w / im.width)))
    big, grey, tiny = at(640), at(640).convert('L').convert('RGB'), at(160).convert('L').convert('RGB')
    row = Image.new('RGB', (1460, big.height + 6)); row.paste(big, (0, 0)); row.paste(grey, (646, 0)); row.paste(tiny, (1294, 0)); rows.append(row)
sheet = Image.new('RGB', (1460, sum(r.height for r in rows))); y = 0
for r in rows: sheet.paste(r, (0, y)); y += r.height
sheet.save(out)
