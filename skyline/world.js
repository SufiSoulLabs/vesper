// The district: buildings you can climb, dash along and drain, cables to ride, sparks to catch, and what makes it a place.
import * as THREE from 'three';
import { PROPS } from './props.js';
import { townMaterial, streetMaterial, propMaterial, depthMaterial, makeSky } from './look.js';
export const PITCH = 52, HALF = 7, NEAR = 4, FAR = 12, EDGE = PITCH * (HALF + .5);   // solid blocks, blocks with street things, and scenery beyond; streets 12 wide
const LOT = PITCH / 2 - 7; let seed = 7; const R = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, between = (a, b) => a + R() * (b - a);
export function makeWorld(scene) {
  scene.add(makeSky()); const solids = [], rails = [], extras = [], trims = [], groups = [];
  const group = () => { const g = { parts: [], h: 0, lit: 0, on: 0, rest: 0 }; groups.push(g); return g; };
  const part = (g, x, z, w, d, y, h, hue, s) => { const b = { x, z, w, d, y0: y, h: y + h, y1: y + h, tall: h, hue, seed: s, g, x0: x - w / 2, x1: x + w / 2, z0: z - d / 2, z1: z + d / 2 }; solids.push(b); g.parts.push(b); g.h = g.lit = Math.max(g.h, y + h); return b; };
  const trim = (x, y, z, w, h, d, kind, s = 0) => trims.push([x, y, z, w, h, d, kind, s]);
  const ledge = (b, y, out = .35, h = .8) => trim(b.x, y, b.z, b.w + out * 2, h, b.d + out * 2, 2, b.hue);
  const block = (x, z, w, d, h, hue, fancy) => {                       // one building: maybe stepped, with ledges, a roof with things on it, sometimes a fire escape
    const g = group(), s = R(), steps = h > 52 && Math.min(w, d) > 20 ? (h > 80 ? 3 : 2) : 1; let y = 0, b; g.x = x; g.z = z;
    for (let i = 0; i < steps; i++) { const last = i === steps - 1, t = last ? h - y : h * (steps === 3 ? [.5, .28][i] : .62); b = part(g, x, z, w, d, y, t, hue, s); if (fancy) { ledge(b, y + t - 1.5); if (t > 26) ledge(b, y + 8.6, .25, .5); } y += t; w -= Math.min(9, w * .26); d -= Math.min(9, d * .26); }
    if (!fancy) return g; const hw = b.w / 2, hd = b.d / 2, sx = R() > .5 ? 1 : -1, sz = R() > .5 ? 1 : -1;
    if (hw > 6 && hd > 6) { const rx = x + sx * (hw - 4), rz = z + sz * (hd - 3.4); trim(rx, y, rz, 5, 3.2, 4, 2, hue); trim(rx, y + 3.2, rz, 5.6, .35, 4.6, 6); extras.push({ x: rx, z: rz, x0: rx - 2.6, x1: rx + 2.6, z0: rz - 2.1, z1: rz + 2.1, y0: y, y1: y + 3.55, soft: 1 }); }
    if (h > 58) { const th = between(12, 26); trim(x, y, z, 1.6, th * .5, 1.6, 4); trim(x, y + th * .5, z, .6, th * .5, .6, 4); trim(x, y + th, z, 1.1, 1.1, 1.1, 5); }
    if (R() > .55 && hw > 5) trim(x - sx * (hw - 2.6), y, z, 2.2, 1.3, 2.2, 4);
    const p = g.parts[0]; if (R() > .56) { const side = R() > .5 ? 1 : -1, ex = p.x + side * between(0, p.w * .22), wz = p.z + (R() > .5 ? 1 : -1) * (p.d / 2 + .75), top = Math.min(p.tall - 5, 44); for (let f = 4.6, k = 0; f < top; f += 3.7, k++) { trim(ex, f, wz, 5.2, .16, 1.5, 4); trim(ex, f + 1, wz + Math.sign(wz - p.z) * .7, 5.2, .1, .1, 4); trim(ex - 2.5, f, wz + Math.sign(wz - p.z) * .7, .1, 1.05, .1, 4); trim(ex + 2.5, f, wz + Math.sign(wz - p.z) * .7, .1, 1.05, .1, 4); } }
    if (R() > .4) { const q = R() > .5; for (let k = -1; k <= 1; k++) q ? trim(p.x + k * p.w * .28, 3.1, p.z + p.d / 2 + .9, p.w * .2, .5, 1.9, 6) : trim(p.x + p.w / 2 + .9, 3.1, p.z + k * p.d * .28, 1.9, .5, p.d * .2, 6); }
    return g;
  };
  const tone = (i, j) => { const k = R(); if (k > .8) return R(); return i < -1 ? (j < 0 ? .3 : .7) : i > 1 ? (j < 0 ? .5 : .1) : j > 1 ? .9 : j < -2 ? .3 : k > .4 ? .1 : .7; };   // each district leans to one colour
  let home, tower;
  for (let i = -HALF; i <= HALF; i++) for (let j = -HALF; j <= HALF; j++) {
    const x = i * PITCH, z = j * PITCH, far = Math.hypot(i, j + 1), fancy = Math.max(Math.abs(i), Math.abs(j)) <= NEAR + 1;
    if (i === 0 && j === -1) {                                          // the Meridian: the one you see from everywhere
      tower = group(); tower.x = x; tower.z = z; const s = .37; [[36, 0, 72], [28, 72, 52], [20, 124, 34], [12, 158, 16]].forEach(([w, y, h]) => { const b = part(tower, x, z, w, w, y, h, .5, s); ledge(b, y + h - 1.6, .5, 1); for (const a of [-1, 1]) for (const c of [-1, 1]) trim(x + a * (w / 2), y, z + c * (w / 2), 1.7, h + 3.4, 1.7, 2, .5); });
      trim(x, 174, z, 3.4, 9, 3.4, 4); trim(x, 183, z, 4.6, 1, 4.6, 5); trim(x, 184, z, 2.2, 14, 2.2, 4); trim(x, 198, z, .8, 18, .8, 4); trim(x, 216, z, 1.8, 1.8, 1.8, 5); extras.push({ x, z, x0: x - 1.7, x1: x + 1.7, z0: z - 1.7, z1: z + 1.7, y0: 174, y1: 198, soft: 1 }); continue; }
    if (i === 0 && j === 2) { home = block(x, z, 36, 34, 41, .9, true); continue; }
    const open = i === 0 && (j === 0 || j === 1), tall = open ? (j ? 34 : 27) : between(20, 46) + Math.max(0, 3.8 - far) * between(5, 21) + (R() > .84 ? 38 : 0), k = open ? 0 : R(), hue = tone(i, j);
    if (k < .34) block(x, z, between(30, LOT * 2), between(30, LOT * 2), tall, hue, fancy);
    else if (k < .7) { const s = between(14, 21); block(x - LOT + s / 2, z, s, between(28, LOT * 2), tall, hue, fancy); block(x + LOT - (33 - s) / 2, z, 33 - s, between(26, LOT * 2), tall * between(.5, .82), tone(i, j), fancy); }
    else { const s = between(14, 21); block(x, z - LOT + s / 2, between(28, LOT * 2), s, tall * between(.6, .9), hue, fancy); block(x, z + LOT - (33 - s) / 2, between(28, LOT * 2), 33 - s, tall, tone(i, j), fancy); }
  }
  const real = solids.length, live = groups.slice();
  for (let i = -FAR; i <= FAR; i++) for (let j = -FAR; j <= FAR; j++) if (Math.max(Math.abs(i), Math.abs(j)) > HALF) block(i * PITCH, j * PITCH, between(24, 38), between(24, 38), between(18, 62) + (R() > .9 ? 40 : 0), R(), false);
  const every = solids.slice(), n = every.length, M = new THREE.Matrix4(), instanced = (count, material) => { const g = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), size = new THREE.InstancedBufferAttribute(new Float32Array(count * 3), 3), info = new THREE.InstancedBufferAttribute(new Float32Array(count * 4), 4); g.setAttribute('aSize', size); g.setAttribute('aInfo', info); const m = new THREE.InstancedMesh(g, material, count); m.frustumCulled = false; return { m, size, info }; };
  const material = townMaterial(), town = instanced(n, material), extra = instanced(trims.length, material); town.info.setUsage(THREE.DynamicDrawUsage); solids.length = real;
  const fill = () => every.forEach((b, i) => { b.slot = i; town.size.setXYZ(i, b.w, b.tall, b.d); town.info.setXYZW(i, b.seed, b.g.lit - b.y0, b.hue, b.g.on); town.m.setMatrixAt(i, M.makeScale(b.w, b.tall, b.d).setPosition(b.x, b.y0, b.z)); }); fill();
  trims.forEach(([x, y, z, w, h, d, kind, s], i) => { extra.size.setXYZ(i, w, h, d); extra.info.setXYZW(i, s, 0, kind, 0); extra.m.setMatrixAt(i, M.makeScale(w, h, d).setPosition(x, y, z)); });
  const shadows = new THREE.Scene(), dark = depthMaterial(); for (const q of [town, extra]) { scene.add(q.m); const s = new THREE.InstancedMesh(q.m.geometry, dark, q.m.count); s.instanceMatrix = q.m.instanceMatrix; s.frustumCulled = false; shadows.add(s); }
  const street = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), streetMaterial(PITCH)); street.renderOrder = 5; scene.add(street); let wait = 0;

  // ---- props, all in one look
  const bytes = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); }, mat = propMaterial(), sets = {}, put = (kind, x, y, z, turn, s) => (sets[kind] = sets[kind] || []).push([x, y, z, turn, s]);
  for (const g of live) { const b = g.parts[g.parts.length - 1]; if (g === tower || Math.max(Math.abs(b.x), Math.abs(b.z)) > PITCH * (NEAR + .5)) continue;
    if (g.parts.length === 1 && R() > .5 && b.w > 12) { const x = b.x + (b.w / 2 - 4.4) * (R() > .5 ? 1 : -1), z = b.z + (b.d / 2 - 4.4) * (R() > .5 ? 1 : -1); if (!extras.some(e => Math.abs(e.x - x) < 6 && Math.abs(e.z - z) < 6)) { put('watertower', x, b.h, z, R() * 6, 11); extras.push({ x, z, x0: x - 2.2, x1: x + 2.2, z0: z - 2.2, z1: z + 2.2, y0: b.h + 2.4, y1: b.h + 6.2, soft: 1 }); } }
    for (let k = 0; k < 2; k++) put('box_A', b.x + between(-.3, .3) * b.w, b.h, b.z + between(-.3, .3) * b.d, R() > .5 ? 0 : Math.PI / 2, 6); }
  const S0 = PITCH / 2 - 5.6; for (let i = -NEAR; i <= NEAR; i++) for (let j = -NEAR; j <= NEAR; j++) for (const [a, b] of [[-1, -1], [1, 1]]) { put('streetlight', i * PITCH + a * S0, 0, j * PITCH + b * 14, a > 0 ? Math.PI : 0, 7.5); if (R() > .4) put('bush', i * PITCH + a * S0, 0, j * PITCH + b * 4, R() * 6, 7); if (R() > .6) put('bench', i * PITCH + 6 * a, 0, j * PITCH + b * S0, 0, 7); if (R() > .7) put('firehydrant', i * PITCH + 11 * a, 0, j * PITCH + b * S0, 0, 5); if (R() > .7) put('dumpster', i * PITCH - 9 * a, 0, j * PITCH + b * S0, 0, 6); if (a > 0) put('trafficlight_A', i * PITCH + S0, 0, j * PITCH + S0, 0, 8); }
  const cars = []; for (let i = 0; i < 46; i++) { const k = ['car_taxi', 'car_sedan', 'car_hatchback'][i % 3]; put(k, 0, 0, 0, 0, 9); cars.push({ k, id: sets[k].length - 1, along: i % 2, lane: (Math.floor(between(-NEAR, NEAR)) + .5) * PITCH, side: R() > .5 ? 1 : -1, at: between(-240, 240), v: between(9, 15) }); }
  const mesh = {}, Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), S = new THREE.Vector3();
  for (const k in sets) { const g = new THREE.BufferGeometry(), q = PROPS[k]; g.setAttribute('position', new THREE.BufferAttribute(bytes(q.p, Float32Array), 3)); g.setAttribute('normal', new THREE.BufferAttribute(bytes(q.n, Int8Array), 3, true)); g.setAttribute('color', new THREE.BufferAttribute(bytes(q.c, Uint8Array), 3, true)); g.setIndex(new THREE.BufferAttribute(bytes(q.i, Uint16Array), 1));
    const m = mesh[k] = new THREE.InstancedMesh(g, mat, sets[k].length); sets[k].forEach(([x, y, z, t, s], i) => m.setMatrixAt(i, M.compose(P.set(x, y, z), Q.setFromAxisAngle(UP, t), S.setScalar(s)))); m.frustumCulled = false; scene.add(m); if (k === 'watertower') { const s = new THREE.InstancedMesh(g, dark, m.count); s.instanceMatrix = m.instanceMatrix; s.frustumCulled = false; shadows.add(s); } }

  // ---- cables: roof to roof, glowing. One mesh for all of them.
  const V = (x, y, z) => new THREE.Vector3(x, y, z), wirePos = [], wireIx = [], posts = [];
  const cable = (a, b) => { const dx = b.x - a.x, dz = b.z - a.z, alongX = Math.abs(dx) > Math.abs(dz), end = (s, k) => alongX ? V(s.x + k * Math.sign(dx) * (s.w / 2 - 1.2), s.h + 3.1, (a.z + b.z) / 2) : V((a.x + b.x) / 2, s.h + 3.1, s.z + k * Math.sign(dz) * (s.d / 2 - 1.2)), A = end(a, 1), B = end(b, -1), len = A.distanceTo(B), sag = len * .06, at = (t, o) => { o.lerpVectors(A, B, t); o.y -= 4 * sag * t * (1 - t); return o; }; if (len < 12 || len > 150) return;
    rails.push({ A, B, len, at }); const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 11 }, (_, i) => at(i / 10, V()))), 18, .09, 4), o = wirePos.length / 3; wirePos.push(...g.attributes.position.array); wireIx.push(...Array.from(g.index.array, i => i + o)); posts.push(A, B); };
  const crown = (i, j) => live.filter(g => g !== tower && Math.round(g.x / PITCH) === i && Math.round(g.z / PITCH) === j).map(g => g.parts[g.parts.length - 1]).sort((a, b) => b.w * b.d - a.w * a.d)[0];
  for (let i = -HALF; i <= HALF; i++) for (let j = -HALF; j <= HALF; j++) for (const [a, b] of [[1, 0], [0, 1]]) { const p = crown(i, j), q = crown(i + a, j + b); if (p && q && Math.abs(p.h - q.h) < 24 && R() > .42) p.h > q.h ? cable(p, q) : cable(q, p); }
  const wg = new THREE.BufferGeometry(); wg.setAttribute('position', new THREE.Float32BufferAttribute(wirePos, 3)); wg.setIndex(wireIx); const wires = new THREE.Mesh(wg, new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(.30, .86, 1, '') })); wires.frustumCulled = false; scene.add(wires);
  const pm = new THREE.InstancedMesh(new THREE.CylinderGeometry(.14, .2, 3.3, 6), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(.05, .043, .118, '') }), posts.length); posts.forEach((e, i) => pm.setMatrixAt(i, M.makeTranslation(e.x, e.y - 1.6, e.z))); pm.frustumCulled = false; scene.add(pm);

  // ---- signs
  const sign = (word, b, colour, side, y, tall) => { if (!b) return; const c = document.createElement('canvas'), L = 150 + word.length * (tall ? 118 : 74); c.width = tall ? 200 : L; c.height = tall ? L : 190; const g = c.getContext('2d'), W = c.width, H = c.height; g.fillStyle = '#100d24'; g.fillRect(0, 0, W, H); g.strokeStyle = colour; g.lineWidth = 8; g.shadowColor = colour; g.shadowBlur = 24; g.strokeRect(16, 16, W - 32, H - 32); g.font = '900 126px Display'; g.textAlign = 'center'; g.textBaseline = 'middle'; const write = () => tall ? [...word].forEach((l, i) => g.fillText(l, W / 2, 134 + i * 118)) : g.fillText(word, W / 2, 101); g.fillStyle = colour; write(); g.shadowBlur = 8; g.fillStyle = '#fff'; g.globalAlpha = .75; write();
    const t = new THREE.CanvasTexture(c), k = tall ? 4.6 / 200 : 7.5 / 190, m = new THREE.Mesh(new THREE.PlaneGeometry(W * k, H * k), new THREE.MeshBasicMaterial({ map: t, side: THREE.DoubleSide })); if (tall) { m.position.set(b.x + b.w / 2 - 3, y, b.z + b.d / 2 + W * k / 2 + .4); m.rotation.y = Math.PI / 2; } else m.position.set(b.x, y, b.z + b.d / 2 + .5); scene.add(m); };
  const first = (i, j) => { const b = live.find(g => g !== tower && Math.round(g.x / PITCH) === i && Math.round(g.z / PITCH) === j); return b && b.parts[0]; }, put2 = (w, i, j, c, tall) => { const b = first(i, j); if (b) sign(w, b, c, 'z', b.h - (tall ? 9 + w.length * 1.4 : 9), tall); };
  put2('RADIO', -1, 1, '#5fe0ff'); put2('HOTEL', 1, 0, '#ff6aa8', 1); put2('NOODLES', -1, 0, '#ff7a4a', 1); put2('BOOKS', 1, 1, '#ffd75e'); put2('CINEMA', -2, -1, '#c89bff', 1); put2('DINER', 1, 2, '#5fe0ff'); put2('MOTEL', 2, 1, '#ff7a4a', 1); put2('ARCADE', -1, 2, '#ff6aa8', 1); put2('BAKERY', -2, 1, '#ffd75e'); put2('THEATRE', 2, -1, '#ff6aa8', 1);

  // ---- sparks: a dash you did not have to steal
  const sparks = []; for (const r of rails) if (Math.abs(r.A.x) < 260 && Math.abs(r.A.z) < 260 && R() > .3) sparks.push({ p: r.at(.5, V()).add(V(0, 2.4, 0)), off: 0 }); for (const g of live) if (R() > .62 && Math.hypot(g.x, g.z) < 260 && g !== tower) sparks.push({ p: V(g.x + between(-6, 6), g.h + between(5, 11), g.z + between(-6, 6)), off: 0 });
  const [hx, hz] = [home.x, home.z]; for (const [y, z] of [[45, -22], [43, -32], [40, -44], [38, -56]]) sparks.push({ p: V(hx, y, hz + z), off: 0 });
  const star = new THREE.InstancedMesh(new THREE.OctahedronGeometry(.55), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(1, .84, .42, '') }), sparks.length); star.frustumCulled = false; scene.add(star); const E = new THREE.Euler();
  return { solids, all: [...solids, ...extras], groups: live, rails, home, tower, street, shadows, sparks, trims: trims.length, boxes: n,
    set(g) { for (const b of g.parts) town.info.setXYZW(b.slot, b.seed, g.lit - b.y0, b.hue, g.on); town.info.needsUpdate = true; },
    near(p) { if (wait-- > 0) return; wait = 24; for (const b of every) { const x = Math.max(b.x0 - p.x, 0, p.x - b.x1), z = Math.max(b.z0 - p.z, 0, p.z - b.z1); b.far = x * x + z * z; } every.sort((a, b) => a.far - b.far); fill(); town.m.instanceMatrix.needsUpdate = town.size.needsUpdate = town.info.needsUpdate = true; },   // nearest first, so a graphics chip can skip what they hide
    tick(dt, time) { sparks.forEach((s, i) => { s.off = Math.max(0, s.off - dt); const k = s.off > 0 ? 0 : .9 + .15 * Math.sin(time * 4 + i); star.setMatrixAt(i, M.compose(P.copy(s.p).setY(s.p.y + Math.sin(time * 2 + i) * .3), Q.setFromEuler(E.set(0, time * 2.4 + i, 0)), S.set(k * .8, k * 1.5, k * .8))); }); star.instanceMatrix.needsUpdate = true;
      for (const g of live) if (g.lit < g.h && !g.on && (g.rest -= dt) < 0) { g.lit = Math.min(g.h, g.lit + dt * 7); this.set(g); }   // people find their fuses again
      for (const c of cars) { c.at += c.v * c.side * dt; if (Math.abs(c.at) > 240) c.at = -c.side * 240; const lane = c.lane + (c.along ? -1 : 1) * c.side * 3; c.along ? P.set(c.at, .0, lane) : P.set(lane, 0, c.at); mesh[c.k].setMatrixAt(c.id, M.compose(P, Q.setFromAxisAngle(UP, c.along ? (c.side > 0 ? Math.PI / 2 : -Math.PI / 2) : (c.side > 0 ? 0 : Math.PI)), S.setScalar(9))); mesh[c.k].instanceMatrix.needsUpdate = true; } } };
}
