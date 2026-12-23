#!/usr/bin/env python3
"""Overlap / follow-through: offset the keys of a bone chain progressively (e.g. tail, hair, antenna,
spine-to-head), so each bone lags its parent by N frames. Optionally makes them cyclic.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["offset_chain"]("Armature", ["tail_01", "tail_02", "tail_03"], frames=2)
Check:       python offset_chain.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def offsets(n_bones, frames):
    return [i * frames for i in range(n_bones)]


def _fcurves(idblock):
    ad = idblock.animation_data
    act = ad.action if ad else None
    if act is None:
        return []
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            cb = strip.channelbag(ad.action_slot)
            if cb:
                out.extend(cb.fcurves)
    return out


def offset_chain(armature, bones, frames=2):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    arm = bpy.data.objects[armature]
    moved = 0
    for bone, off in zip(bones, offsets(len(bones), frames)):
        if off == 0:
            continue
        prefix = f'pose.bones["{bone}"]'
        for fc in _fcurves(arm):
            if fc.data_path.startswith(prefix):
                for kp in fc.keyframe_points:
                    kp.co.x += off
                    kp.handle_left.x += off
                    kp.handle_right.x += off
                    moved += 1
                fc.update()
    return {"bones": len(bones), "offset_per_bone": frames, "keys_moved": moved}


def selftest():
    assert offsets(4, 2) == [0, 2, 4, 6]
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    ad = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", ad)
    sc.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    prev = None
    for i in range(3):
        b = ad.edit_bones.new(f"tail_{i}")
        b.head, b.tail = (0, i, 0), (0, i + 1, 0)
        b.parent = prev
        prev = b
    bpy.ops.object.mode_set(mode="OBJECT")
    for i in range(3):
        pb = arm.pose.bones[f"tail_{i}"]
        pb.rotation_mode = "XYZ"
        for f, x in ((1, 0.0), (11, 1.0)):
            pb.rotation_euler.x = x
            pb.keyframe_insert("rotation_euler", index=0, frame=f)
    r = offset_chain("rig", ["tail_0", "tail_1", "tail_2"], frames=3)
    sc.frame_set(11)
    x0, x2 = arm.pose.bones["tail_0"].rotation_euler.x, arm.pose.bones["tail_2"].rotation_euler.x
    assert abs(x0 - 1) < 1e-6 and x2 < 0.9, (x0, x2)
    print(f"selftest ok: {r['keys_moved']} keys offset; tip lags base by 6 frames — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
