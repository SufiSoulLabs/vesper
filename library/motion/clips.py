"""Any move in this folder, for any person made by hero/folk.py: name it in "acts" of their WHO entry and it is packed into their file.
fights.json and parkour.json by their own names (cross, wheel, felled, front ...), the two free move libraries by clip: "run=Sprint_Loop". python3 clips.py lists all of them.
Written like folk.json: "turn" is how far each bone is turned from rest, "go" where the hips are. fly: he is in the air, so his feet are not put on the floor. curl: how far the fingers are closed"""
import json, os, struct, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); R = lambda x: (lambda u: u[0] @ u[2])(np.linalg.svd(x))  # noqa: E731
AIR = set("front turn back off moon wing tuck tuckR reach bound boundR kong hand legs dash over spun swirl arc".split()); FIST = set("cross hook upper straight body lash rise rib left swat dig flick chin guard elbow crash spear gate block duck".split())
def book(n, keep={}): return keep.setdefault(n, None) or keep.__setitem__(n, json.load(open(f"{here}/{n}.json"))) or keep[n]   # opened once, and only when a move out of it is asked for
def lib(k, keep={}):
    if k not in keep:
        b = open(f"{here}/universal-{k}.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; keep[k] = json.loads(b[20:20 + n]), b[28 + n:]
    return keep[k]
def turner(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); x = np.cross(a, b); X = np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]]); return np.eye(3) + X + X @ X / max(1e-6, 1 + a @ b)
def mat(q): x, y, z, w = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def theirs(b):
    s = {"_l": ".L", "_r": ".R"}.get(b[-2:], ""); n = b[:-2] if s else b
    return "DEF-" + {"pelvis": "hips", "spine_01": "spine.001", "spine_02": "spine.002", "spine_03": "spine.003", "neck_01": "neck", "Head": "head", "clavicle": "shoulder", "upperarm": "upper_arm", "lowerarm": "forearm", "calf": "shin", "ball": "toe"}.get(n, n) + s
def universal(clip, B, rest):
    """A clip of the two free libraries, on the skeleton the recordings use."""
    k = next(k for k in (1, 2) if any(a["name"] == clip for a in lib(k)[0]["animations"])); j, raw = lib(k); N = j["nodes"]; up = {c: i for i, n in enumerate(N) for c in n.get("children", [])}; ix = {n.get("name"): i for i, n in enumerate(N)}
    def read(i): a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; w = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[a["type"]]; return np.frombuffer(raw, "<f4", a["count"] * w, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, w)
    an = next(a for a in j["animations"] if a["name"] == clip); ch = {(c["target"]["node"], c["target"]["path"]): (read(an["samplers"][c["sampler"]]["input"])[:, 0], read(an["samplers"][c["sampler"]]["output"])) for c in an["channels"]}; end = max(t[-1] for t, _ in ch.values()); n = max(1, round(end * 24))
    def world(t):
        got = {}
        def at(i):
            if i in got: return got[i]
            q, p = np.array(N[i].get("rotation", [0, 0, 0, 1.])), np.array(N[i].get("translation", [0, 0, 0.])); s = np.array(N[i].get("scale", [1, 1, 1.]))
            if t is not None and (i, "rotation") in ch:
                T, V = ch[i, "rotation"]; f = np.interp(t, T, np.arange(len(T))); a = int(f); b = min(a + 1, len(T) - 1); q = V[a] * (1 - f + a) + V[b] * (f - a) * (1 if V[a] @ V[b] >= 0 else -1)
            if t is not None and (i, "translation") in ch: T, V = ch[i, "translation"]; p = np.array([np.interp(t, T, V[:, c]) for c in range(3)])
            P = at(up[i]) if i in up else (np.eye(3), np.zeros(3), 1.); got[i] = (P[0] @ mat(q), P[1] + P[0] @ (p * P[2]), P[2] * s[0]); return got[i]
        return {b: at(ix[theirs(b)] if theirs(b) in ix else ix[b]) for b in B}
    r = world(None); I = {b: i for i, b in enumerate(B)}; nxt = {f"{a}_{s}": f"{b}_{s}" for s in "lr" for a, b in dict(upperarm="lowerarm", lowerarm="hand", thigh="calf", calf="foot").items()}
    X = {b: turner(np.array(rest[I[nxt[b]]]) - rest[I[b]], r[nxt[b]][1] - r[b][1]) if b in nxt else np.eye(3) for b in B}; X |= {f"hand_{s}": X[f"lowerarm_{s}"] for s in "lr"}; legs = rest[0][1] / r["pelvis"][1][1]; out = {"turn": [], "go": []}   # they rest with their arms and legs at another angle than the recordings
    for f in range(n + 1): m = world(end * f / n); out["turn"].append([(m[b][0] @ r[b][0].T @ X[b]).ravel().tolist() for b in B]); out["go"].append((m["pelvis"][1] * legs).tolist())
    return out
def moves(names):
    F = book("fights"); B, rest, out = F["bones"], F["rest"], {}
    for w in names.split():
        n, _, src = w.partition("="); src = src or n
        own = "fights" if src in F["moves"] else "parkour" if "_" not in src and src in book("parkour")["moves"] else None
        if own: m = book(own)["moves"][src]; out[n] = {"turn": m["turn"], "go": [[0, rest[0][1] + u, 0] for u in m["up"]], "curl": 62 if src in FIST else 30, "fly": src in AIR}
        else: out[n] = universal(src, B, rest) | {"curl": 34, "fly": "Jump" in src}
        for i in range(1, len(out[n]["go"])): out[n]["go"][i][0] = out[n]["go"][i][2] = 0                                 # the game carries them
    return out
if __name__ == "__main__":
    for n in ("fights", "parkour", "folk"): print(n + ":", " ".join(book(n)["moves"]))
    for k in (1, 2): print(f"universal-{k}:", " ".join(a["name"] for a in lib(k)[0]["animations"]))
