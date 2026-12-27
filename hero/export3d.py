"""Vesper as a live 3D character: python export3d.py body.npz OUT.glb LIBRARY1.glb LIBRARY2.glb

Two skinned meshes: "body", with its colours in the vertices (alpha 0 = this part shines), and "face", with a drawing and four face shapes.
body.npz comes from human.py. The face drawing is saved beside OUT as face.png.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / ".claude/skills/character-animation-pipeline/scripts")]
import bpy
import charkit
import face3
import numpy as np
from actions import make_gait
from svgpng import svg2png
from poses import POSES
V = __import__(__import__("os").environ.get("SUIT", "vesper3"))                 # which clothes: vesper3 (the first game) or evening (the painting)

KNOW = None
if __import__("os").environ.get("FINGERS"):                                      # joints in his fingers: index, middle and ring together, little finger, and thumb, three each and two in the thumb. The first game has none
    import vesper3
    KNOW = vesper3.FINGERS = {}
source, out = sys.argv[1], Path(sys.argv[2]).resolve()
F = lambda x, y, z, r=0: (x, y, z, r)  # noqa: E731
P = {
    "jump": dict(hip=(.0, 0, .02), lean=8, curl=-4, hips=(0, -8), chest=(0, -18), head=(-16, 6, 0), foot_r=F(.10, -.05, .27, -20), foot_l=F(-.12, .05, .02, -60),
                 hand_r=(.09, -.05, .150), hand_l=(-.06, .10, -.11), elbows=.5),
    "fall": dict(hip=(0, 0, .02), lean=10, curl=4, hips=(0, 8), chest=(0, 14), head=(6, 0, 0), foot_r=F(.13, -.05, .17, 5), foot_l=F(-.12, .06, .15, -40),
                 hand_r=(-.02, -.160, .070), hand_l=(-.03, .165, .060), elbows=.7),
    "glide": dict(hip=(0, 0, .04), lean=62, curl=-8, hips=(0, 0), chest=(0, 0), head=(-56, 0, 0), foot_r=F(-.42, -.06, .34, -60), foot_l=F(-.46, .06, .40, -64),
                  hand_r=(-.05, -.185, -.030), hand_l=(-.05, .185, -.030), elbows=.3),
    "fly": dict(hip=(0, 0, .04), lean=76, curl=-8, hips=(0, -6), chest=(0, 22), head=(-66, -8, 0), foot_r=F(-.50, -.05, .54, -72), foot_l=F(-.36, .05, .40, -60),
                hand_r=(.200, .020, .030), hand_l=(-.170, .060, -.060), elbows=.2),
    "grind": dict(hip=(-.02, 0, -.15), lean=16, curl=4, hips=(0, -40), chest=(0, -52), head=(-8, 40, 0), foot_r=F(-.14, -.06, .06, 0), foot_l=F(.17, .04, .06, 0),
                  hand_r=(-.150, -.070, .060), hand_l=(.150, .040, .050), elbows=.5),
    "drain": dict(hip=(-.01, 0, -.05), lean=-10, curl=-6, hips=(0, 14), chest=(0, 26), head=(-20, -10, 0), foot_r=F(.12, -.06, .06, 0), foot_l=F(-.13, .09, .06, 0),
                  hand_r=(.110, -.010, .140), hand_l=(-.09, .10, -.10), elbows=.6),
    "crouch": dict(hip=(-.03, 0, -.28), lean=38, curl=10, hips=(0, 0), chest=(0, -10), head=(-40, 4, 0), foot_r=F(.12, -.09, .06, 0), foot_l=F(-.20, .08, .09, -40),
                   hand_l=(-.12, .09, -.02), hand_r=(-.14, -.09, -.01), elbows=.6),
    "land": POSES["land"][0],
    "vow": dict(hip=(-.03, 0, -.27), lean=10, curl=10, hips=(0, 4), chest=(0, 8), head=(26, 0, 0), foot_l=F(.15, .08, .06, 0), foot_r=F(-.22, -.07, .07, -55),
                hand_l=(.150, -.010, -.170), hand_r=(-.01, -.050, -.230), elbows=.4),
    "slump": dict(hip=(0, 0, .03), lean=26, curl=20, hips=(0, 4), chest=(0, 10), head=(26, 6, 0), foot_r=F(-.05, -.05, .15, -45), foot_l=F(-.15, .05, .20, -55),
                  hand_r=(.050, -.030, -.215), hand_l=(.02, .070, -.205), elbows=.3),
    "float": dict(hip=(0, 0, .04), lean=2, curl=-3, hips=(0, 4), chest=(0, 6), head=(10, 0, 0), foot_r=F(.05, -.05, .12, -40), foot_l=F(-.08, .05, .19, -50),
                  hand_r=(-.01, -.120, -.130), hand_l=(-.03, .125, -.120), elbows=.3),
    "open": dict(hip=(0, 0, .0), lean=-9, curl=-11, hips=(0, 0), chest=(0, 0), head=(-20, 0, 0), foot_r=F(.05, -.075, .06, 0), foot_l=F(-.06, .075, .06, 0),
                 hand_r=(-.04, -.170, -.045), hand_l=(-.04, .170, -.045), elbows=.3),
    "loom": dict(hip=(-.01, 0, -.03), lean=6, curl=6, hips=(0, 0), chest=(0, 0), head=(2, 0, 0), foot_r=F(.07, -.070, .06, 0), foot_l=F(-.08, .075, .06, 0),
                 hand_r=(.035, -.095, -.165), hand_l=(-.02, .100, -.165), elbows=.35),
}
parts, J = V.pieces(source)
at = lambda n, **k: tuple(float(x) for x in np.array(J[n]) * [1, k.get("side", 1), 1])  # noqa: E731
hip = J["l-upper-leg"]; spine = lambda n: (0.0, 0.0, float(J[n][2]))  # noqa: E731
charkit.CENTER_BONES[:] = [("Root", None, (0, 0, 0), (.1, 0, 0)), ("Hip", "Root", (0, 0, float(hip[2])), spine("spine-4")), ("Spine1", "Hip", spine("spine-4"), spine("spine-2")), ("Spine2", "Spine1", spine("spine-2"), at("neck")),
                           ("Neck", "Spine2", at("neck"), (.012, 0, 1.040)), ("Head", "Neck", (.012, 0, 1.040), (.012, 0, 1.19))]
charkit.LEFT_BONES[:] = [(n, p, at(a), at(b)) for n, p, a, b in (("Thigh", "Hip", "l-upper-leg", "l-knee"), ("Calf", "L_Thigh", "l-knee", "l-ankle"), ("Foot", "L_Calf", "l-ankle", "l-foot-1"), ("Clavicle", "Spine2", "l-clavicle", "l-shoulder"),
                         ("Upperarm", "L_Clavicle", "l-shoulder", "l-elbow"), ("Forearm", "L_Upperarm", "l-elbow", "l-hand"), ("Hand", "L_Forearm", "l-hand", "l-finger-3-1"))]
DIGITS = {n.title(): [n] for n in ("index", "middle", "ring", "pinky", "thumb")}
extra, SPLIT, FRAME = [], {}, {}
from mathutils import Matrix as Mx, Vector as Vx  # noqa: E402
if KNOW is not None:
    mid = lambda s, names, j: np.mean([KNOW[f"{s}{n}{j}"] for n in names], 0)  # noqa: E731
    for S, s, sign in (("L", "l", 1), ("R", "r", -1)):
        along, across = mid(s, ["middle"], 1) - J[f"{s}-hand"], KNOW[f"{s}index1"] - KNOW[f"{s}pinky1"]
        palm = np.cross(along, across)
        palm *= np.sign(palm @ np.array([0, -sign, -.7]))             # in an A-pose the palm looks down and to the body
        for d, names in DIGITS.items():
            a, b, z = (mid(s, names, j) for j in (1, 2, 3))
            at3 = [tuple(map(float, x)) for x in (a, b, z, z + (z - b) * .8)]
            extra += [(f"{S}_{d}{k + 1}", f"{S}_{d}{k}" if k else f"{S}_Hand", at3[k], at3[k + 1]) for k in range(3)]
        A = along / np.linalg.norm(along); X_ = across - A * (across @ A); X_ /= np.linalg.norm(X_)
        FRAME[S] = (A, X_, palm / np.linalg.norm(palm))                # the hand's own directions: along it, across it to the first finger, out of the palm
        SPLIT[S] = {f"{S}_{d}{k}": KNOW[f"{s}on"][f"{names[0]}{k}"] for d, names in DIGITS.items() for k in (1, 2, 3)}
    extra += [(b, "Head", tuple(map(float, at_)), (float(at_[0]) + .02, float(at_[1]), float(at_[2]))) for b, at_ in vesper3.EYES.items() if b != "Head"]
c = charkit.Character(extra)
c.extra = []                                                          # they are posed, not swinging
if extra:
    c._curl = {}
    c.REST_POSE = {**c.REST_POSE, "grip": 0, "grip_l": .42, "grip_r": .36, "point_l": 0, "point_r": 0, "roll_l": 55, "roll_r": 55, "hang": 1,
                   # a hand that does something: where the palm looks and where the fingers point (directions, 0 0 0 = let the arm decide), and thumb, index, middle, ring, little: how much more or less closed than the grip
                   "palm_l": (0, 0, 0), "palm_r": (0, 0, 0), "aim_l": (0, 0, 0), "aim_r": (0, 0, 0), "fold_l": (0,) * 5, "fold_r": (0,) * 5}   # a hand at rest is half closed. point: how far the index stays straight. roll: degrees the palm turns about the forearm
    # The hands come from animators, not from us: every joint's direction in the hand's own frame, taken from the library's clips (CC0) by hand and kept in hands.json.
    # open: swimming. loose: the hand of somebody about to do something, each finger a little more closed than the one before. fist: a punch
    ENDS = {e[0]: (e[2], e[3]) for e in extra if not e[0].endswith("Eye")}
    HANDS = __import__("json").loads((HERE / "hands.json").read_text())

    def fingers(out, grip, point, fold={}):
        for S, (A, X_, N_) in FRAME.items():
            h = out[f"{S}_Hand"].to_3x3() @ c.rest[f"{S}_Hand"].to_3x3().inverted()
            for d in DIGITS:
                g = grip[S] * (1 - point[S]) if d == "Index" else grip[S]
                g = min(1, max(0, g + fold.get(S, (0,) * 5)[("Thumb", "Index", "Middle", "Ring", "Pinky").index(d)]))
                a, b, k = ("open", "loose", g / .4) if g < .4 else ("loose", "fist", min(1, (g - .4) / .45))
                for j in (1, 2, 3):
                    n = f"{S}_{d}{j}"; p = c.parent[n]
                    q = np.array(HANDS[a][d][j - 1]) * (1 - k) + np.array(HANDS[b][d][j - 1]) * k
                    to = A * q[0] + X_ * q[1] + N_ * q[2]; to /= np.linalg.norm(to)
                    was = np.subtract(*ENDS[n][::-1]); was /= np.linalg.norm(was)
                    if d == "Thumb":
                        turn = Vx(was).rotation_difference(Vx(to)).to_matrix()
                    else:                                             # a finger is a hinge: its width stays along the width of the hand
                        fr = lambda v: (lambda w: np.array([v, w, np.cross(v, w)]).T)((lambda w: w / np.linalg.norm(w))(X_ - v * (X_ @ v)))  # noqa: E731
                        turn = Mx((fr(to) @ fr(was).T).tolist())
                    at = (out[p] @ c.rest[p].inverted() @ c.rest[n]).translation.copy()
                    out[n] = Mx.Translation(at) @ (h @ turn @ c.rest[n].to_3x3()).to_4x4()
        return out
    plain_solve = c._solve

    def solve(pose):
        out = plain_solve(pose)
        for S, s, sign in (("L", "l", 1), ("R", "r", -1)):
            e, h = out[f"{S}_Forearm"].translation.copy(), out[f"{S}_Hand"].translation.copy()
            ax, roll = (h - e).normalized(), sign * pose[f"roll_{s}"]
            hangs = float(np.clip((-ax.z - .55) / .25, 0, 1)) * pose["hang"]
            if hangs > 0:                                             # an arm that hangs turns its palm to the thigh and its thumb forward, whatever the pose says
                flat = lambda v: (v - ax * v.dot(ax)).normalized()  # noqa: E731
                now = flat(out[f"{S}_Hand"].to_3x3() @ c.rest[f"{S}_Hand"].to_3x3().inverted() @ Vx(FRAME[S][2]))
                to = flat(Vx((-.30, -sign, 0)))
                best = np.degrees(np.arctan2(ax.dot(now.cross(to)), now.dot(to)))
                roll += (((best - roll + 180) % 360) - 180) * hangs
            palm, aim = Vx(pose[f"palm_{s}"]), Vx(pose[f"aim_{s}"])
            sure = min(1, palm.length)                                # half way between two keys it is half as sure
            facing = lambda: out[f"{S}_Hand"].to_3x3() @ c.rest[f"{S}_Hand"].to_3x3().inverted()  # noqa: E731
            if sure > .01:                                            # first the forearm turns, as a real one does
                flat = lambda v: v - ax * v.dot(ax)  # noqa: E731
                now, to = flat(facing() @ Vx(FRAME[S][2])).normalized(), flat(palm)
                if to.length > .15:
                    best = np.degrees(np.arctan2(ax.dot(now.cross(to)), now.dot(to)))
                    roll += (((best - roll + 180) % 360) - 180) * sure
            turn = lambda k, at: Mx.Translation(at) @ Mx.Rotation(np.radians(k * roll), 4, ax) @ Mx.Translation(-at)  # noqa: E731
            out[f"{S}_Forearm"], out[f"{S}_Hand"] = turn(.5, e) @ out[f"{S}_Forearm"], turn(1, h) @ out[f"{S}_Hand"]
            if sure > .01 or aim.length > .01:                        # then the wrist gives the rest, as far as a wrist can
                R_ = facing(); x0, n0 = R_ @ Vx(FRAME[S][0]), R_ @ Vx(FRAME[S][2])
                x1 = aim.normalized() if aim.length > .01 else x0
                n1 = palm if sure > .01 else n0
                n1 = (n1 - x1 * n1.dot(x1)).normalized()
                if aim.length < .01: x1 = (x0 - n1 * x0.dot(n1)).normalized()
                fr = lambda x, n: Mx((x, n, x.cross(n))).transposed()  # noqa: E731
                q = (fr(x1, n1) @ fr(x0, n0).transposed()).to_quaternion()
                if q.w < 0: q.negate()
                far = q.angle; q = Mx.Identity(3).to_quaternion().slerp(q, min(1, max(sure, aim.length)) * min(1, np.radians(62) / max(far, 1e-3)))
                if far > np.radians(62) and max(sure, aim.length) > .98: print("WRIST", S, round(np.degrees(far)))
                out[f"{S}_Hand"] = Mx.Translation(h) @ q.to_matrix().to_4x4() @ Mx.Translation(-h) @ out[f"{S}_Hand"]
        if __import__("os").environ.get("PALMS"):
            print("PALM", {S: [round(float(x), 2) for x in (out[f"{S}_Hand"].to_3x3() @ c.rest[f"{S}_Hand"].to_3x3().inverted() @ Vx(FRAME[S][2]))] for S in "LR"})
        return fingers(out, {"L": pose["grip_l"], "R": pose["grip_r"]}, {"L": pose["point_l"], "R": pose["point_r"]}, {"L": pose["fold_l"], "R": pose["fold_r"]})
    c._solve = solve
c.leg_scale = (c.joint("L_Thigh").z - c.joint("L_Foot").z) / .36
c.arm_scale = ((c.joint("L_Forearm") - c.joint("L_Upperarm")).length + (c.joint("L_Hand") - c.joint("L_Forearm")).length) / .178
run = make_gait(24, .165, .34, lift=.115, knee=30, lean=17, push=62, bounce=.030, sway=.004, roll=2, twist=7, chest=11, tilt=1,
                arm=(-58, 34), out=12, bend=(72, 100), inward=12, shoulder=10, wrist=10, palm=20, grip=.6)
c.animate("run", run["keys"], 24, True, run["layer"])
k = POSES["stand"][0]
c.animate("idle", {0: k, 24: {**k, "hip": (0, .010, -.012), "curl": 3, "head": (6, 2, -3)}, 48: k}, 48, True)
MINE = {}
if __import__("os").environ.get("POSES_FILE"):                        # another game may bring its own poses
    exec(open(__import__("os").environ["POSES_FILE"]).read(), MINE)
    P = {n: k for n, k in P.items() if n not in MINE["P"] and n not in MINE.get("GONE", ())}
    for n in MINE["P"]:
        ks, long = MINE["keys"](n)
        c.animate(n, ks, long, True)
for n, key in P.items():
    c.animate(n, {0: key, 12: {**key, "curl": key.get("curl", 0) + 2}, 24: key}, 24, True)

# ---- recorded moves: Universal Animation Library 1 and 2 by Quaternius (CC0), turned onto Vesper's own skeleton
import math  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
LIBS = [Path(p) for p in sys.argv[3:5]]
WANT = {"sprint": "Sprint_Loop", "jog": "Jog_Fwd_Loop", "rest": "Idle_Loop", "leap": "NinjaJump_Start", "air": "NinjaJump_Idle_Loop", "touch": "NinjaJump_Land", "roll": "Roll", "slide": "Slide_Loop"}
WANT = {n: v for n, v in WANT.items() if n not in MINE.get("P", {}) and n not in MINE.get("GONE", ())}
MORE = [m.split(":") for m in __import__("os").environ.get("MOVES", "").split()]   # further recorded moves, as "name:library:Clip", library 1 or 2
GRIP = {"sprint": .74, "jog": .64, "roll": .8, "stagger": .5, **{m[0]: float(m[3]) for m in MORE if len(m) > 3}}                # how closed the hands are in it: name:library:Clip:1 is fists
APART = MINE.get("APART", {})                                         # degrees each leg is set outward in a recorded move, so his feet do not fall on one line
SINK = {m[0]: float(m[4]) for m in MORE if len(m) > 4}                 # and a fifth: how much of its going down is kept, 0 for somebody thrown through the air
MORE = [m[:3] for m in MORE]
WANT.update({n: clip for n, _, clip in MORE})
OURS = ["Hip", "Spine1", "Spine2", "Neck", "Head"] + [f"{s}_{b}" for s in "LR" for b in ("Clavicle", "Upperarm", "Forearm", "Hand", "Thigh", "Calf", "Foot")]
MAPS = [dict(zip(OURS, ["DEF-hips", "DEF-spine.001", "DEF-spine.003", "DEF-neck", "DEF-head"] + [f"DEF-{b}.{s}" for s in "LR" for b in ("shoulder", "upper_arm", "forearm", "hand", "thigh", "shin", "foot")])),
        dict(zip(OURS, ["pelvis", "spine_01", "spine_03", "neck_01", "Head"] + [f"{b}_{s}" for s in "lr" for b in ("clavicle", "upperarm", "lowerarm", "hand", "thigh", "calf", "foot")]))]
NEXT = {f"{s}_{a}": f"{s}_{b}" for s in "LR" for a, b in (("Upperarm", "Forearm"), ("Forearm", "Hand"), ("Thigh", "Calf"), ("Calf", "Foot"))}
FACE = Matrix.Rotation(math.radians(90), 4, "Z")                      # the library faces -Y, Vesper faces +X


def fitted(at):                                                       # our resting bones, first turned to lie along theirs. at: where their joints are at rest
    fit = {}
    for b in OURS:
        mine = c.rest[b].to_3x3()
        a, z = (b, NEXT[b]) if b in NEXT else (b.replace("Hand", "Forearm"), b) if b.endswith("Hand") else (None, None)
        fit[b] = (c.joint(z) - c.joint(a)).rotation_difference(at[z] - at[a]).to_matrix() @ mine if a else mine
    return fit


def lay(turns, fit, rise, hold):                                      # one frame: how far each of their bones has turned from rest, laid on ours
    m = {}
    for b in c.order:
        p = c.parent[b]
        local = c.rest[p].inverted() @ c.rest[b] if p else c.rest[b]
        at = (m[p] @ local) if p else c.rest[b].copy()
        m[b] = Matrix.Translation(c.rest[b].translation + Vector((0, 0, rise)) if b == "Hip" else at.translation) @ (turns[b] @ fit[b]).to_4x4() if b in fit else at
    return fingers(m, {"L": hold, "R": hold}, {"L": 0, "R": 0}) if extra else m


def keep(name, frames):
    made = bpy.data.actions.new(name)
    made.use_fake_user = True
    c.arm.animation_data_create()
    c.arm.animation_data.action = made
    prev = {}
    for f, m in enumerate(frames):
        for b in c.order:
            p, pb = c.parent[b], c.arm.pose.bones[b]
            local = c.rest[p].inverted() @ c.rest[b] if p else c.rest[b]
            loc, q, _ = (local.inverted() @ (m[p].inverted() @ m[b] if p else m[b])).decompose()
            if b in prev and prev[b].dot(q) < 0:
                q.negate()
            prev[b] = q
            pb.rotation_mode, pb.rotation_quaternion, pb.location = "QUATERNION", q, loc
            pb.keyframe_insert("rotation_quaternion", frame=f)
            pb.keyframe_insert("location", frame=f)


def record(lib, names):
    kept = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(LIBS[lib]))
    rig = next(o for o in bpy.data.objects if o not in kept and o.type == "ARMATURE")
    names_of = MAPS[lib]
    acts = {a.name.split(".")[0]: a for a in bpy.data.actions}

    def look():
        bpy.context.view_layer.update()
        return {k: FACE @ rig.matrix_world @ rig.pose.bones[v].matrix for k, v in names_of.items()}

    def use(act, f):
        rig.animation_data_create()
        rig.animation_data.action = act
        if getattr(act, "slots", None):
            rig.animation_data.action_slot = act.slots[0]
        bpy.context.scene.frame_set(int(f), subframe=f % 1)
        return look()

    ref = use(acts["A_TPose"], 0)
    legs = c.joint("L_Thigh").z / ref["L_Thigh"].translation.z
    fit = fitted({b: ref[b].translation for b in OURS})
    fps = bpy.context.scene.render.fps
    for ours_name, theirs_name in names.items():
        act = acts[theirs_name]
        a, z = act.frame_range
        count = max(2, round((z - a) / fps * 24))
        frames = []
        for i in range(count + 1):
            now = use(act, a + (z - a) * i / count)
            got = {b: now[b].to_3x3() @ ref[b].to_3x3().inverted() for b in OURS}
            for side, o in (("L", 1), ("R", -1)) if ours_name in APART else ():
                wide = Matrix.Rotation(math.radians(APART[ours_name] * o), 3, "X")
                for b in ("Thigh", "Calf"): got[f"{side}_{b}"] = wide @ got[f"{side}_{b}"]
            frames.append(lay(got, fit, (now["Hip"].translation - ref["Hip"].translation).z * legs * SINK.get(ours_name, 1), GRIP.get(ours_name, .4)))
        keep(ours_name, frames)
    for o in set(bpy.data.objects) - kept:
        bpy.data.objects.remove(o, do_unlink=True)
    for a in acts.values():
        if a.name not in WANT and a.name not in P and a.name not in MINE.get("P", {}) and a.name not in MINE.get("RECORDED", {}) and a.name not in ("run", "idle"):
            bpy.data.actions.remove(a)


OWN = set(a.name for a in bpy.data.actions)
FIGHTS = MINE.get("RECORDED", {})                                     # blows by real athletes, see library/motion/recordings.py: name -> what to change in them
if FIGHTS:
    book = __import__("json").loads((HERE.parent / "library/motion/fights.json").read_text())
    book["moves"].update(__import__("json").loads((HERE.parent / "library/motion/parkour.json").read_text())["moves"])     # the same skeleton at rest
    TURN = FACE.to_3x3() @ Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))   # glTF to ours: y up and facing z, to z up and facing x
    theirs = {b: book["bones"].index(MAPS[1][b]) for b in OURS}
    rest_ = {b: TURN @ Vector(book["rest"][i]) for b, i in theirs.items()}
    fit_, legs_ = fitted(rest_), c.joint("L_Thigh").z / rest_["L_Thigh"].z
    MIRROR, LEGS = Matrix(((1, 0, 0), (0, -1, 0), (0, 0, 1))), ("Thigh", "Calf", "Foot")

    def told(n, f):
        t = book["moves"][n]["turn"][f]
        return {b: TURN @ Matrix([t[i][k:k + 3] for k in (0, 3, 6)]) @ TURN.transposed() for b, i in theirs.items()}
    for n, how in FIGHTS.items():
        src_ = how.get("of", n); mv, frames = book["moves"][src_], []
        for f, up in enumerate(mv["up"]):
            if how.get("sink"): up = min(up, 0)                       # the game throws him up. Only his going down is his own
            got = told(src_, f)
            if "legs" in how:                                         # a boxer stands on a floor and he does not: legs from somebody who is in the air, (move, frame at the start, at the end, 1 for the other side)
                src, a, z, flip = how["legs"]
                q = a + (z - a) * min(1, f / 8)
                A, B_, w = told(src, int(q)), told(src, min(int(q) + 1, 20)), q % 1
                for s in how.get("which", "LR"):                      # both legs, or only the one that does not kick
                    for b in LEGS:
                        o = f"{'LR'['RL'.index(s)] if flip else s}_{b}"
                        rel = (A["Hip"].transposed() @ A[o]).to_quaternion().slerp((B_["Hip"].transposed() @ B_[o]).to_quaternion(), w).to_matrix()
                        got[f"{s}_{b}"] = got["Hip"] @ (MIRROR @ rel @ MIRROR if flip else rel)
            if "arms" in how:                                         # elbows out from the body, about the line his chest faces along
                for side, o in (("L", 1), ("R", -1)):
                    wide = Matrix.Rotation(math.radians(how["arms"] * o), 3, got["Spine2"] @ Vector((1, 0, 0)))
                    for b in ("Upperarm", "Forearm", "Hand"): got[f"{side}_{b}"] = wide @ got[f"{side}_{b}"]
            if "bend" in how:                                         # knees bent and feet apart: ready, not waiting
                for side, o in (("L", 1), ("R", -1)):
                    apart = Matrix.Rotation(math.radians(how.get("apart", 0) * o), 3, "X")
                    for b, k in (("Thigh", -1), ("Calf", 1)): got[f"{side}_{b}"] = apart @ Matrix.Rotation(math.radians(how["bend"] * k), 3, "Y") @ got[f"{side}_{b}"]
            if "lean" in how:                                         # tipped into it, all of him: most at the hit
                tip = Matrix.Rotation(math.radians(how["lean"] * min(1, .45 + .55 * f / 3)), 3, "Y")
                got = {b: tip @ v for b, v in got.items()}
            m = lay(got, fit_, up * legs_ * how.get("rise", .5), how.get("grip", 1))
            if how.get("stand"):                                      # his lowest foot is on the floor, whatever the length of his legs
                low = min(m[f"{s}_Foot"].translation.z - c.rest[f"{s}_Foot"].translation.z for s in "LR")
                m = lay(got, fit_, up * legs_ * how.get("rise", .5) - low, how.get("grip", 1))
            frames.append(m)
        keep(n, frames)
OWN |= set(FIGHTS)
if LIBS:
    record(0, {k: v for k, v in WANT.items() if v in ("Sprint_Loop", "Jog_Fwd_Loop", "Idle_Loop", "Roll")} | {n: q for n, l, q in MORE if l == "1"})
    record(1, {k: v for k, v in WANT.items() if v in ("NinjaJump_Start", "NinjaJump_Idle_Loop", "NinjaJump_Land", "Slide_Loop")} | {n: q for n, l, q in MORE if l == "2"})

def plain(name, image=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    if image:
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.image = image
        m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def skin(name, p, uv=None, shapes=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(p.v.tolist(), [], p.f.tolist())
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.normals_split_custom_set_from_vertices(p.n.tolist())
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(plain(name))
    if uv is None:
        a = me.color_attributes.new("Color", "BYTE_COLOR", "POINT")
        a.data.foreach_set("color", p.a[:, 6:10].ravel())
        me.color_attributes.active_color_index = 0
    else:
        layer, ix = me.uv_layers.new(), np.zeros(len(me.loops), int)
        me.loops.foreach_get("vertex_index", ix)
        layer.data.foreach_set("uv", uv[ix].ravel())
    w = p.a[:, 10:10 + len(V.BONES)]
    for k, b in enumerate(V.BONES):
        g = o.vertex_groups.new(name=b)
        for i in np.flatnonzero(w[:, k] > .01):
            g.add([int(i)], float(w[i, k]), "REPLACE")
        S = b[0]
        if b.endswith("_Hand") and SPLIT:                             # whose finger is it? Ask the bare hand under the glove
            on = np.flatnonzero(w[:, k] > .01)
            ours = np.flatnonzero(KNOW[f"{S.lower()}all"] > .3)
            left = np.ones(len(on))
            if len(on):
                far = np.linalg.norm(p.v[on][:, None] - KNOW["at"][ours][None], axis=2)
                close = np.argsort(far, 1)[:, :3]
                near = 1 / (np.take_along_axis(far, close, 1) + 1e-4)
                near /= near.sum(1, keepdims=True)
            for n, share in SPLIT[S].items():
                f = o.vertex_groups.new(name=n)
                if len(on):
                    mine = (share[ours][close] * near).sum(1)
                    left -= mine
                    for i, x in zip(on, mine):
                        if x > .01:
                            f.add([int(i)], float(x * w[i, k]), "REPLACE")
            for i, x in zip(on, left):
                g.add([int(i)], float(max(0, x) * w[i, k]), "REPLACE")
    if shapes:
        o.shape_key_add(name="Basis")
        for k, n in enumerate(__import__("vesper3").SHAPES):
            q = p.v + p.a[:, 10 + len(V.BONES) + 3 * k:][:, :3]
            o.shape_key_add(name=n).data.foreach_set("co", q.ravel())
    o.parent = c.arm
    o.modifiers.new("Armature", "ARMATURE").object = c.arm
    print(name, len(p.v), "points", len(p.f), "triangles")


skin("body", parts["body"])
u = np.stack(face3.uv(parts["face"].v), 1)
skin("face", V.join(parts["face"], parts["lash"], parts["beard"]), np.concatenate([u, np.tile([.015, .985], (len(parts["lash"].v), 1)), np.tile([.068, .985], (len(parts["beard"].v), 1))]), True)
svg2png(bytestring=face3.svg().encode(), write_to=str(out.parent / "face.png"), output_width=1024, output_height=1024)
bpy.ops.object.select_all(action="DESELECT")
for o in bpy.data.objects:
    if o.type == "ARMATURE" or o.name in ("body", "face"):
        o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS", export_vertex_color="ACTIVE",
                          export_image_format="NONE", export_optimize_animation_size=True, export_force_sampling=True, export_yup=True, export_morph=True, export_morph_normal=False)
print("saved", out.stat().st_size, "actions", [a.name for a in bpy.data.actions])
