#!/usr/bin/env python3
"""Spacing chart: where each inbetween sits between two keys (0 = first key, 1 = second key).

    python spacing_chart.py --between 5 --ease inout     # slow in and slow out
    python spacing_chart.py --between 5 --ease halves    # classic 'favour the key' halving
    python spacing_chart.py --selftest
Eases: linear, in (slow out of first key), out (slow into second key), inout, halves.
"""
import argparse
import math
import sys


def spacing(n_between, ease="inout"):
    steps = n_between + 1
    ts = [i / steps for i in range(1, steps)]
    if ease == "linear":
        return ts
    if ease == "in":                         # starts slow, speeds up
        return [t * t for t in ts]
    if ease == "out":                        # fast start, slows into the key
        return [1 - (1 - t) ** 2 for t in ts]
    if ease == "inout":
        return [(1 - math.cos(math.pi * t)) / 2 for t in ts]
    if ease == "halves":                     # each drawing halves the remaining distance to key 2
        return [1 - 0.5 ** i for i in range(1, n_between + 1)]
    raise ValueError("ease must be linear, in, out, inout or halves")


def chart(values, width=50):
    line = [" "] * (width + 1)
    line[0] = line[width] = "|"
    for v in values:
        line[round(v * width)] = "."
    return "".join(line)


def selftest():
    s = spacing(3, "linear")
    assert s == [0.25, 0.5, 0.75]
    io = spacing(3, "inout")
    assert abs(io[1] - 0.5) < 1e-9 and io[0] < 0.25 and io[2] > 0.75
    assert spacing(3, "halves") == [0.5, 0.75, 0.875]
    assert all(a < b for a, b in zip(spacing(6, "out"), spacing(6, "out")[1:]))
    print("selftest ok: linear even, inout clusters at both keys, halves 0.5/0.75/0.875")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--between", type=int, default=5, help="number of inbetweens")
    ap.add_argument("--ease", default="inout", choices=["linear", "in", "out", "inout", "halves"])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    v = spacing(a.between, a.ease)
    print(chart(v))
    print("  ".join(f"{x:.3f}" for x in v))


if __name__ == "__main__":
    sys.exit(main())
