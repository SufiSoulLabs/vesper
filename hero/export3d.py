"""Vesper as a live 3D character: python export3d.py give|keep OUT.glb LIBRARY1.glb LIBRARY2.glb

Everything becomes two skinned meshes: "body", with its colours in the vertices (alpha 0 = this part shines), and "face", with a drawing.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / ".claude/skills/character-animation-pipeline/scripts")]
import bpy
import vesper as V
from actions import make_gait
from charkit import lin
from poses import POSES

side, out = sys.argv[1], Path(sys.argv[2]).resolve()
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
}
c = V.build(V.make_faces(out.parent / "faces", side=side), side=side)
run = make_gait(24, .165, .34, lift=.115, knee=30, lean=17, push=62, bounce=.030, sway=.004, roll=2, twist=7, chest=11, tilt=1,
                arm=(-58, 34), out=12, bend=(72, 100), inward=12, shoulder=10, wrist=10, palm=20, grip=.6)
c.animate("run", run["keys"], 24, True, run["layer"])
k = POSES["stand"][0]
c.animate("idle", {0: k, 24: {**k, "hip": (0, .010, -.012), "curl": 3, "head": (6, 2, -3)}, 48: k}, 48, True)
for n, key in P.items():
    c.animate(n, {0: key, 12: {**key, "curl": key.get("curl", 0) + 2}, 24: key}, 24, True)

# ---- recorded moves: Universal Animation Library 1 and 2 by Quaternius (CC0), turned onto Vesper's own skeleton
import math  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
LIBS = [Path(p) for p in sys.argv[3:5]]
WANT = {"sprint": "Sprint_Loop", "jog": "Jog_Fwd_Loop", "rest": "Idle_Loop", "leap": "NinjaJump_Start", "air": "NinjaJump_Idle_Loop", "touch": "NinjaJump_Land", "roll": "Roll", "slide": "Slide_Loop"}
OURS = ["Hip", "Spine1", "Spine2", "Neck", "Head"] + [f"{s}_{b}" for s in "LR" for b in ("Clavicle", "Upperarm", "Forearm", "Hand", "Thigh", "Calf", "Foot")]
MAPS = [dict(zip(OURS, ["DEF-hips", "DEF-spine.001", "DEF-spine.003", "DEF-neck", "DEF-head"] + [f"DEF-{b}.{s}" for s in "LR" for b in ("shoulder", "upper_arm", "forearm", "hand", "thigh", "shin", "foot")])),
        dict(zip(OURS, ["pelvis", "spine_01", "spine_03", "neck_01", "Head"] + [f"{b}_{s}" for s in "lr" for b in ("clavicle", "upperarm", "lowerarm", "hand", "thigh", "calf", "foot")]))]
NEXT = {f"{s}_{a}": f"{s}_{b}" for s in "LR" for a, b in (("Upperarm", "Forearm"), ("Forearm", "Hand"), ("Thigh", "Calf"), ("Calf", "Foot"))}
FACE = Matrix.Rotation(math.radians(90), 4, "Z")                      # the library faces -Y, Vesper faces +X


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
    fit = {}
    for b in OURS:                                                   # first turn our resting bone to lie along theirs
        mine = c.rest[b].to_3x3()
        if b in NEXT:
            ours, theirs = c.joint(NEXT[b]) - c.joint(b), ref[NEXT[b]].translation - ref[b].translation
            mine = ours.rotation_difference(theirs).to_matrix() @ mine
        elif b.endswith("Hand"):
            p = b.replace("Hand", "Forearm")
            ours, theirs = c.joint(b) - c.joint(p), ref[b].translation - ref[p].translation
            mine = ours.rotation_difference(theirs).to_matrix() @ mine
        fit[b] = mine
    fps = bpy.context.scene.render.fps
    for ours_name, theirs_name in names.items():
        act = acts[theirs_name]
        a, z = act.frame_range
        count = max(2, round((z - a) / fps * 24))
        frames = []
        for i in range(count + 1):
            now, m = use(act, a + (z - a) * i / count), {}
            for b in c.order:
                p = c.parent[b]
                local = c.rest[p].inverted() @ c.rest[b] if p else c.rest[b]
                at = (m[p] @ local) if p else c.rest[b].copy()
                if b in fit:
                    turn = (now[b].to_3x3() @ ref[b].to_3x3().inverted()).to_4x4() @ fit[b].to_4x4()
                    where = at.translation
                    if b == "Hip":
                        move = (now[b].translation - ref[b].translation) * legs
                        where = c.rest[b].translation + Vector((0, 0, move.z))
                    m[b] = Matrix.Translation(where) @ turn
                else:
                    m[b] = at
            frames.append(m)
        made = bpy.data.actions.new(ours_name)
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
    for o in set(bpy.data.objects) - kept:
        bpy.data.objects.remove(o, do_unlink=True)
    for a in acts.values():
        if a.name not in WANT and a.name not in P and a.name not in ("run", "idle"):
            bpy.data.actions.remove(a)


OWN = set(a.name for a in bpy.data.actions)
if LIBS:
    record(0, {k: v for k, v in WANT.items() if v in ("Sprint_Loop", "Jog_Fwd_Loop", "Idle_Loop", "Roll")})
    record(1, {k: v for k, v in WANT.items() if v.startswith(("Ninja", "Slide"))})

SHINE = ("light", "hot", "line")
meshes = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_render]
face = [o for o in meshes if o.data.materials[0] == c.mats["face"]]
body = [o for o in meshes if o not in face]
for o in body:
    name = next(n for n, m in c.mats.items() if m == o.data.materials[0])
    r = c.looks[c.mats[name].name]["color"]
    rgb = lin("#%02x%02x%02x" % tuple(r))
    a = o.data.color_attributes.new("Color", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", [*rgb[:3], 0.0 if name in SHINE else 1.0] * len(o.data.vertices))
    for layer in list(o.data.uv_layers):
        o.data.uv_layers.remove(layer)


def plain(name, image=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    if image:
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.image = image
        m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    return m


for objs, name, mat in ((body, "body", plain("body")), (face, "face", plain("face"))):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.data.materials.clear()
        o.data.materials.append(mat)
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    o.name = name
    before = len(o.data.vertices)
    goal = 15000 if name == "body" else 2000
    if before > goal:                                                 # light enough for a phone
        d = o.modifiers.new("d", "DECIMATE")
        d.ratio = goal / before
        bpy.ops.object.modifier_move_to_index(modifier="d", index=0)
        bpy.ops.object.modifier_apply(modifier="d")
    print(name, before, "->", len(o.data.vertices))
    if name == "body":
        o.data.color_attributes.active_color_index = 0
bpy.ops.object.select_all(action="DESELECT")
for o in bpy.data.objects:
    if o.type == "ARMATURE" or o.name in ("body", "face"):
        o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS", export_vertex_color="ACTIVE",
                          export_image_format="NONE", export_optimize_animation_size=True, export_force_sampling=True, export_yup=True)
print("saved", out.stat().st_size, "actions", [a.name for a in bpy.data.actions])
