"""The body under the costume: python human.py MPFB2_DATA_FOLDER FACE_UNITS_FOLDER body.npz

Shapes MakeHuman's CC0 base mesh into Vesper: an androgynous, athletic adult with drawn-for-comics features.
Saves points (faces +X, left +Y, up +Z), triangles, joints, skin weights per bone, and face shapes for blinking and feeling.
"""
import gzip, json, sys
from pathlib import Path
import numpy as np

MACRO = {"universal-male-young-averagemuscle-averageweight": .45, "universal-male-young-maxmuscle-averageweight": .55,
         "african-male-young": .55, "asian-male-young": .22, "caucasian-male-young": .23,
         "proportions/male-young-maxmuscle-averageweight-idealproportions": .85}
BOTH = lambda name, v: {f"eyes/l-{name}": v, f"eyes/r-{name}": v}  # noqa: E731
FACE = {**BOTH("eye-scale-incr", .95), **BOTH("eye-height1-incr", .30), **BOTH("eye-height2-incr", .75), **BOTH("eye-height3-incr", .45), **BOTH("eye-corner2-up", .15), **BOTH("eye-bag-decr", 1.0), **BOTH("eye-bag-in", .5), **BOTH("eye-eyefold-up", .8), **BOTH("eye-trans-out", .10),
        "head/head-oval": .15, "head/head-square": .40, "head/head-rectangular": .15, "head/head-age-decr": .10, "forehead/forehead-scale-vert-decr": .45,
        "chin/chin-prominent-incr": .45, "chin/chin-bones-incr": .55, "chin/chin-width-incr": .45, "chin/chin-height-incr": .15,
        "cheek/l-cheek-bones-incr": .55, "cheek/r-cheek-bones-incr": .55, "cheek/l-cheek-inner-incr": .2, "cheek/r-cheek-inner-incr": .2,
        "nose/nose-scale-horiz-decr": .10, "nose/nose-scale-vert-decr": .10, "nose/nose-point-up": .15, "nose/nose-volume-decr": .1, "eyebrows/eyebrows-trans-up": .35, "eyebrows/eyebrows-angle-down": .15,
        "mouth/mouth-angles-up": .45, "mouth/mouth-lowerlip-volume-incr": .20, "mouth/mouth-laugh-lines-out": .4}   # a grown man's jaw and brow around open, friendly eyes
# BUILD=heroic: the V a comic hero is drawn with. Shoulders and back wide, hips and waist narrow, arms that could throw the blow. Read by the eye before the pose is.
SIDES = lambda name, v: {f"{name.split('/')[0]}/{s}-{name.split('/')[1]}": v for s in "lr"}  # noqa: E731
HEROIC = {"torso/torso-vshape-incr": .75, "torso/torso-muscle-dorsi-incr": .55, "torso/measure-shoulder-dist-incr": .55, "torso/torso-muscle-pectoral-incr": .15, "breast/nipple-size-decr": 1, "breast/nipple-point-decr": 1,
          "hip/hip-scale-horiz-decr": .55, "buttocks/buttocks-volume-decr": .45, "neck/measure-neck-circ-incr": .30, "stomach/stomach-tone-incr": .5,
          **SIDES("arms/upperarm-shoulder-muscle-incr", .55), **SIDES("arms/upperarm-muscle-incr", .45), **SIDES("arms/lowerarm-muscle-incr", .35), **SIDES("legs/upperleg-fat-decr", .4)}
if __import__("os").environ.get("BUILD") == "heroic": MACRO, FACE = MACRO, {**FACE, **HEROIC}
UNITS = {"blink": ["eyeBlinkLeft", "eyeBlinkRight"], "effort": ["browDownLeft", "browDownRight", "eyeSquintLeft", "eyeSquintRight", "noseSneerLeft", "noseSneerRight", "mouthStretchLeft", "mouthStretchRight", "mouthPressLeft", "mouthPressRight"],
         "smile": ["mouthSmileLeft", "mouthSmileRight", "cheekSquintLeft", "cheekSquintRight", "browInnerUp"], "awe": ["eyeWideLeft", "eyeWideRight", "browInnerUp", "jawOpen"],
         # quiet ones, each with how much of it: looking at something he loves; carrying something; and the crooked smile that is only his
         "warm": {"mouthSmileLeft": .42, "mouthSmileRight": .42, "cheekSquintLeft": .45, "cheekSquintRight": .45, "eyeBlinkLeft": .30, "eyeBlinkRight": .30, "browInnerUp": .55},
         "sorrow": {"browInnerUp": 1.0, "browOuterUpLeft": -.35, "browOuterUpRight": -.35, "eyeBlinkLeft": .28, "eyeBlinkRight": .28, "mouthFrownLeft": .55, "mouthFrownRight": .55, "mouthPressLeft": .4, "mouthPressRight": .4},
         "wry": {"mouthSmileLeft": .85, "mouthDimpleLeft": .6, "cheekSquintLeft": .7, "eyeSquintLeft": .35, "browOuterUpRight": .8, "mouthSmileRight": .08}}


