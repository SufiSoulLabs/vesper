// The last blow. The strike itself is one frame; what comes before and after it is held (from how Demon Slayer draws a fight).
// 1 the world stops with the fist landing and the camera cuts to the side  2 one frame in ink  3 one comic panel, held  4 only then does it burst, slowly  5 the camera goes home.
// The enemy is not hit until step 4, so no spark can ever cover him.
import * as THREE from 'three';
import { U } from './look.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0);
export const T = { ink: .10, panel: .50, slow: .60, home: .35, glint: .22 };        // real seconds

export function makeFinale({ cam, P, C, bones, look, ray, word, Sound, calm }) {
  const dir = V(), F = { on: false, t: 0, hit: false, dir }, mid = V(), off = V(), way = V(), at = V(), a = V(), b = V(), Q = new THREE.Quaternion(), M = new THREE.Matrix4(); let done = null, far = 6, foe = null, big = false;
  const end = T.ink + T.panel;
  F.start = (f, size, then) => {                                         // size: how big the thing is, in metres from its middle
    if (calm || F.on) return false; foe = f; big = size > 1.5; done = then; F.on = true; F.hit = false; F.t = 0; dir.copy(P.p).setY(P.p.y + 1).sub(f.p).negate(); if (dir.lengthSq() < .04) dir.copy(P.lead); dir.normalize(); dir.y = Math.max(-1, Math.min(1, dir.y)) * (big ? .08 : .35); dir.normalize();
    f.face.copy(dir).negate().setY(0).normalize();                        // upright, and facing him
    off.copy(f.p).addScaledVector(dir, -size - 1.25).sub(P.p); off.y -= 1; mid.copy(f.p).addScaledVector(dir, -size * .95 - .55);
    // from a little behind his shoulder, so he is the big one, on the side the light falls on, and never through a wall
    const tall = cam.aspect < 1, want = (3.5 + size * .8) * (tall ? 1.7 : 1), s = V(-dir.z, 0, dir.x).normalize(), near = s.dot(U.uSun.value) < 0 ? -1 : 1; far = 0;
    for (const lift of [-.06, .5, 1]) for (const k of [near, -near]) for (const turn of big ? [.8, .95, .6, .4, 0] : [.5, .3, .75, 0, 1, -.4]) { if (far >= want * .85) break; a.copy(s).multiplyScalar(k).addScaledVector(dir, -Math.tan(turn)).setY(lift).normalize(); const free = Math.min(want, ray(mid, a, want + .6) - .6); if (free > far) { far = free; way.copy(a); } }
    far = Math.max(1.8, far); document.body.classList.add('fin'); Sound.play('hit'); return true;
  };
  F.stop = () => { F.on = false; done = foe = null; look.fin.value = 0; document.body.classList.remove('fin'); };
  // returns true while the world has to stand still
  F.tick = real => {
    if (!F.on) return false; const was = F.t; F.t += Math.min(real, .05); look.seed.value = Math.floor(F.t * 12);
    if (was < T.ink && F.t >= T.ink) word('SMASH!', a.copy(mid).addScaledVector(UP, far * .34).addScaledVector(dir, far * (big ? .5 : .2)), 1.05, '#ff3f7f', T.panel + .5);
    if (F.t < end) { look.fin.value = F.t < T.ink ? 1 : 2; return true; }
    look.fin.value = 0; if (!F.hit) { F.hit = true; const go = done; done = null; go(); } if (F.t > end + T.slow) document.body.classList.remove('fin'); if (F.t > end + T.slow + T.home) F.stop(); return false;
  };
  F.slow = () => F.on && F.hit && F.t < end + T.slow;
  F.held = () => F.on && F.t < end;
  F.shift = p => { if (F.on) p.addScaledVector(off, F.t < end ? 1 : Math.max(0, 1 - (F.t - end) / T.slow)); };    // the fist reaches it, whatever the distance was
  // the striking arm, straight at the enemy
  F.arm = () => { if (!F.held()) return; for (const [x, y] of [['R_Upperarm', 'R_Forearm'], ['R_Forearm', 'R_Hand']]) { const o = bones[x]; o.getWorldPosition(a); bones[y].getWorldPosition(b).sub(a).normalize(); Q.setFromUnitVectors(b, a.negate().add(foe.p).normalize()); o.parent.getWorldQuaternion(q2); o.quaternion.premultiply(q2).premultiply(Q).premultiply(q2.invert()); o.updateWorldMatrix(false, true); } };
  const q2 = new THREE.Quaternion();
  F.film = () => {
    if (!F.on) return; const k = Math.min(1, F.t / end), back = Math.max(0, F.t - end - T.slow) / T.home, e = back * back * (3 - 2 * back), bump = Math.exp(-F.t * 9) * .5 + (F.hit ? Math.exp(-(F.t - end) * 7) * .6 : 0);   // pushed along the blow, twice: when it lands and when it bursts
    at.copy(mid).addScaledVector(way, far * (1 - .10 * k)).addScaledVector(dir, bump); a.copy(mid).addScaledVector(dir, bump * .4); if (F.hit) a.lerp(b.copy(P.show).setY(P.show.y + 1), .75 * Math.min(1, (F.t - end) / .3)); M.lookAt(at, a, UP);   /* once it bursts, the eye stays with him */ Q.setFromRotationMatrix(M).multiply(q2.setFromAxisAngle(a.set(0, 0, 1), -.06)); cam.position.lerp(at, 1 - e); cam.quaternion.slerp(Q, 1 - e); const fov = 54 + (C.fov - 54) * e; cam.fov = fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); U.uCam.value.copy(cam.position);
    a.copy(foe ? foe.p : mid); if (F.held()) { a.addScaledVector(dir, -.5).project(cam); look.at.value.set(a.x * .5 + .5, a.y * .5 + .5); }
  };
  return F;
}
