#!/usr/bin/env python3
"""Switch keyframe interpolation for blocking/spline passes: stepped (CONSTANT), BEZIER, LINEAR.
Works with Blender 5.x layered actions and older action layouts.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["set_interpolation"](["Armature"], mode="block")    # block | spline | linear
Check:       python key_interpolation.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None

MODES = {"block": "CONSTANT", "stepped": "CONSTANT", "spline": "BEZIER", "linear": "LINEAR"}


def resolve(mode):
    if mode not in MODES:
        raise ValueError(f"mode must be one of {sorted(MODES)}")
    return MODES[mode]


def fcurves_of(idblock):
    ad = getattr(idblock, "animation_data", None)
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


def set_interpolation(object_names, mode="block"):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    interp = resolve(mode)
    n = 0
    for name in object_names:
        for fc in fcurves_of(bpy.data.objects[name]):
            for kp in fc.keyframe_points:
                kp.interpolation = interp
                n += 1
            fc.update()
    return {"keys_changed": n, "interpolation": interp}


def selftest():
    assert resolve("block") == "CONSTANT" and resolve("spline") == "BEZIER"
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    cube = bpy.data.objects["Cube"]
    cube.location.x = 0; cube.keyframe_insert("location", index=0, frame=1)
    cube.location.x = 10; cube.keyframe_insert("location", index=0, frame=11)
    set_interpolation(["Cube"], "block")
    bpy.context.scene.frame_set(10)
    assert abs(cube.location.x) < 1e-6, cube.location.x          # stepped holds the first pose
    set_interpolation(["Cube"], "linear")
    bpy.context.scene.frame_set(6)
    assert abs(cube.location.x - 5) < 1e-6, cube.location.x
    print("selftest ok: stepped holds pose, linear halfway = 5.0 — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
