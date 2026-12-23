#!/usr/bin/env python3
"""Walk/run cycle timing: contact, down, passing, up frames for any frames-per-step and fps,
plus forward speed from stride length. Optionally drops timeline markers in Blender.

    python walk_cycle_timing.py --step 12 --fps 24 --stride 0.75
    In Blender: ns = {}; exec(open(PATH).read(), ns); ns["add_markers"](step=12, start=1)
    python walk_cycle_timing.py --selftest
"""
import argparse
import sys

try:
    import bpy
except ImportError:
    bpy = None

FEEL = [(4, "very fast run"), (6, "run / fast cartoon walk"), (8, "fast walk"), (12, "natural brisk walk"),
        (16, "stroll"), (20, "elderly or tired"), (24, "slow, heavy"), (10**9, "very slow")]


def keys_for_step(step, start=1, side="R"):
    """Key frames for one step. Positions within the step: contact 0, down 1/4, passing 1/2, up 3/4."""
    return [(start, f"contact_{side}"), (start + round(step / 4), f"down_{side}"),
            (start + round(step / 2), f"passing_{side}"), (start + round(3 * step / 4), f"up_{side}")]


def cycle(step, start=1):
    keys = keys_for_step(step, start, "R") + keys_for_step(step, start + step, "L")
    return keys + [(start + 2 * step, "contact_R (loop)")]


def feel(step_frames_24):
    return next(d for f, d in FEEL if step_frames_24 <= f)


def speed(stride_m, step, fps):
    steps_per_s = fps / step
    return stride_m * steps_per_s


def add_markers(step=12, start=1):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    for f, name in cycle(step, start):
        sc.timeline_markers.new(name, frame=f)
    sc.frame_start, sc.frame_end = start, start + 2 * step - 1
    return {"markers": len(cycle(step, start)), "cycle_frames": 2 * step}


def selftest():
    c = cycle(12, 1)
    assert [f for f, _ in c] == [1, 4, 7, 10, 13, 16, 19, 22, 25], c
    assert feel(12) == "natural brisk walk" and feel(6) == "run / fast cartoon walk"
    assert abs(speed(0.75, 12, 24) - 1.5) < 1e-9
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    r = add_markers(12, 1)
    assert r["markers"] == 9 and bpy.context.scene.frame_end == 24
    print("selftest ok: 12-frame step -> 24-frame cycle, 9 markers, 1.5 m/s at 0.75 m stride — blender ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--step", type=int, default=12, help="frames per step")
    ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--stride", type=float, help="stride length in metres (one step)")
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    step24 = a.step * 24 / a.fps
    print(f"{a.step} frames/step at {a.fps:g} fps ≈ {step24:.1f} at 24 fps: {feel(step24)}")
    for f, n in cycle(a.step, a.start):
        print(f"  frame {f:>4}  {n}")
    if a.stride:
        print(f"Forward speed: {speed(a.stride, a.step, a.fps):.2f} m/s (match root motion to avoid foot slide)")


if __name__ == "__main__":
    sys.exit(main())
