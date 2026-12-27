// A scene inside the game: one table of shots, words under it, any key skips, and it always ends inside play.
//   const film = makeFilm({ cam, say: text => ..., free: (from, to) => metres of clear view between two points });
//   film.play([{ secs: 5, eye: [from, to], look: [from, to], lens: [40, 36], say: 'One line', start() {}, every(k, dt) {} }, ...], () => done);   // from and to: a point, or a function that gives one. to may be left out
//   every picture while film.on:  film.tick(dt)    film.skip() runs every start() that is left, and every(1), so the world ends up as if it had been watched
// One idea in each shot, a chosen place for the camera, no shot over six seconds without something that changes. under: how high the ground is at x, z, so the camera is never below it.
import * as THREE from 'three';
const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), get = p => typeof p === 'function' ? p() : p, soft = k => k * k * (3 - 2 * k);
export function makeFilm({ cam, say = () => {}, under = () => -1e9 }) {
  let list = [], i = -1, t = 0, end = null; const look = new THREE.Vector3();
  const next = () => { if (i >= 0) list[i].every?.(1, 0); i++; t = 0; if (i >= list.length) { const e = end; list = []; i = -1; end = null; say(''); e?.(); return; } if (list[i].say !== undefined) say(list[i].say); list[i].start?.(); };
  const film = { get on() { return i >= 0; }, get shot() { return i; }, look,
    play(shots, done) { list = shots; end = done; i = -1; next(); }, skip() { while (i >= 0) next(); }, next,
    tick(dt) { if (i < 0) return; const s = list[i]; t += dt; const k = Math.min(1, t / s.secs), e = s.even ? k : soft(k); s.every?.(k, dt); if (i < 0 || list[i] !== s) return;
      a.copy(get(s.eye[0])); if (s.eye[1]) a.lerp(b.copy(get(s.eye[1])), e); look.copy(get(s.look[0])); if (s.look[1]) look.lerp(c.copy(get(s.look[1])), e); a.y = Math.max(a.y, under(a.x, a.z) + .4); cam.position.copy(a); const L = s.lens || [42], fov = L[0] + ((L[1] ?? L[0]) - L[0]) * e, wide = cam.aspect < 1 ? 1.35 : 1; if (cam.fov !== fov * wide) { cam.fov = fov * wide; cam.updateProjectionMatrix(); } cam.lookAt(look); if (t >= s.secs) next(); } };
  return film;
}
// The camera for two people who touch or talk (library/parts/person.js): square on to the line between their heads, so neither back hides a face. side: 1 or -1, whichever shows their faces: look at both once
export function between(p, q, far = 2.8, side = 1, up = .1) { const m = p.head(new THREE.Vector3()), n = q.head(new THREE.Vector3()), d = n.clone().sub(m).setY(0).normalize(); return m.add(n).multiplyScalar(.5).add(new THREE.Vector3(-d.z * side * far, up, d.x * side * far)); }
