// People on the pavements. One drawing call for all of them: the graphics chip swings the arms and legs (the idea is from three-vat, MIT; no code copied).
// Each has a route round the blocks, waits for the traffic lights, and notices when somebody in a red cape comes past.
import * as THREE from 'three';
import { mergeGeometries } from './vendor/BufferGeometryUtils.js';
import { thingMaterial } from './look.js';
import { WHO } from './people.js';
import { CYCLE, feetLight, lightMaterial } from './street.js';
const INK = 0, SKIN = 1, HAIR = 2, COAT = 3, LEGS = 4, SCARF = 5, GLOW = 6, CALF = 7;                                                   // which of a person's own colours
const BODY = 0, LEFT = 1, RIGHT = 2, ARM_L = 3, HEAD = 4, BUN = 5, CAP = 6, LONG = 7, PUFFS = 8, SKIRT = 9, BAG = 10, LANTERN = 11, ARM_R = 12;   // which limb it moves with; 5 to 11 only if they own one
const CUT = { bun: BUN, cap: CAP, long: LONG, puffs: PUFFS }, SIDE = 19.6, KEEP = .29, OPEN = 19.15;

function body() {
  const parts = [], add = (g, dye, limb, x = 0, y = 0, z = 0) => { g = g.index ? g.toNonIndexed() : g; g.translate(x, y, z); g.deleteAttribute('uv'); const n = g.attributes.position.count, t = new Float32Array(n * 2); for (let i = 0; i < n; i++) t.set([dye, limb], i * 2); g.setAttribute('tag', new THREE.BufferAttribute(t, 2)); parts.push(g); };
  const ball = (r, x = 1, y = 1, z = 1, n = 7) => new THREE.SphereGeometry(r, n, n > 5 ? 5 : 3).scale(x, y, z), tube = (a, b, h, n = 5) => new THREE.CylinderGeometry(a, b, h, n, 1, true), box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
  for (const [s, l] of [[-1, LEFT], [1, RIGHT]]) { add(tube(.085, .068, .42), CALF, l, s * .105, .66); add(tube(.068, .052, .42), CALF, l, s * .105, .28); add(box(.12, .09, .26), INK, l, s * .105, .05, .05); }
  add(tube(.17, .29, .52, 8).scale(1, 1, .74), LEGS, SKIRT, 0, .66); add(tube(.205, .265, .46, 8).scale(1, 1, .72), COAT, BODY, 0, .95); add(tube(.135, .225, .26, 8).scale(1, 1, .72), COAT, BODY, 0, 1.30); add(box(.028, .58, .02), INK, BODY, 0, 1.0, .185); add(tube(.12, .15, .10, 8), SCARF, BODY, 0, 1.44); add(box(.09, .28, .045), SCARF, BODY, .08, 1.29, .165);
  for (const [s, l] of [[-1, ARM_L], [1, ARM_R]]) { add(tube(.066, .052, .50), COAT, l, s * .245, 1.12); add(ball(.056, 1, 1, 1, 5), SKIN, l, s * .245, .84); }
  add(ball(.148, .92, 1.12, .98), SKIN, HEAD, 0, 1.655); add(ball(.160, .97, .98, .99), HAIR, HEAD, 0, 1.712, -.040); for (const s of [-1, 1]) add(box(.028, .042, .02), INK, HEAD, s * .052, 1.672, .136); add(box(.062, .014, .02), INK, HEAD, 0, 1.572, .130);
  add(ball(.088, 1, 1, 1, 5), HAIR, BUN, 0, 1.875, -.06); add(new THREE.CylinderGeometry(.158, .168, .11, 8), SCARF, CAP, 0, 1.79, -.02); add(box(.21, .026, .15), SCARF, CAP, 0, 1.752, .17); add(ball(.15, 1.05, 1.7, .62), HAIR, LONG, 0, 1.54, -.105); for (const s of [-1, 1]) add(ball(.098, 1, 1, 1, 5), HAIR, PUFFS, s * .165, 1.80, -.03);
  add(box(.13, .26, .32), SCARF, BAG, -.30, .86); add(box(.02, .62, .05).rotateZ(-.42), INK, BAG, -.13, 1.18, .165); add(tube(.02, .02, .16, 4), INK, LANTERN, -.245, .74); add(ball(.11, 1, 1.2, 1, 6), GLOW, LANTERN, -.245, .60); return mergeGeometries(parts);
}
const VERTEX = `attribute vec2 tag; attribute vec3 iSkin, iHair, iCoat, iLegs, iScarf; attribute vec4 iAct; attribute float iKit; varying vec3 c, n, w;
void bend(inout vec3 p, inout vec3 q, float y, float a){ float s = sin(a), k = cos(a); p.y -= y; p = vec3(p.x, p.y * k + p.z * s, p.z * k - p.y * s); p.y += y; q = vec3(q.x, q.y * k + q.z * s, q.z * k - q.y * s); }
bool is(float a){ return abs(tag.y - a) < .5; } float has(float a){ return mod(floor(iKit / exp2(a - 5.)), 2.); }
void main(){ vec3 p = position, q = normal; float d = tag.x, go = iAct.y;
  c = d < .5 ? vec3(.10, .08, .20) : d < 1.5 ? iSkin : d < 2.5 ? iHair : d < 3.5 ? iCoat : d < 4.5 ? iLegs : d < 5.5 ? iScarf : d < 6.5 ? vec3(3., 2.78, 2.42) : has(9.) > .5 ? iSkin : iLegs;
  if (tag.y > 4.5 && tag.y < 11.5 && has(tag.y) < .5) p = vec3(0.);
  if (is(1.) || is(2.)) { float t = iAct.x + (is(2.) ? 3.1416 : 0.); if (position.y < .47) bend(p, q, .47, -max(0., cos(t)) * go * 1.05); bend(p, q, .86, sin(t) * go * .56); }
  if (is(3.) || is(11.)) bend(p, q, 1.34, has(11.) > .5 ? .75 : iAct.z > 1.2 && iAct.z < 1.9 ? iAct.z : -sin(iAct.x) * go * .5 * -1.);
  if (is(12.)) { bend(p, q, 1.34, iAct.z > .02 ? iAct.z : -sin(iAct.x) * go * .5); }
  if (tag.y > 3.5 && tag.y < 8.5) bend(p, q, 1.47, -iAct.w);
  p.y += abs(cos(iAct.x)) * .045 * go; vec4 a = instanceMatrix * vec4(p, 1.); w = a.xyz; n = normalize(mat3(instanceMatrix) * q); gl_Position = projectionMatrix * viewMatrix * a; }`;

