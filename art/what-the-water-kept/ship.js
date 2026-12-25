// The Lamplighter: ninety metres of Meridian airship that puts the city out, block by block. Vesper can land on it, climb it, run it and drink it dry.
// It drifts round the towers without ever turning, so its hull is still made of the same upright boxes as the buildings.
import * as THREE from 'three';
import { mergeGeometries } from './vendor/BufferGeometryUtils.js';
import { U, SKY, propMaterial, depthMaterial } from './look.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), INK = [.15, .12, .36], DEEP = [.10, .08, .24], STEEL = [.42, .40, .66], SUN = [1, .78, .24], ROSE = [1, .28, .52];
export const S = { high: 126, wide: 84, long: 134, speed: 9, length: 88, tall: 16, half: 12, bite: 2.1, most: 24, drink: 2.1 };   // height, route, pace, and how fast it eats
const NOSE = [[-46, .34], [-38, .74], [-29, 1], [29, 1], [39, .82], [46, .5]], girth = z => { for (let i = 1; i < NOSE.length; i++) if (z <= NOSE[i][0]) { const [a, p] = NOSE[i - 1], [b, q] = NOSE[i]; return p + (q - p) * (z - a) / (b - a); } return NOSE.at(-1)[1]; };
export const CAGES = [[-16.5, 6, -20], [16.5, 6, -12], [-16.5, 6, 14], [16.5, 6, 22]].map(p => V(...p));

function hull() {
  const parts = [], add = (g, c, x = 0, y = 0, z = 0) => { if (g.index) g = g.toNonIndexed(); g.deleteAttribute('uv'); g.translate(x, y, z); g.computeVertexNormals(); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); parts.push(g); };
  const ring = [[-6, 0], [6, 0], [12, 5], [12, 14], [10.4, 16], [-10.4, 16], [-12, 14], [-12, 5]], loft = (stops, c, fat = 0) => {   // the deck stays flat while the belly tapers
    const p = [], at = ([z, s], i) => { const [x, y] = ring[i % 8]; return [x * s + Math.sign(x) * fat, 16 - (16 - y) * s + (y > 8 ? fat * .5 : -fat), z]; };
    for (let k = 0; k + 1 < stops.length; k++) for (let i = 0; i < 8; i++) p.push(...at(stops[k], i), ...at(stops[k + 1], i), ...at(stops[k], i + 1), ...at(stops[k], i + 1), ...at(stops[k + 1], i), ...at(stops[k + 1], i + 1));
    for (const [q, turn] of [[stops[0], 0], [stops.at(-1), 1]]) for (let i = 1; i < 7; i++) p.push(...at(q, 0), ...at(q, turn ? i + 1 : i), ...at(q, turn ? i : i + 1)); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p.slice(), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(p.length / 3 * 2), 2)); add(g, c); };
  loft(NOSE, INK); for (const z of [-29, -10, 9, 28]) loft([[z - .8, girth(z)], [z + .8, girth(z)]], SUN, .35); loft([[-46.6, .36], [-44.6, .44]], SUN, .3); loft([[44, .56], [46.6, .5]], SUN, .3);
  for (const k of [-1, 1]) {                                            // Meridian's eclipse, as tall as a house, on both sides
    const disc = (r, c, x, y, z) => add(new THREE.CylinderGeometry(r, r, .3, 28).rotateZ(Math.PI / 2), c, x * k, y, z); disc(4.6, SUN, 12.2, 9.2, -19.5); disc(3.9, DEEP, 12.4, 9.9, -18.4);
    add(new THREE.BoxGeometry(.5, 1, 60), SUN, 12.1 * k, 3.9, 0); add(new THREE.BoxGeometry(.5, .5, 58), STEEL, 10.8 * k, 16.4, 0);
    const fin = new THREE.BufferGeometry(); fin.setAttribute('position', new THREE.Float32BufferAttribute([0, 12, 30, 0, 12, 47, 11 * k, 30, 48, 0, 12, 47, 0, 12, 30, 11 * k, 30, 48, 0, 12.6, 30, 11 * k, 30, 48, 11 * k, 27, 50, 0, 12.6, 30, 11 * k, 27, 50, 11 * k, 30, 48], 3)); fin.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(24), 2)); add(fin, SUN);
  }
  for (const p of CAGES) { const k = Math.sign(p.x); add(new THREE.BoxGeometry(6, .8, 1.2), STEEL, k * 13.8, p.y + 4.4, p.z); add(new THREE.BoxGeometry(.7, 2.4, .7), STEEL, p.x, p.y + 3.2, p.z); add(new THREE.CylinderGeometry(.9, 1.5, 7, 7).rotateX(Math.PI / 2), DEEP, k * 13.6, p.y + 6, p.z + 1); add(new THREE.CylinderGeometry(2.1, 2.1, .4, 9).rotateX(Math.PI / 2), SUN, k * 13.6, p.y + 6, p.z + 4.8); }
  add(new THREE.BoxGeometry(10, 5, 12), DEEP, 0, 18.5, 31); add(new THREE.BoxGeometry(11, .8, 13), SUN, 0, 21.3, 31); add(new THREE.CylinderGeometry(.3, .6, 12, 6), STEEL, 0, 27, 33); add(new THREE.TorusGeometry(2.6, .4, 6, 18, Math.PI * 1.3).rotateZ(2.7), SUN, 0, 34, 33);
  for (const z of [-24, -4, 14]) { add(new THREE.BoxGeometry(4, 1.4, 5), DEEP, 0, 16.6, z); add(new THREE.BoxGeometry(4.6, .3, 5.6), STEEL, 0, 17.4, z); }
  add(new THREE.CylinderGeometry(5.4, 9.5, 6, 14, 1, true), DEEP, 0, -3, 0); add(new THREE.CylinderGeometry(5.2, 9.2, 5.8, 14, 1, true).scale(-1, 1, 1), ROSE, 0, -3, 0); add(new THREE.TorusGeometry(9.4, .6, 6, 24).rotateX(Math.PI / 2), SUN, 0, -6, 0);
  const rope = new THREE.CylinderGeometry(.16, .16, 78, 5); rope.rotateX(-Math.atan2(44, 64)); add(rope, STEEL, 0, -32, 66); return mergeGeometries(parts);
}

