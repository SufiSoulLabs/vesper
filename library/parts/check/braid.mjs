// Does braid.js keep its promises on a body that is not Noor's? Sixty bodies of other sizes, whose head bones point other ways, run, turn, leap and dive at 60, 30 and 15 pictures a second. No browser: node library/parts/check/braid.mjs   (seconds)
import { registerHooks } from 'node:module';
registerHooks({ resolve: (n, c, next) => n === 'three' ? next(new URL('../../../skyline/vendor/three.module.min.js', import.meta.url).href, c) : next(n, c) });
const THREE = await import('three'), { Braid } = await import('../braid.js'), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
let seed = 7; const R = (a = 0, b = 1) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * seed / 2147483647; }, r = { pictures: 0, 'not a number': 0, 'through the back': 0, 'through the head': 0, 'standing over the head': 0, 'longer than it is': 0, 'jumped': 0 };
for (let n = 0; n < 60; n++) {
  const size = R(.55, 1.4), dt = [1 / 60, 1 / 30, 1 / 15][n % 3], body = new THREE.Group(), Hip = new THREE.Bone(), Neck = new THREE.Bone(), Head = new THREE.Bone(), twist = new THREE.Quaternion().setFromEuler(new THREE.Euler(R(-3, 3), R(-3, 3), R(-3, 3))), un = twist.clone().invert();
  body.scale.setScalar(size); body.add(Hip); Hip.position.y = .95; Hip.add(Neck); Neck.position.y = R(.46, .56); Neck.add(Head); Head.position.y = .09; Head.quaternion.copy(twist);   // she looks along x; the head bone itself may point anywhere
  const b = new Braid(new THREE.Scene(), { Hip, Neck, Head }, { long: R(.4, .8), axes: { back: V(-1, 0, 0).applyQuaternion(un), up: V(0, 1, 0).applyQuaternion(un) } }), v = V(), want = V(), was = []; let yaw = 0, to = 0, lean = 0, bend = 0;
  for (let i = 0; i < 12 / dt; i++) {
    if (R() < dt) { want.set(R(-1, 1), 0, R(-1, 1)).multiplyScalar(R(0, 22)); to = R(-3, 3); bend = R() < .3 ? R(.6, 1.5) : R(-.1, .3); if (R() < .3) v.y = R(4, 14); }
    v.x += (want.x - v.x) * Math.min(1, 6 * dt); v.z += (want.z - v.z) * Math.min(1, 6 * dt); v.y = Math.max(-12, v.y - 14 * dt); if (body.position.y <= 0 && v.y < 0) v.y = 0; yaw += (to - yaw) * Math.min(1, 8 * dt); lean += (bend - lean) * Math.min(1, 8 * dt);
    body.position.addScaledVector(v, dt); body.position.y = Math.max(0, body.position.y); body.rotation.set(0, yaw, -lean, 'YXZ'); body.updateMatrixWorld(true); b.tick(dt, v); if (i * dt < .5) continue; r.pictures++;
    const hip = V().setFromMatrixPosition(Hip.matrixWorld), neck = V().setFromMatrixPosition(Neck.matrixWorld).sub(hip), up = V(0, 1, 0).applyQuaternion(body.quaternion), skull = V().setFromMatrixPosition(Head.matrixWorld).sub(hip).addScaledVector(up, .09 * size); let long = 0, bad = new Set();
    b.p.forEach((p, k) => { if (!isFinite(p.x + p.y + p.z)) bad.add('not a number'); if (k) long += p.distanceTo(b.p[k - 1]); if (k > 1) { const t = p.dot(neck) / neck.lengthSq(); if (t > 0 && t < .9 && p.clone().addScaledVector(neck, -t).length() < b.keep * size * .72) bad.add('through the back'); if (p.distanceTo(skull) < .085 * size) bad.add('through the head'); if (p.y > skull.y + .17 * size) bad.add('standing over the head'); } if (was[k] && p.distanceTo(was[k]) > .9 * size * Math.max(1, dt * 30)) bad.add('jumped'); was[k] = p.clone(); });
    if (long > b.long * 1.15) bad.add('longer than it is'); for (const x of bad) r[x]++;
  }
}
const { pictures, ...bad } = r, worst = Math.max(...Object.values(bad)) / pictures; console.log(pictures, 'pictures;', Object.entries(bad).map(([k, x]) => `${k} ${(100 * x / pictures).toFixed(1)}%`).join(', ')); console.log(worst < .01 && !bad['not a number'] ? 'ok' : 'NOT OK'); process.exitCode = worst < .01 && !bad['not a number'] ? 0 : 1;
