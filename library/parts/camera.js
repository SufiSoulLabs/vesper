// A camera that follows from behind, comes closer when a wall is in the way, looks a little ahead, and shakes.
//   const eye = makeCamera(cam, { ray: (from, dir, far) => distance to the first wall, or far });
//   eye.turn(dx, dy) from the input. eye.follow(position, velocity, dt) every picture. eye.trail(...) for hills and speed. eye.walk(input.move()) turns a stick into a direction on the ground
import * as THREE from 'three';
const ease = (k, dt) => 1 - Math.exp(-k * dt);                          // the same smoothness at 30 and at 120 pictures a second
export function makeCamera(cam, { ray = (a, d, far) => far, far = 4.5, up = 1.6, side = .5, ahead = .04, quick = 1e3, calm = matchMedia('(prefers-reduced-motion: reduce)').matches } = {}) {
  const at = new THREE.Vector3(), want = new THREE.Vector3(), dir = new THREE.Vector3(), across = new THREE.Vector3(), out = new THREE.Vector3(); let dist = far, trauma = 0, clock = 0, first = true;
  const eye = { yaw: 0, pitch: .15, far, low: -1.1, high: 1.25,
    turn(dx, dy) { eye.yaw -= dx; eye.pitch = Math.min(eye.high, Math.max(eye.low, eye.pitch + dy)); },
    shake(v) { if (!calm) trauma = Math.min(1, trauma + v); }, cut() { first = true; },   // cut: after a jump to another place, do not glide there
    walk(m) { const s = Math.sin(eye.yaw), c = Math.cos(eye.yaw); return out.set(m.x * c - m.y * s, 0, -m.x * s - m.y * c); },
    // For somebody fast over hills, before follow, while the player is not looking round himself: it swings in behind his speed, and looks from higher up when the hill behind him would push it into his back
    trail(p, v, dt, { pitch = .17, most = .62, turn = 1.5 } = {}) {
      const d = Math.atan2(-v.x, -v.z) - eye.yaw; eye.yaw += Math.atan2(Math.sin(d), Math.cos(d)) * ease(turn, dt); want.copy(p).y += up;
      const long = eye.far + v.length() / 16;   /* at speed it hangs back, so it is further away than far */
      for (; pitch < most; pitch += .09) { const c = Math.cos(pitch); dir.set(Math.sin(eye.yaw) * c, Math.sin(pitch), Math.cos(eye.yaw) * c); if (ray(want, dir, long) >= long - .7) break; }
      eye.pitch += (pitch - eye.pitch) * ease(pitch > eye.pitch ? 5 : 1.4, dt);
    },
    follow(p, v, dt) {
      want.copy(p).addScaledVector(v, calm ? 0 : ahead); want.y += up; if (first || at.distanceTo(want) > 14) { at.copy(want); dist = eye.far; first = false; } else at.lerp(want, ease(16, dt));
      const c = Math.cos(eye.pitch); dir.set(Math.sin(eye.yaw) * c, Math.sin(eye.pitch), Math.cos(eye.yaw) * c); across.set(Math.cos(eye.yaw), 0, -Math.sin(eye.yaw));
      const room = Math.max(1.1, Math.min(eye.far, ray(at, dir, eye.far + .6) - .6)); dist += (room - dist) * ease(room < dist ? quick : 5, dt);              // in at once, out slowly: never a look through a wall. Where the walls are only hills, quick: 14 is calmer, and the game keeps the camera above the ground
      cam.position.copy(at).addScaledVector(dir, dist).addScaledVector(across, side * Math.min(1, dist / 5)); cam.lookAt(want.copy(at).addScaledVector(across, side * Math.min(1, dist / 5)));
      clock += dt; trauma = Math.max(0, trauma - dt * 1.6); if (trauma) { const k = trauma * trauma; cam.rotateZ(Math.sin(clock * 47) * .05 * k); cam.rotateX(Math.sin(clock * 61 + 1) * .03 * k); cam.rotateY(Math.sin(clock * 53 + 2) * .03 * k); }
    } };
  return eye;
}

// Keeps several things in one picture, whatever the shape of the screen: a girl and her kite, a boat and the lighthouse.
//   const k = fit(cam, [feet, head, kite], { from: V(0, .25, 1), safe: { left: .06, right: .06, top: .14, bottom: .2 }, near: 4 });  cam.position.lerp(k, ...)
// from: the side the camera looks from, flat and a little up. safe: how much of each edge belongs to buttons and words. near: never closer. It turns the camera and gives the place for it (a new point each time: ease towards it, or it is stiff)
// It knows nothing of walls. Test, two thousand scenes on five shapes of screen: node library/parts/check/fit.mjs
export function fit(cam, points, { from = new THREE.Vector3(0, .2, 1), safe = {}, near = 2 } = {}) {
  const f = new THREE.Vector3().copy(from).normalize().negate(), r = new THREE.Vector3(0, 1, 0).cross(f).negate().normalize(), u = new THREE.Vector3().crossVectors(r, f), t = Math.tan(cam.fov * Math.PI / 360), w = t * cam.aspect, e = { left: .06, right: .06, top: .08, bottom: .08, ...safe };
  const L = w * (1 - 2 * e.left), R = w * (1 - 2 * e.right), T = t * (1 - 2 * e.top), B = t * (1 - 2 * e.bottom); let a = -1e9, b = 1e9, c = -1e9, d = 1e9, z = 1e9;
  for (const p of points) { const x = p.dot(r), y = p.dot(u), q = p.dot(f); a = Math.max(a, x - R * q); b = Math.min(b, x + L * q); c = Math.max(c, y - T * q); d = Math.min(d, y + B * q); z = Math.min(z, q); }
  z = Math.min(z - near, (b - a) / (L + R), (d - c) / (T + B)); const x = (a + R * z + b - L * z) / 2, y = (c + T * z + d - B * z) / 2;
  cam.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(r, u, f.clone().negate())); return new THREE.Vector3().addScaledVector(r, x).addScaledVector(u, y).addScaledVector(f, z);
}
