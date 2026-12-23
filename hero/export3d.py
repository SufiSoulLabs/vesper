"""Vesper as a live 3D character: python export3d.py give|keep OUT.glb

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
    if o.type in ("MESH", "ARMATURE"):
        o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS", export_vertex_color="ACTIVE",
                          export_image_format="NONE", export_optimize_animation_size=True, export_force_sampling=True, export_yup=True)
print("saved", out.stat().st_size, "actions", [a.name for a in bpy.data.actions])
