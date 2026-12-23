"""Packs a few KayKit City Builder Bits (CC0) into props.js, colours baked into the points: python props.py PACK_FOLDER"""
import base64, json, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image
src = Path(sys.argv[1])
tex = np.asarray(Image.open(src / "citybits_texture.png").convert("RGB"))
out = {}
for n in ("watertower", "streetlight", "car_taxi", "car_sedan", "car_hatchback", "bench", "box_A", "dumpster", "bush", "trafficlight_A", "firehydrant"):
    j = json.loads((src / f"{n}.gltf").read_text())
    b = (src / f"{n}.bin").read_bytes()
    def acc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]
        t = {5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
        assert "byteStride" not in v
        return np.frombuffer(b, t, a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
    P, N, C, I, at = [], [], [], [], 0
    def walk(i, off):
        global at
        q = j["nodes"][i]
        assert "scale" not in q or np.allclose(q["scale"], 1)
        r = np.array(q.get("rotation", (0, 0, 0, 1.0))); u, w = r[:3], r[3]
        turn = lambda v: v + 2 * np.cross(u, np.cross(u, v) + w * v)
        o = off + np.array(q.get("translation", (0, 0, 0)))
        if "mesh" in q:
            for p in j["meshes"][q["mesh"]]["primitives"]:
                pos, uv = turn(acc(p["attributes"]["POSITION"])) + o, acc(p["attributes"]["TEXCOORD_0"])
                P.append(pos); N.append(turn(acc(p["attributes"]["NORMAL"])))
                C.append(tex[(uv[:, 1] % 1 * tex.shape[0]).astype(int) % tex.shape[0], (uv[:, 0] % 1 * tex.shape[1]).astype(int) % tex.shape[1]])
                I.append(acc(p["indices"]).ravel().astype(int) + at); at += len(pos)
        for c in q.get("children", []): walk(c, o)
    for i in j["scenes"][0]["nodes"]: walk(i, np.zeros(3))
    e = lambda a, t: base64.b64encode(np.concatenate(a).astype(t).tobytes()).decode()
    out[n] = dict(p=e(P, "<f4"), n=e([(x * 127).round() for x in N], "i1"), c=e(C, "u1"), i=e(I, "<u2"))
    print(n, at)
(Path(__file__).parent / "props.js").write_text("export const PROPS = " + json.dumps(out, separators=(",", ":")) + ";\n")
