"""A finished game as one file that opens with a double click, without a server and without the internet: python3 library/parts/onefile.py GAME_FOLDER OUT.html
GAME_FOLDER is the folder that would go on a website, with index.html in it (bash by-heart/build.sh OUT makes one). Nothing in the game has to change: every script, model, piece of music and picture is put inside, and the page finds them where it always looked.
Works for scripts that import each other by name, an importmap, fetch, new Image, new Audio and url(...) in styles. A third larger than the folder. It leaves out nothing silently: what it did not put in is listed. Check, offline: library/parts/check/onefile.cjs OUT.html"""
import base64, json, mimetypes, os, posixpath, re, sys

top, out = os.path.abspath(sys.argv[1]), sys.argv[2]; files = {}
for d, kids, names in os.walk(top):
    kids[:] = [k for k in kids if not k.startswith(".") and k != "node_modules"]
    for n in names: files[os.path.relpath(os.path.join(d, n), top).replace(os.sep, "/")] = os.path.join(d, n)
page = open(files["index.html"], encoding="utf-8").read(); text = lambda n: open(files[n], encoding="utf-8").read()
kind = lambda n: {"glb": "model/gltf-binary", "js": "text/javascript", "mjs": "text/javascript", "woff2": "font/woff2", "webp": "image/webp", "json": "application/json"}.get(n.rsplit(".", 1)[-1]) or mimetypes.guess_type(n)[0] or "application/octet-stream"
data = lambda b, k: f"data:{k};base64," + base64.b64encode(b).decode(); raw = lambda n: open(files[n], "rb").read(); used, lost = set(), set()
m = re.search(r'<script type="importmap">(.*?)</script>', page, re.S); named = json.loads(m[1]).get("imports", {}) if m else {}
def find(ref, base):
    p = posixpath.normpath(posixpath.join(posixpath.dirname(base), ref.split("?")[0].split("#")[0])); return p if p in files else None
IMPORT = re.compile(r'''((?:\bfrom|\bimport)\s*\(?\s*)(["'])((?:\.{1,2}/|/)[^"'\n]+)\2''')
def script(code, base):   # ./x.js becomes a name that the list below knows
    def sub(k):
        p = find(k[3], base)
        if not p: lost.add(k[3]); return k[0]
        used.add(p); return f'{k[1]}{k[2]}in/{p}{k[2]}'
    return IMPORT.sub(sub, code).replace("import.meta.url", f"(window.__HOME + {json.dumps(base)})")
def style(css, base): return re.sub(r'''url\((["']?)(?!data:|#|https?:)([^)"']+)\1\)''', lambda k: f"url({data(raw(p), kind(p))})" if (p := find(k[2], base)) else k[0], css)
mods = {"in/" + n: data(script(text(n), n).encode(), "text/javascript") for n in files if n.endswith((".js", ".mjs"))}
names = {}
for k, v in named.items():
    p = find(v, "index.html")
    if p: names[k] = mods["in/" + p]
    elif k.endswith("/"): names.update({k + n[len(q):]: mods["in/" + n] for q in [posixpath.normpath(v) + "/"] for n in files if n.startswith(q) and "in/" + n in mods})
if m: page = page.replace(m[0], "")
page = re.sub(r'<style>(.*?)</style>', lambda k: "<style>" + style(k[1], "index.html") + "</style>", page, flags=re.S)
page = re.sub(r'<link[^>]*rel="stylesheet"[^>]*href="([^"]+)"[^>]*>', lambda k: "<style>" + style(text(p), p) + "</style>" if (p := find(k[1], "index.html")) else k[0], page)
def tag(k):
    at, body = k[1], k[2]; src = re.search(r'src="([^"]+)"', at); p = src and find(src[1], "index.html")
    if "module" in at: return f'<script type="module">import "in/{p}"</script>' if p else f"<script{at}>{script(body, 'index.html')}</script>"
    return ("<script>" + text(p).replace("</script", "<\\/script") + "</script>") if p else k[0]
page = re.sub(r'<script((?:\s[^>]*)?)>(.*?)</script>', tag, page, flags=re.S)
page = re.sub(r'(<(?:img|audio|video|source|link)\b[^>]*?\s(?:src|href)=")(?!data:|https?:|#)([^"]+)"', lambda k: f'{k[1]}{data(raw(p), kind(p))}"' if (p := find(k[2], "index.html")) else k[0], page)
things = {n: data(raw(n), kind(n)) for n in files if n != "index.html" and not n.endswith((".js", ".mjs", ".css", ".md", ".txt", ".html"))}
# what the page asks for while it runs is answered from inside
ask = """<script>{const IN=%s,home=window.__HOME=new URL('.',document.baseURI).href,find=u=>{try{const a=new URL(u,home).href.split(/[?#]/)[0];return a.startsWith(home)?IN[decodeURI(a.slice(home.length))]:null}catch{return null}},was=window.fetch;
const open=d=>{const[h,b]=d.split(','),s=atob(b),a=new Uint8Array(s.length);for(let i=0;i<a.length;i++)a[i]=s.charCodeAt(i);return new Response(a,{status:200,headers:{'content-type':h.slice(5,-7)}})};
window.fetch=(u,o)=>{const d=find(u?.url||u);return d?Promise.resolve(open(d)):was(u,o)};
for(const C of[HTMLImageElement,HTMLMediaElement]){const p=Object.getOwnPropertyDescriptor(C.prototype,'src');Object.defineProperty(C.prototype,'src',{...p,set(v){p.set.call(this,find(v)||v)}})}
const AU=window.Audio;window.Audio=function(u){const a=new AU();if(u)a.src=u;return a}}</script>""" % json.dumps(things)
at = page.index("<head>") + 6 if "<head>" in page else 0
page = page[:at] + ('<script type="importmap">' + json.dumps({"imports": mods | names}) + "</script>" + ask if at else "") + page[at:] if at else re.sub(r'(<!doctype html>)', lambda k: k[1] + '<script type="importmap">' + json.dumps({"imports": mods | names}) + "</script>" + ask, page, count=1, flags=re.I)
open(out, "w", encoding="utf-8").write(page); print(f"{out}: {len(page) / 1e6:.1f} MB, {len(mods)} scripts, {len(things)} other files inside")
far = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"', re.sub(r"data:[^\"']+", "", page)))); print("still from the internet:", *far) if far else None; print("NOT FOUND, so not inside:", *sorted(lost)) if lost else None
