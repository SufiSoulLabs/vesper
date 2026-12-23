# Mocap and AI-mocap clean-up

## Sources
Optical suits, inertial suits (e.g. Rokoko), video-based AI mocap (several services), Unreal 5.9
MetaHuman markerless capture (beta: one performer, static camera, Windows), and text-to-motion or
guided generation (Unreal 5.9 experimental). Check current availability and licence terms for each.

## Clean-up order
1. Retarget to your skeleton (IK Retargeter in Unreal; Rokoko/ARP retargeting or constraints in Blender).
2. Fix root: floor alignment, facing direction, world drift.
3. **Foot planting:** lock feet at contacts (IK with contact keys) — the biggest quality win.
4. Filter jitter (Gaussian smooth / Butterworth) without killing impacts.
5. Hands and fingers (often bad in video mocap).
6. Reduce keys for editability; add exaggeration and polish.
7. Loop and blend for games (match first/last frames).

## Common artefacts
Foot skate, knee pops, interpenetration, floaty hands, wrong scale (root speed vs stride), arm
flipping near T-pose — fix before polish.