export function makeWalkers({ scene, place, solids, pitch, half, few }) {
  const dark = place.kind === 'blackout', COUNT = Math.round((few ? 70 : 150) * (dark ? .6 : 1)), geometry = body(), mat = thingMaterial(); mat.vertexColors = false; mat.vertexShader = VERTEX; mat.fragmentShader = mat.fragmentShader.replace('aside(w);', '');
  const inst = (name, n) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(COUNT * n), n); geometry.setAttribute(name, a); return a; }, own = { skin: inst('iSkin', 3), hair: inst('iHair', 3), coat: inst('iCoat', 3), legs: inst('iLegs', 3), scarf: inst('iScarf', 3) }, act = inst('iAct', 4), kit = inst('iKit', 1);
  const mesh = new THREE.InstancedMesh(geometry, mat, COUNT), feet = new THREE.InstancedMesh(feetLight(dark), lightMaterial(), COUNT); feet.instanceMatrix = mesh.instanceMatrix; mesh.frustumCulled = feet.frustumCulled = false; feet.renderOrder = 7; scene.add(mesh, feet);
  let seed = place.hash(950) % 2147483646 + 1; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647, one = l => l[Math.floor(rnd() * l.length)], M = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), S = new THREE.Vector3(), A = new THREE.Vector3();
  const reach = {}, key = (i, j) => i + ',' + j; for (const b of solids) if (b.y0 < 2.2) { const i = Math.round(b.x / pitch), j = Math.round(b.z / pitch), k = key(i, j); reach[k] = Math.max(reach[k] || 0, b.x1 - i * pitch, i * pitch - b.x0, b.z1 - j * pitch, j * pitch - b.z0); }
  const open = (i, j) => Math.max(Math.abs(i), Math.abs(j)) <= half && (reach[key(i, j)] ?? 99) <= OPEN, X = [-1, 1, 1, -1], Z = [-1, -1, 1, 1], corner = (q, o) => o.set(q.i * pitch + X[q.c] * SIDE, 0, q.j * pitch + Z[q.c] * SIDE);
  const all = Array.from({ length: COUNT }, (_, n) => ({ n, p: new THREE.Vector3(0, -99, 0), from: { i: 0, j: 0, c: 0 }, to: { i: 0, j: 0, c: 0 }, u: 0, turn: 1, yaw: 0, phase: rnd() * 6, go: 0, up: 0, tilt: 0, see: 0, rest: 0, scare: 0, off: new THREE.Vector3(), size: 1, pace: 1.3, nosy: rnd() }));

  function dress(w) { const k = one(WHO), child = k.tall < .8; for (const c in own) own[c].setXYZ(w.n, ...(c === 'skin' ? k[c] : one(WHO)[c])); const cut = CUT[child ? 'puffs' : one(['bun', 'crop', 'crop', 'long', 'cap', 'puffs', 'crop'])]; let bits = cut ? 1 << cut - 5 : 0; if (rnd() < .38) bits |= 1 << SKIRT - 5; if (!child && rnd() > .55) bits |= 1 << BAG - 5; if (dark) bits |= 1 << LANTERN - 5; kit.setX(w.n, bits); for (const c in own) own[c].needsUpdate = true; kit.needsUpdate = true; w.size = k.tall * (.96 + rnd() * .1); w.pace = (child ? 1.5 : 1.15) + rnd() * .5; }
  function plan(w) {                                                      // round the corner, or over the road
    const q = w.to; w.from = q; w.cross = ''; w.slot = 0; if (rnd() < .42) { const x = rnd() > .5, i = q.i + (x ? X[q.c] : 0), j = q.j + (x ? 0 : Z[q.c]); if (open(i, j)) { w.cross = x ? 'x' : 'z'; w.turn = rnd() > .5 ? 1 : -1; w.to = { i, j, c: x ? [1, 0, 3, 2][q.c] : [3, 2, 1, 0][q.c] }; } }
    if (!w.cross) w.to = { i: q.i, j: q.j, c: (q.c + w.turn + 4) % 4 }; w.u = 0; w.ready = false;
  }
  const ahead = new THREE.Vector3(); let rush = false, hurry = 0;
  function place1(w, eye, first) { for (let t = 0; t < 30; t++) { const i = Math.round(eye.x / pitch + (rnd() - .5) * 3), j = Math.round(eye.z / pitch + (rnd() - .5) * 3); if (!open(i, j)) continue; w.turn = rnd() > .5 ? 1 : -1; w.to = { i, j, c: Math.floor(rnd() * 4) }; w.from = w.to; w.to = { i, j, c: (w.from.c + w.turn + 4) % 4 }; w.cross = ''; w.ready = true; w.u = rnd() * SIDE * 2; at(w, w.p); const ax = w.p.x - eye.x, az = w.p.z - eye.z, far = Math.hypot(ax, az); if (far > 88 || !first && far < 74 && (far < 22 || !rush && far < 46 && ax * ahead.x + az * ahead.z > -.1 * far)) continue;   /* nobody appears in front of you */ w.off.set(0, 0, 0); w.see = w.rest = w.scare = 0; w.yaw = w.way; dress(w); return true; } w.p.y = -99; return false; }
  const F = new THREE.Vector3(), T = new THREE.Vector3(); function at(w, o) { corner(w.from, F); corner(w.to, T).sub(F); w.long = T.length(); T.divideScalar(w.long); w.way = Math.atan2(T.x, T.z); return o.copy(F).addScaledVector(T, w.u).add(A.set(-T.z * KEEP, 0, T.x * KEEP)); }
  const may = (w, clock) => { const h = CYCLE.go + CYCLE.amber + CYCLE.clear, k = clock % (h * 2) - (w.cross === 'x' ? 0 : h); return k > .4 && k < 4.6; };

  let begun = false, mood = '', beat = -1; const want = new THREE.Vector3(), last = new THREE.Vector3(1e6, 0, 0);
  function stir(p, r) { for (const w of all) { const d = Math.hypot(w.p.x - p.x, w.p.z - p.z); if (d < r && Math.abs(p.y - w.p.y) < 9) w.scare = 1.1 + rnd() * .6; } }
  function cheer(p, r) { for (const w of all) if (Math.hypot(w.p.x - p.x, w.p.z - p.z) < r) { w.see = 4 + rnd() * 2; w.rest = w.see + 6; w.nosy = Math.max(w.nosy, .6); } }
  function tick(dt, time, clock, eye, P, siren) {
    hurry = P.v.length() > 24 || P.p.y > 20 || last.distanceTo(P.p) > 30 ? .5 : hurry - dt; rush = hurry > 0; last.copy(P.p); ahead.set(P.p.x - eye.x, 0, P.p.z - eye.z).normalize(); if (!begun) { begun = true; for (const w of all) place1(w, eye, true); } const draw = Math.floor(time * 12) !== beat; beat = Math.floor(time * 12); const fast = P.v.length(), cx = P.p.x - eye.x, cy = P.p.y - eye.y, cz = P.p.z - eye.z, cc = cx * cx + cy * cy + cz * cz || 1;
    const lanes = new Map(), kerb = new Map(); for (const w of all) if (w.p.y > -9) { const k = w.lane = (((w.from.i + 50) * 101 + w.from.j + 50) * 4 + w.from.c) * 16 + w.to.c * 4 + (w.cross === 'x' ? 1 : w.cross ? 2 : 0), l = lanes.get(k); l ? l.push(w) : lanes.set(k, [w]); if (w.cross && !w.ready) { const c = k >> 4; w.slot = kerb.get(c) || 0; kerb.set(c, w.slot + 1); } }
    for (const w of all) {
      if (w.p.y < -9 || Math.hypot(w.p.x - eye.x, w.p.z - eye.z) > 92) place1(w, eye); if (w.p.y < -9) { mesh.setMatrixAt(w.n, M.makeScale(0, 0, 0)); continue; }
      const dx = P.p.x - w.p.x, dz = P.p.z - w.p.z, d = Math.hypot(dx, dz) || .01, high = P.p.y - w.p.y, near = d < 8 && high < 4; w.see = Math.max(0, w.see - dt); w.rest = Math.max(0, w.rest - dt); w.scare = Math.max(0, w.scare - dt);
      if (near && fast > 15 && d < 5 && !w.scare) w.scare = .9; if (!w.see && !w.rest && !w.cross) { if (near && w.nosy > .25) { w.see = 2.2 + w.nosy * 2; w.rest = w.see + 9; } else if (high > 5 && high < 70 && d < 46 && fast > 9 && w.nosy > .5) { w.see = 1.4 + w.nosy; w.rest = w.see + 7; } }
      // how fast they want to go: stop to look, stop at the kerb, hurry over the road
      const sour = mood === 'keep', stop = w.see > 0 && !(sour && near); let v = w.pace * (sour ? 1.2 : 1) * (w.cross && w.ready ? 1.35 : 1); const mine = w.cross ? w.long : w.long; if (w.cross && !w.ready) { if (may(w, clock) && !(siren && siren.on && siren.far < 70 && Math.hypot(w.p.x - siren.x, w.p.z - siren.z) < 18)) w.ready = true; else v = 0; } if (stop && !(w.cross && w.ready)) v = 0; if (w.scare > 0) v *= w.cross ? 1.4 : .3;
      if (siren && siren.on) { const l = Math.hypot(w.p.x - siren.p.x, w.p.z - siren.p.z); if (w.cross && w.ready && l < 40) { const m = w.u - w.long / 2; if (m < -2.8) v = 0; else if (m < 5) { v = m < -.1 ? -7 : 8; w.scare = Math.max(w.scare, .4); } } else if (l < 9 && !w.scare) w.scare = .8; }   // nobody argues with a truck: wait, step back, or jump clear
      for (const o of lanes.get(w.lane) || []) if (o !== w && !(w.cross && !w.ready)) { const g = o.u - w.u; if ((g > 0 || g === 0 && o.n > w.n) && g < .95) v = Math.min(v, g < .7 ? 0 : o.pace * .8); }   // keep a step behind whoever is in front
      w.u += v * dt; if (w.u >= mine) { const over = w.u - mine; plan(w); w.u = w.cross ? 0 : over; }
      at(w, want); if (w.cross && !w.ready) { const s = w.slot * .62 + .1; w.cross === 'x' ? want.z -= Z[w.from.c] * s : want.x -= X[w.from.c] * s; }   // a queue along the kerb, not a heap
      if (d < 1.15 && high < 2.2) w.off.add(A.set(-dx / d, 0, -dz / d).multiplyScalar(dt * 5)); else if (w.scare > 0 && d < 9) w.off.add(A.set(-dx / d, 0, -dz / d).multiplyScalar(dt * 1.6)); else w.off.multiplyScalar(Math.max(0, 1 - dt * 1.4)); if (w.off.length() > .8) w.off.setLength(.8); want.add(w.off); const bx = w.from.i * pitch, bz = w.from.j * pitch; if (!w.cross && Math.max(Math.abs(want.x - bx), Math.abs(want.z - bz)) < 19.28) { if (Math.abs(want.x - bx) > Math.abs(want.z - bz)) want.x = bx + Math.sign(want.x - bx) * 19.28; else want.z = bz + Math.sign(want.z - bz) * 19.28; }   // never into a wall
      const ox = w.p.x, oz = w.p.z; w.p.lerp(want, Math.min(1, dt * 7)); const real = Math.min(2.6, Math.hypot(w.p.x - ox, w.p.z - oz) / Math.max(dt, .001));
      const looks = (stop || w.scare > 0) && !(sour && !w.scare), to = looks ? Math.atan2(dx, dz) : w.way; w.yaw += ((to - w.yaw + Math.PI * 7) % (Math.PI * 2) - Math.PI) * Math.min(1, dt * 7);
      w.phase += real * dt * 4.1 / w.size; w.go += (Math.min(1, real / 1.2) - w.go) * Math.min(1, dt * 9); const lift = w.scare > 0 ? 1.55 : looks && !sour && w.nosy > .45 ? (high > 5 ? 2.0 : 2.55 + Math.sin(time * 9 + w.n) * .28) : 0; w.up += (lift - w.up) * Math.min(1, dt * 9); const tilt = looks ? Math.min(.85, Math.max(-.1, Math.atan2(high, d))) : 0; w.tilt += (tilt - w.tilt) * Math.min(1, dt * 7);
      if (draw) act.setXYZW(w.n, w.phase, w.go, w.up, w.tilt);
      const ex = w.p.x - eye.x, ey = 1 - eye.y, ez = w.p.z - eye.z, t = Math.min(1, Math.max(0, (ex * cx + ey * cy + ez * cz) / cc)), gap = Math.hypot(ex - cx * t, (ey - cy * t) * .6, ez - cz * t), size = t < .97 && gap < .75 ? 0 : w.size;   // nobody stands between him and the camera
      mesh.setMatrixAt(w.n, M.compose(w.p, Q.setFromAxisAngle(UP, w.yaw), S.setScalar(size)));
    } mesh.instanceMatrix.needsUpdate = true; if (draw) act.needsUpdate = true;
  }
  return { tick, stir, cheer, all, faces: geometry.attributes.position.count / 3, feel(k) { mood = k; }, open };
}