export function makeShip({ scene, W, fx, Sound }) {
  const c = V(0, S.high, 0), step = V(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), K = V(), a = V(), X = V(1, 0, 0), UP = V(0, 1, 0), geo = hull(), body = new THREE.InstancedMesh(geo, propMaterial(), 1), dark = new THREE.InstancedMesh(geo, depthMaterial(), 1); dark.instanceMatrix = body.instanceMatrix; body.material.side = THREE.DoubleSide;
  for (const m of [body, dark]) m.frustumCulled = false; scene.add(body); W.shadows.add(dark);
  const g = { ship: 1, parts: [], h: S.length, lit: S.length, on: 0, rest: 0, slow: S.drink, locked: true, x: 0, z: 0 }, box = (hw, y0, y1, z0, z1, x = 0) => { const b = { ship: 1, g, hw, r0: y0, r1: y1, rz0: z0, rz1: z1, w: hw * 2, d: z1 - z0, tall: y1 - y0 }; g.parts.push(b); return b; };
  box(12, 0, 16, -30, 30); box(8, 4, 16, -44, -30); box(9, 3, 16, 30, 45); box(5.4, 16, 21.7, 24.6, 37.4); for (const z of [-24, -4, 14]) box(2.3, 16, 17.5, z - 2.8, z + 2.8).soft = 1;
  const place = () => { for (const b of g.parts) { b.x = c.x; b.z = c.z + (b.rz0 + b.rz1) / 2; b.x0 = c.x - b.hw; b.x1 = c.x + b.hw; b.y0 = c.y + b.r0; b.y1 = b.h = c.y + b.r1; b.z0 = c.z + b.rz0; b.z1 = c.z + b.rz1; } };

  // ---- its lights: portholes in two rows and lamps down the deck, put out one by one from the bow
  const spots = []; for (let z = -42; z <= 43; z += 2.6) { const s = girth(z); for (const k of [-1, 1]) { spots.push([k * (12 * s + .16), 16 - 5.4 * s, z, .2, 1.7, 1.3]); if (Math.abs(z) < 30) spots.push([k * 12.16, 6.4, z + 1.3, .2, .8, .8]); spots.push([k * 9.2 * s, 16.12, z, .5, .18, 1.1]); } } spots.sort((p, q) => p[2] - q[2]);
  const pg = new THREE.BoxGeometry(1, 1, 1), tint = new THREE.InstancedBufferAttribute(new Float32Array(spots.length * 3), 3); pg.setAttribute('tint', tint); const ports = new THREE.InstancedMesh(pg, new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'attribute vec3 tint; varying vec3 c, w; void main(){ c = tint; vec4 p = instanceMatrix * vec4(position, 1.); w = p.xyz; gl_Position = projectionMatrix * viewMatrix * p; }', fragmentShader: SKY + 'varying vec3 c, w; void main(){ gl_FragColor = vec4(haze(c, w), .34 * dot(c, vec3(.4)) * step(.5, c.r)); }' }), spots.length); ports.frustumCulled = false; scene.add(ports);
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(7, 24, 126, 18, 1, true).translate(0, -69, 0), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(1, .30, .46, ''), transparent: true, opacity: .16, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending })); beam.frustumCulled = false; scene.add(beam);
  const bitsN = 54, scrap = new THREE.InstancedMesh((() => { const q = new THREE.BoxGeometry(1, 1, 1), n = q.attributes.position.count; q.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3).fill(1), 3)); for (let i = 0; i < n; i++) q.attributes.color.setXYZ(i, ...(i % 24 < 8 ? SUN : INK)); return q; })(), propMaterial(), bitsN), bits = Array.from({ length: bitsN }, () => ({ p: V(), v: V(), r: 0, s: V(), on: false })); scrap.frustumCulled = false; scene.add(scrap);

  const T = { c, g, on: false, falling: 0, eaten: [], turn: 0, bite: 0, step, rider: false }, zero = m => { for (let i = 0; i < m.count; i++) m.setMatrixAt(i, M.makeScale(0, 0, 0)); m.instanceMatrix.needsUpdate = true; };
  const unhook = () => { for (const l of [W.all, W.solids]) for (let i = l.length - 1; i >= 0; i--) if (l[i].ship) l.splice(i, 1); for (const s of W.loose) { s.off = 1e9; s.p.y = -500; } T.on = false; beam.visible = false; };
  function start(P) { let best = 1e9; for (let i = 0; i < 48; i++) { const t = i / 48 * Math.PI * 2, d = Math.abs(Math.hypot(Math.cos(t) * S.wide - P.p.x, Math.sin(t) * S.long - P.p.z) - 125); if (d < best) { best = d; T.turn = t; } } g.lit = g.h; g.on = 0; g.locked = true; T.bite = 1.2; T.falling = 0; T.on = true; T.rider = false; c.set(Math.cos(T.turn) * S.wide, S.high, Math.sin(T.turn) * S.long); place(); W.all.push(...g.parts); W.solids.push(...g.parts); W.loose.forEach(s => { s.off = 0; }); beam.visible = true; }
  // called before Vesper moves, so whoever stands on it, hangs off it, or has just jumped from it goes with it
  function move(dt, P) {
    if (!T.on) return; step.copy(c); const vx = -Math.sin(T.turn) * S.wide, vz = Math.cos(T.turn) * S.long; T.turn += S.speed * dt / Math.hypot(vx, vz); c.set(Math.cos(T.turn) * S.wide, S.high, Math.sin(T.turn) * S.long); step.subVectors(c, step); place(); if (!P) return;
    const hold = P.mode === 'ground' && P.roof?.ship || P.mode === 'wall' && P.wall?.ship || P.drain === g; if (hold) T.rider = true; else if (P.mode !== 'air' || Math.abs(P.p.x - c.x) > 26 || Math.abs(P.p.z - c.z) > 54 || P.p.y < c.y - 4 || P.p.y > c.y + 40) T.rider = false; if (T.rider) P.p.add(step);
  }
  function fall() { unhook(); T.falling = .001; T.next = 0; T.n = 0; T.broke = false; }
  function burst() {
    T.broke = true; Sound.play('boom'); Sound.play('burn'); fx.flash(.12); fx.shake(1); a.copy(c).setY(c.y + 9); for (const [r, t, col] of [[110, 1.5, [1, .88, .55]], [70, 1.1, [1, .25, .5]], [44, .8, [.35, .85, 1]]]) fx.ring(a, UP, r, col, t); fx.word('KRA-KOOOM!', a, 3.1, '#ff3f7f', 1.7);
    for (const z of [-34, -12, 12, 34]) fx.burst(a.set(c.x, c.y + 8, c.z + z), 60, 40, [1, .84, .42], 1.7); for (const q of bits) { q.on = true; q.p.set(c.x + (Math.random() - .5) * 22, c.y + Math.random() * 16, c.z + (Math.random() - .5) * 84); q.v.subVectors(q.p, c).setLength(16 + Math.random() * 30); q.v.y = Math.abs(q.v.y) * .7 + Math.random() * 16; q.s.set(1 + Math.random() * 4, .4 + Math.random() * 1.2, 1.5 + Math.random() * 6); q.r = Math.random() * 6; }
  }
  function stop() { unhook(); T.falling = 0; T.broke = false; for (const q of bits) q.on = false; for (const g of T.eaten) { g.g.lit = g.g.h; g.g.on = 0; g.g.rest = 0; W.set(g.g); } T.eaten.length = 0; }
  // It empties the very roofs you chase it across. So its catch can be taken back: hold LIGHT there and the windows come home, ready to launch you
  function pull(b) { const i = T.on ? T.eaten.findIndex(e => e.g === b) : -1; if (i < 0) return false; T.eaten.splice(i, 1); b.lit = b.h; b.rest = 0; b.on = 1; W.set(b); T.bite = Math.max(T.bite, S.bite); fx.bolt(V(c.x, c.y - 5, c.z), a.set(b.x, b.parts.at(-1).y1, b.z).clone(), { life: .5, w: .4, split: 1 }); fx.say('You pulled its light back out of the ship.', 2.4); return true; }
  const live = p => p.off < 1e8;
  function tick(dt, clock, P, street) {
    const shown = T.on || T.falling > 0 && !T.broke, sag = T.falling; if (T.falling > 0) T.falling += dt;
    if (shown) { Q.setFromAxisAngle(X, sag * sag * .035); M.compose(a.copy(c).setY(c.y - sag * sag * 1.6), Q, K.set(1, 1, 1)); body.setMatrixAt(0, M); const gone = 1 - g.lit / g.h, base = M.clone(), beat = Math.floor(clock * 12); spots.forEach((s, i) => { ports.setMatrixAt(i, M.makeScale(s[3], s[4], s[5]).setPosition(s[0], s[1], s[2]).premultiply(base)); const k = i / spots.length, lit = k >= gone && !sag; lit ? k < gone + .03 && gone > 0 && beat % 2 ? tint.setXYZ(i, 1, 1, .9) : tint.setXYZ(i, 1, .78, .34) : tint.setXYZ(i, .09, .07, .20); }); tint.needsUpdate = true; } else { body.setMatrixAt(0, M.makeScale(0, 0, 0)); for (let i = 0; i < spots.length; i++) ports.setMatrixAt(i, M); }
    body.instanceMatrix.needsUpdate = ports.instanceMatrix.needsUpdate = true;
    if (T.on) { beam.position.copy(c); beam.material.opacity = .12 + .05 * Math.sin(Math.floor(clock * 12) * 1.7); W.loose.forEach((s, i) => { if (live(s)) s.p.set(c.x + (i % 2 ? 3 : -3), c.y - 4 - i * 8.2, c.z + 47 + i * 5.6); });
      if (P.drain !== g && g.lit < g.h) g.lit = Math.min(g.h, g.lit + dt * 26); if (g.locked && dt > 0 && (T.bite -= dt) < 0 && T.eaten.length < S.most) { T.bite = S.bite; let best = null, d = 62; for (const q of W.groups) if (q !== W.tower && q !== P.drain && !q.owed && q.lit > q.h * .5 && !street.includes(q)) { const l = Math.hypot((q.x - c.x) * 1.5, q.z - c.z); if (l < d) { d = l; best = q; } } if (best) { best.rest = 1e9; best.on = 1; T.eaten.push({ g: best }); Sound.play('dark'); fx.bolt(a.set(best.x, best.parts.at(-1).y1, best.z).clone(), V(c.x, c.y - 5, c.z), { life: .6, w: .4, c: [1, .4, .55], split: 1 }); } } }
    for (const e of T.eaten) { const q = e.g; if (q.lit > 0 && q.on && q.rest > 1e8) { q.lit = Math.max(0, q.lit - dt * 48); if (q.lit <= 0) q.on = 0; W.set(q); if (T.on) for (let i = 0; i < 2; i++) { const b = q.parts[0]; fx.dot(b.x + (Math.random() - .5) * b.w, q.h + 1, b.z + (Math.random() - .5) * b.d, (c.x - b.x) * .5, 46 + Math.random() * 30, (c.z - b.z) * .5, 1.5, 1.7, [1, .68, .28]); } } }
    if (T.falling > 0 && !T.broke) { if (T.falling > T.next) { T.next += .2; T.n++; a.set(c.x + (Math.random() - .5) * 24, c.y + 3 + Math.random() * 14, c.z - 40 + T.n * 9.5); fx.burst(a, 26, 22, [1, .7, .3], 1.3); fx.ring(a, UP, 22, [1, .88, .55], .5); fx.shake(.4); Sound.play(T.n % 2 ? 'boom' : 'hit'); } if (T.falling > 1.7) burst(); }
    let i = 0; for (const q of bits) { if (q.on) { q.v.y -= 30 * dt; q.p.addScaledVector(q.v, dt); q.r += dt * 3; if (q.p.y < -4) q.on = false; M.compose(q.p, Q.setFromAxisAngle(K.set(.6, .5, .62), q.r), q.s); } else M.makeScale(0, 0, 0); scrap.setMatrixAt(i++, M); } scrap.instanceMatrix.needsUpdate = true;
  }
  unhook(); zero(body); zero(ports); zero(scrap); return Object.assign(T, { start, move, tick, fall, stop, pull, deck: () => a.copy(c).setY(c.y + 16).clone() });
}
