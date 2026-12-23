# Graph editor, F-curves and NLA

## Interpolation
- Constant (stepped): blocking — judge poses and timing without drift.
- Bézier: final motion; auto-clamped tangents avoid overshoot.
- Linear: mechanical motion, cycles that must not ease (turntables).

## Reading curves
- Slope = speed; flat = stopped; spikes = pops; S-shapes on translation = ease in/out.
- Fix gimbal flips with Euler filter or quaternions; check arcs with motion paths.

## Cycles
- Cycles F-modifier + matching first/last keys; "Make Cyclic" for walk loops; offset in place or with
  root motion.

## Smoothing
- Gaussian smooth F-curve modifier (Blender 5.1+) — non-destructive smoothing for mocap.

## Layered / slotted actions (Blender 4.4+)
- Actions hold slots for multiple data-blocks; F-curves live in `action.layers[].strips[].channelbag(slot)`
  (scripts must not use `action.fcurves` in 5.x).
- NLA strips layer actions (base walk + upper-body wave); bake before export.

## Game action libraries
One action per clip (idle, walk, run, jump_start, jump_loop, land); name consistently; set frame
ranges; export all actions or NLA tracks per the engine pipeline.
