# Game Engineering, Performance & Math

Distilled from:
- **Data-Oriented Design and C++** — Mike Acton (CppCon / GDC philosophy)
- **Math for Game Programmers: Predictable Projectiles** — Chris Stark (GDC)
- **A Visual Guide to Quaternions and Dual Quaternions** — Hamish Todd (GDC)

---

## 1. Data-Oriented Design (*Mike Acton*)

The purpose of all game code is to transform input data into output data—fast and predictably.

- **Know your data, not just your abstractions:** Before designing class hierarchies, ask: *What is the actual data? How many instances exist? How often is it read/written? What is the most common case?*
- **Design for the common case, not the single-instance edge case:** If you update 1,000 bullets or particles per frame, don't design an API around `Bullet.update()` scattered across heap-allocated objects—operate over contiguous arrays (Structure of Arrays / SoA) so the CPU cache stays hot.
- **Where there is one, there are many:** Prefer batch processing over per-object virtual calls in hot loops (physics, AI perception, rendering, particles, collision).
- **Avoid pointer chasing and hidden allocations in the game loop:** Pre-allocate pools/arenas for transient entities (projectiles, VFX, audio voices, damage numbers) so frame times don't spike from GC or heap fragmentation.
- **Measure before optimizing—and profile real scenes:** Frame-time budgets (16.6 ms at 60 FPS, 8.3 ms at 120 FPS) are won by eliminating cache misses and redundant work, not micro-tweaking cold code.

## 2. Predictable Projectiles & Target Leading (*Chris Stark*)

### Leading a Moving Target (Constant Speed Projectile)
Given shooter position `P_s`, target position `P_t`, target velocity `V_t`, and projectile speed `s`:

Let `D = P_t - P_s`. Solve for intercept time `t > 0` where `|D + V_t * t| = s * t`:

- `a = dot(V_t, V_t) - s * s`
- `b = 2 * dot(D, V_t)`
- `c = dot(D, D)`
- Solve `a * t^2 + b * t + c = 0` for the smallest positive real root `t`.
- Aim point = `P_t + V_t * t` (if no positive real root exists, the target is outrunning the projectile—fallback to direct aim or skip firing).

### Ballistic Arcs (Gravity-Affected Projectiles)
Given start `P_0`, target `P_1`, gravity `g` (positive downward), and desired flight time `T`:
- Horizontal velocity: `V_xz = (P_1.xz - P_0.xz) / T`
- Vertical velocity: `V_y = (P_1.y - P_0.y + 0.5 * g * T * T) / T`

*Design tip:* Parameterizing arcs by **flight time `T`** (or apex height) is far easier for designers and AI to control than solving raw launch angles.

## 3. Clean 3D Rotations with Quaternions (*Hamish Todd*)

- **Store and interpolate orientations as unit quaternions, not Euler angles:** Euler angles suffer from gimbal lock and ugly, non-shortest-path interpolation.
- **Normalize periodically:** Floating-point drift accumulates across repeated multiplications; re-normalize quaternions after compounding rotations.
- **Use `slerp` (or `nlerp` for small/fast steps) with shortest-path check:** Remember `q` and `-q` represent the *exact same orientation*. Before interpolating between `q1` and `q2`, if `dot(q1, q2) < 0`, negate `q2` so the object doesn't spin the long way around (350° instead of 10°).
- **Compose in local vs. world order deliberately:** Keep a clear convention (e.g., `worldDelta * current` vs `current * localDelta`) and never mix Euler hacks with quaternion state.

## Anti-Pattern Checklist

- [ ] Are hot loops (bullets, particles, enemies) free of per-frame heap allocations and GC spikes?
- [ ] Are transient game objects pooled instead of repeatedly spawned and destroyed?
- [ ] Are projectile/ballistic formulas parameterized by designer-readable values (speed, flight time, apex)?
- [ ] Do quaternion interpolations check `dot(q1, q2) < 0` to guarantee shortest-path rotation?
- [ ] Are all time-dependent updates frame-rate independent (fixed timestep for physics, `dt`-safe damping for visuals)?
