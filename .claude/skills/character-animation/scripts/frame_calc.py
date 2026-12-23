#!/usr/bin/env python3
"""Frames <-> seconds <-> timecode, and music beats in frames.

    python frame_calc.py --seconds 7.5 --fps 24
    python frame_calc.py --frames 180 --fps 30
    python frame_calc.py --bpm 120 --fps 24
    python frame_calc.py --selftest
Timecode is non-drop-frame (HH:MM:SS:FF); for 23.976/29.97 the nominal 24/30 frame count is used.
"""
import argparse
import sys


def nominal(fps):
    return round(fps)


def to_frames(seconds, fps):
    return round(seconds * fps)


def to_seconds(frames, fps):
    return frames / fps


def timecode(frames, fps):
    n = nominal(fps)
    ff = frames % n
    s = frames // n
    return f"{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}:{ff:02d}"


def beat_frames(bpm, fps):
    return 60.0 / bpm * fps


def selftest():
    assert to_frames(7.5, 24) == 180 and abs(to_seconds(180, 30) - 6) < 1e-9
    assert timecode(3725 * 24 + 5, 24) == "01:02:05:05"
    assert beat_frames(120, 24) == 12 and abs(beat_frames(128, 30) - 14.0625) < 1e-9
    print("selftest ok: 7.5 s = 180 f @24; TC 01:02:05:05; 120 BPM = 12 f @24")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seconds", type=float)
    ap.add_argument("--frames", type=int)
    ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--bpm", type=float)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.seconds is not None:
        f = to_frames(a.seconds, a.fps)
        print(f"{a.seconds:g} s = {f} frames at {a.fps:g} fps ({timecode(f, a.fps)})")
    if a.frames is not None:
        print(f"{a.frames} frames = {to_seconds(a.frames, a.fps):.3f} s at {a.fps:g} fps ({timecode(a.frames, a.fps)})")
    if a.bpm:
        b = beat_frames(a.bpm, a.fps)
        print(f"{a.bpm:g} BPM at {a.fps:g} fps: 1 beat = {b:.2f} frames, 1 bar (4/4) = {4 * b:.2f} frames")


if __name__ == "__main__":
    sys.exit(main())