def target(path):
    raw = gzip.open(path, "rt") if str(path).endswith(".gz") else open(path)
    rows = [l.split() for l in raw if l.strip() and not l.startswith("#")]
    if not rows: print("empty", Path(path).name); return np.zeros(0, int), np.zeros((0, 3))
    a = np.array(rows, float)
    return a[:, 0].astype(int), a[:, 1:4]


def load(data, units):
    data, units, V, F = Path(data), Path(units), [], []
    for l in open(data / "3dobjs/base.obj"):
        p = l.split()
        if p[:1] == ["v"]: V.append([float(x) for x in p[1:4]])
        elif p[:1] == ["f"]: F.append([int(q.split("/")[0]) - 1 for q in p[1:]])
    V = np.array(V)
    for n, w in {**{f"macrodetails/{k}": v for k, v in MACRO.items()}, **FACE}.items():
        f = data / "targets" / f"{n}.target.gz"
        if not f.exists(): print("no", n); continue
        i, d = target(f); V[i] += d * w
    shapes = {}
    for k, names in UNITS.items():
        D = np.zeros_like(V)
        for n in names:
            f = units / f"{n}.target"; i, d = target(f); D[i] += d * names[n] if isinstance(names, dict) else d * (.35 if n == "jawOpen" else .35 if n.startswith("browDown") else .5 if n.startswith("noseSneer") else 1)   # effort is a set jaw, never a scowl
        shapes[k] = D
    turn = lambda a: a[:, [2, 0, 1]] * .1                             # metres; +X forward, +Y left, +Z up  # noqa: E731
    g = json.load(open(data / "mesh_metadata/basemesh_vertex_groups.json"))
    ids = lambda n: np.concatenate([np.arange(a, b + 1) for a, b in g[n]])  # noqa: E731
    V = turn(V); J = {n[6:]: V[ids(n)].mean(0) for n in g if n.startswith("joint-")}
    w = json.load(open(data / "rigs/standard/weights.game_engine.json"))["weights"]
    return V, F, J, w, {k: turn(d) for k, d in shapes.items()}, ids


if __name__ == "__main__":
    V, F, J, w, shapes, ids = load(sys.argv[1], sys.argv[2])
    # heroic proportions: 1.13 tall, legs a little long, head a little big; then everything stands on zero
    b = ids("body"); V, shapes = V * 1.0, dict(shapes); k = 1.13 / np.ptp(V[b, 2]); floor = V[b, 2].min()
    hip, neck = J["l-upper-leg"][2], J["neck"].copy()

    def grow(p):
        p = np.array(p, float); z = p[..., 2]; long = 1.075; p[..., 2] = np.where(z < hip, hip + (z - hip) * long, z)
        t = np.clip((z - neck[2] - .035) / .05, 0, 1)[..., None]; t = t * t * (3 - 2 * t); p = p + (p - neck) * t * .075
        p[..., 2] -= hip + (floor - hip) * long; return p * k
    V = grow(V); J = {n: grow(p) for n, p in J.items()}; shapes = {n: d * k * 1.075 for n, d in shapes.items()}
    names = sorted(w); W = np.zeros((len(V), len(names)), np.float32)
    for k, n in enumerate(names):
        for i, x in w[n]: W[int(i), k] = x
    keep = {"body": ids("body"), "eyeL": ids("helper-l-eye"), "eyeR": ids("helper-r-eye"), "lash": np.concatenate([ids(f"helper-{s}-eyelashes-{k}") for s in "lr" for k in (1, 2)]), "teeth": ids("helper-upper-teeth")}
    out = {}
    for k, i in keep.items():
        m = -np.ones(len(V), int); m[i] = np.arange(len(i)); q = [[m[a] for a in f] for f in F if all(m[a] >= 0 for a in f)]
        tri = [t for f in q for t in ([f[:3]] if len(f) == 3 else [[f[0], f[1], f[2]], [f[0], f[2], f[3]]])]
        out[k + "_v"], out[k + "_f"], out[k + "_w"] = V[i], np.array(tri), W[i]
        for s, d in shapes.items(): out[f"{k}_{s}"] = d[i].astype(np.float32)
    np.savez_compressed(sys.argv[3], bones=names, joints=list(J), joint_at=np.array(list(J.values())), **out)
    print({k: v.shape for k, v in out.items() if k.endswith(("_v", "_f"))}, "height", V[keep["body"], 2].min(), V[keep["body"], 2].max(), Path(sys.argv[3]).stat().st_size)
    for n in ("l-shoulder", "l-elbow", "l-hand", "l-upper-leg", "l-knee", "l-ankle", "neck", "head", "head-2", "l-eye", "mouth"): print(n, J[n].round(3))
