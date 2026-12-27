#!/usr/bin/env python3
"""python3 .claude/skills/game-floor/scripts/handbook.py : keeps the handbook true. Rewrites the third column of lessons.md from the headings of each page,
then names every link, file and quoted heading in our own pages that leads nowhere. Copied guides in library/ are not ours and are left out. Ends with 1 if something is wrong."""
import os, re, subprocess, sys
top = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')); os.chdir(top)
R = '.claude/skills/game-floor/references/'
files = [f for f in subprocess.check_output(['git', 'ls-files', '-co', '--exclude-standard'], text=True).split('\n') if f and os.path.exists(f)]
ours = [f for f in files if f.endswith('.md') and (f.count('/') == 0 or f.startswith((R, R[:-11] + 'SKILL.md', 'painting/', 'hero/', 'art/', 'earlier/', 'skyline/', 'library/parts/')) or f in ('library/README.md', '.claude/skills/README.md'))]
heads = lambda f: re.findall(r'^##+ (.+)$', open(f).read(), re.M)
index = R + 'lessons.md'; s = old = open(index).read()
for page in sorted(f for f in ours if f.startswith(R + 'lessons/')):
    b = os.path.basename(page); row = '; '.join(re.sub(r' \(\d+ December 2026\)', '', h).rstrip('.').replace('|', '/') for h in heads(page))
    s, n = re.subn(r'(\| \[' + re.escape(b) + r'\]\(lessons/' + re.escape(b) + r'\) \| ).*( \|)$', lambda m: m[1] + row + m[2], s, flags=re.M)
    if n != 1: print('not in the index:', b); s = s
if s != old: open(index, 'w').write(s); print('index of the lessons rewritten')
names = {os.path.basename(f) for f in files}; bad = links = paths = quotes = 0
plain = lambda t: re.sub(r'[^a-z0-9 ]', '', t.lower())
every = [plain(h) for f in ours for h in heads(f)]; bold = plain(' '.join(open(f).read() for f in ours if f.startswith(R)))
for f in ours:
    t = open(f).read()
    for l in re.findall(r'\]\(([^)#\s]+)\)', t):
        if not l.startswith(('http', 'mailto')): links += 1; ok = os.path.exists(os.path.join(os.path.dirname(f), l)); bad += not ok; ok or print(f'{f}: link {l}')
    for l in set(re.findall(r'`((?:painting|library|hero|skyline|art|earlier|scripts|lessons|references)/[\w./-]+\.\w+)`', t)):
        near = [l, os.path.join(os.path.dirname(f), l), R + l, R[:-11] + l]; paths += 1; ok = any(os.path.exists(p) for p in near); bad += not ok; ok or print(f'{f}: file {l}')
    for l in re.findall(r'(?<!\*)\*([^*\n]{6,90})\*(?!\*),? (?:in|under|on its page in) `(?:references/)?(?:lessons/)?[\w-]+\.md`', t):
        quotes += 1; ok = any(plain(l) in h for h in every) or plain(l) in bold and t.count(l) < bold.count(plain(l)); bad += not ok; ok or print(f'{f}: heading {l}')
print(f'{len(ours)} pages, {links} links, {paths} files, {quotes} headings looked up, wrong {bad}'); sys.exit(1 if bad or not links or not paths or not quotes else 0)
