#!/bin/bash
# Puts a built and checked game into a website folder: bash to-site.sh BUILT_GAME SITE/vesper. Copies only files that differ, never deletes,
# and keeps the lines the website's own page has in its head (description, share picture, icon). Copied by hand, they were lost once.
set -e; from="$1"; to="$2"; [ -f "$from/game.js" ] && [ -f "$to/index.html" ] || { echo 'bash to-site.sh BUILT_GAME SITE_FOLDER'; exit 2; }
[ ! -d "$from/game" ] || { echo "This folder also holds test pictures. Give it $from/game"; exit 2; }
python3 - "$from" "$to" <<'P'
import filecmp, os, re, shutil, sys
a, b = sys.argv[1:]; page = open(f'{a}/index.html').read(); old = open(f'{b}/index.html').read()
own = [l for l in old.split('<style>')[0].splitlines() if re.search(r'name="description"|og:|canonical|twitter:', l)]
if not own: sys.exit('The page of the website has no lines of its own: look at it before copying over it.')
for l in own:
    if l not in page: page = page.replace('<style>', l + '\n<style>', 1)
if page != old: open(f'{b}/index.html', 'w').write(page); print('index.html')
for d, _, fs in os.walk(a):
    for f in fs:
        x = os.path.join(d, f); r = os.path.relpath(x, a); y = os.path.join(b, r)
        if r == 'index.html' or not re.search(r'\.(js|webp|jpg|png|woff2|mp3|glb|txt)$', f) : continue
        if not os.path.exists(y) or not filecmp.cmp(x, y, False): os.makedirs(os.path.dirname(y), exist_ok=True); shutil.copy(x, y); print(r)
P
