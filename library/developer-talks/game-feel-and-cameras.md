# Game Feel, Movement & Cameras

Distilled from:
- **The Art of Screenshake** — Jan Willem Nijman (Vlambeer)
- **Juice It or Lose It** — Martin Jonasson
- **Math for Game Programmers: Building a Better Jump** — Kyle Pittman (GDC 2016)
- **Math for Game Programmers: Juicing Your Cameras With Math** — Squirrel Eiserloh (GDC 2016)
- **50 Game Camera Mistakes** — John Nesky (*Journey*, GDC)

---

## 1. Making Actions Feel Tactile ("Juice") (*Nijman*, *Jonasson*)

Every player input should produce layered, proportional, multi-sensory feedback.

- **Hitstop (impact freeze frames):** Pause animation/physics for 2–6 frames (~30–100 ms) on heavy hits. Small hits get tiny or zero hitstop; lethal or critical hits get longer hitstop. This sells weight better than damage numbers ever can.
- **Permanence:** Leave evidence of combat in the world—shell casings, scorch marks, skid marks, corpses, cracks. It makes the world feel physically affected by the player.
- **Flash & silhouette read:** Flash damaged targets white for 1–3 frames on hit so the player gets instant visual confirmation without reading a health bar.
- **Squash, stretch, and recoil:** Apply brief scale deformation on jump takeoff, landing, firing, and impacts; push the player or weapon slightly backward on recoil.
- **Bass-heavy layered audio + pitch variance:** Randomize pitch (±5–10%) on repeated sounds (footsteps, shots, hits) so they never sound robotic, and layer a subtle low-end thump on impacts.
- **Rule of restraint:** Juice must amplify *clarity*, never obscure hitboxes, telegraphs, or player position. Always provide a screen-shake intensity / reduce-motion setting.

## 2. Parameterized Jump Physics (*Kyle Pittman*)

Never tune jumps by blindly guessing `gravity` and `jumpVelocity`—changing one breaks the other.

- **Expose designer-friendly parameters:**
  - `h`: desired jump peak height (in world units)
  - `t_h`: desired time to reach apex (or `x_h`: horizontal distance to apex at run speed `v_x`)
- **Derive physics constants from them:**
  - `v_0 = (2 * h) / t_h`
  - `g = (-2 * h) / (t_h * t_h)`
  *(Or using horizontal distance `x_h` and horizontal speed `v_x`: `v_0 = (2 * h * v_x) / x_h` and `g = (-2 * h * v_x * v_x) / (x_h * x_h)`.)*
- **Asymmetric gravity feels snappier:** Use higher gravity on descent (`1.3x`–`2.0x` rising gravity) so falling feels crisp instead of floaty.
- **Variable jump height:** Cut upward velocity (or apply extra gravity) when the player releases the jump button early.
- **Player-forgiving input windows (essential for platformers/action games):**
  - **Coyote time:** Allow jumping for ~80–120 ms *after* walking off a ledge.
  - **Jump buffering:** Buffer a jump press for ~80–120 ms *before* touching the ground so it fires immediately on landing.
  - **Corner correction / head bonk nudge:** Slightly nudge the player around the outermost 2–4 pixels of an overhead corner instead of stopping their jump dead.

## 3. Juicing Cameras with Math (*Squirrel Eiserloh*)

- **Use Trauma, not raw Shake:**
  - Maintain a scalar `trauma` in `[0, 1]`. Add to `trauma` on hits/explosions; decay it linearly over time.
  - Compute `shake = trauma * trauma` (or `trauma^3`). Squaring makes light hits subtle while big hits feel explosive, and produces a natural ease-out curve.
- **Drive shake with Perlin/Simplex noise, not `random()`:** Pure white-noise jitter looks broken and harsh. Sample 1D Perlin noise at `time * frequency` with distinct seeds for `offsetX`, `offsetY`, and `angle` (roll).
- **Smoothly damp camera follow:** Use frame-rate-independent exponential damping (`1 - exp(-lambda * dt)`) rather than naive `lerp(a, b, 0.1)` which behaves differently at 60 Hz vs 144 Hz.
- **Look-ahead & framing:** Bias the camera slightly in the direction of movement or aim so the player sees upcoming threats instead of what's already behind them.

## 4. Camera Pitfalls to Avoid (*John Nesky — 50 Game Camera Mistakes*)

- **Don't let geometry clip between camera and player:** Sweep/sphere-cast from target to camera and pull inward smoothly, or fade occluding walls.
- **Don't yank camera control away abruptly:** When transitioning between gameplay and focus/cutscene cameras, blend smoothly and preserve player orientation when handing control back.
- **Don't tie camera rotation to raw player wobble:** Filter out micro-bounces (stairs, minor bumps) from the camera target's Y-axis so the horizon stays calm.
- **Respect motion comfort:** Keep roll angles small, avoid sudden FOV whips, and keep the player's focal anchor steady.

## Anti-Pattern Checklist

- [ ] Are jump/movement physics derived from readable design parameters (`height`, `timeToApex`) instead of magic numbers?
- [ ] Are coyote time and input buffering implemented for timing-sensitive actions?
- [ ] Does screen shake use `trauma^2` + Perlin noise with a user accessibility toggle?
- [ ] Are camera smoothing/damping formulas frame-rate independent (`dt`-safe)?
- [ ] Does every hit provide instant visual + audio feedback without obscuring gameplay?
