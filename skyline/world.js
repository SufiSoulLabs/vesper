// The district: buildings you can climb and drain, cables to ride, and things that make it a place.
import * as THREE from 'three';
import { PROPS } from './props.js';
import { townMaterial, streetMaterial, propMaterial, makeSky } from './look.js';
export const PITCH = 54, HALF = 7, NEAR = 4, FAR = 12, EDGE = PITCH * (HALF + .5);   // solid blocks, blocks with street things, and scenery beyond; streets 12 wide
let seed = 7; const R = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, between = (a, b) => a + R() * (b - a);
export function makeWorld(scene) {
  scene.add(makeSky()); const solids = [], rails = [], extras = [];
  const add = (x, z, w, d, h) => { const b = { x, z, w, d, h, lit: h, seed: R(), hue: R(), on: 0, i: solids.length, x0: x - w / 2, x1: x + w / 2, z0: z - d / 2, z1: z + d / 2, y0: 0, y1: h }; solids.push(b); return b; };
  let home, tower;
  for (let i = -HALF; i <= HALF; i++) for (let j = -HALF; j <= HALF; j++) {
    const x = i * PITCH, z = j * PITCH, far = Math.hypot(i, j + 1);
    if (i === 0 && j === -1) { tower = add(x, z, 34, 34, 168); tower.hue = .1; continue; }
    if (i === 0 && j === 2) { home = add(x, z, 36, 34, 41); home.hue = .9; continue; }
    const open = i === 0 && (j === 0 || j === 1), tall = open ? 33 - j * -3 - (1 - j) * 5 : between(20, 46) + Math.max(0, 3.6 - far) * between(5, 21) + (R() > .86 ? 34 : 0), k = open ? 0 : R();
    if (k < .34) add(x, z, between(30, 38), between(30, 38), tall);
    else if (k < .7) { const s = between(14, 22); add(x - 19 + s / 2, z, s, between(28, 38), tall); add(x + 19 - (34 - s) / 2, z, 34 - s, between(26, 38), tall * between(.5, .82)); }
    else { const s = between(14, 22); add(x, z - 19 + s / 2, between(28, 38), s, tall * between(.6, .9)); add(x, z + 19 - (34 - s) / 2, between(28, 38), 34 - s, tall); }
  }
  const real = solids.length;
  for (let i = -FAR; i <= FAR; i++) for (let j = -FAR; j <= FAR; j++) if (Math.max(Math.abs(i), Math.abs(j)) > HALF) add(i * PITCH, j * PITCH, between(24, 38), between(24, 38), between(18, 62) + (R() > .9 ? 40 : 0));
  const n = solids.length, box = new THREE.BoxGeometry(1, 1, 1).translate(0, .5, 0), size = new Float32Array(n * 3), info = new Float32Array(n * 4), town = new THREE.InstancedMesh(box, townMaterial(), n), M = new THREE.Matrix4();
  const every = solids.slice(), fill = () => every.forEach((b, i) => { b.slot = i; size.set([b.w, b.h, b.d], i * 3); info.set([b.seed, b.lit, b.hue, b.on], i * 4); town.setMatrixAt(i, M.makeScale(b.w, b.h, b.d).setPosition(b.x, 0, b.z)); }); fill();
  box.setAttribute('aSize', new THREE.InstancedBufferAttribute(size, 3)); const live = new THREE.InstancedBufferAttribute(info, 4); live.setUsage(THREE.DynamicDrawUsage); box.setAttribute('aInfo', live); town.frustumCulled = false; scene.add(town); solids.length = real;
  const street = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), streetMaterial(PITCH)); street.renderOrder = 5; scene.add(street); let wait = 0;

  // ---- props, all in one look
  const bytes = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); }, mat = propMaterial(), sets = {};
  const put = (kind, x, y, z, turn, s) => (sets[kind] = sets[kind] || []).push([x, y, z, turn, s]);
  for (const b of solids) {
    if (b === tower || Math.max(Math.abs(b.x), Math.abs(b.z)) > PITCH * (NEAR + .5)) continue;
    if (R() > .45) { const x = b.x + (R() > .5 ? 1 : -1) * (b.w / 2 - 4.2), z = b.z + (R() > .5 ? 1 : -1) * (b.d / 2 - 4.2); put('watertower', x, b.h, z, R() * 6, 11); extras.push({ x, z, x0: x - 2.2, x1: x + 2.2, z0: z - 2.2, z1: z + 2.2, y0: b.h + 2.4, y1: b.h + 6.2, soft: 1 }); }
    for (let k = 0; k < 3; k++) put(R() > .5 ? 'box_A' : 'dumpster', b.x + between(-.32, .32) * b.w, b.h, b.z + between(-.32, .32) * b.d, R() > .5 ? 0 : Math.PI / 2, 6);
  }
  for (let i = -NEAR; i <= NEAR; i++) for (let j = -NEAR; j <= NEAR; j++) for (const [a, b] of [[-1, -1], [1, 1]]) {
    put('streetlight', i * PITCH + a * 20.3, 0, j * PITCH + b * 14, a > 0 ? Math.PI : 0, 7.5); if (R() > .5) put('bush', i * PITCH + a * 20.4, 0, j * PITCH + b * 4, R() * 6, 6); if (R() > .6) put('bench', i * PITCH + 6 * a, 0, j * PITCH + b * 20.2, 0, 7); if (R() > .7) put('firehydrant', i * PITCH + 11 * a, 0, j * PITCH + b * 20.6, 0, 5); if (a > 0) put('trafficlight_A', i * PITCH + 20.6, 0, j * PITCH + 20.6, 0, 8);
  }
  const cars = []; for (let i = 0; i < 46; i++) { const k = ['car_taxi', 'car_sedan', 'car_hatchback'][i % 3]; put(k, 0, 0, 0, 0, 9); cars.push({ k, id: sets[k].length - 1, along: i % 2, lane: (Math.floor(between(-NEAR, NEAR)) + .5) * PITCH, side: R() > .5 ? 1 : -1, at: between(-250, 250), v: between(9, 15) }); }
  const mesh = {}, Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), S = new THREE.Vector3();
  for (const k in sets) { const g = new THREE.BufferGeometry(), q = PROPS[k]; g.setAttribute('position', new THREE.BufferAttribute(bytes(q.p, Float32Array), 3)); g.setAttribute('normal', new THREE.BufferAttribute(bytes(q.n, Int8Array), 3, true)); g.setAttribute('color', new THREE.BufferAttribute(bytes(q.c, Uint8Array), 3, true)); g.setIndex(new THREE.BufferAttribute(bytes(q.i, Uint16Array), 1));
    const m = mesh[k] = new THREE.InstancedMesh(g, mat, sets[k].length); sets[k].forEach(([x, y, z, t, s], i) => m.setMatrixAt(i, M.compose(P.set(x, y, z), Q.setFromAxisAngle(UP, t), S.setScalar(s)))); m.frustumCulled = false; scene.add(m); }

  // ---- cables: roof to roof, glowing
  const wire = new THREE.MeshBasicMaterial({ color: 0x5fe0ff, fog: false, toneMapped: false }), inkM = new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(.05, .043, .118, '') });
  const cable = (a, b) => {
    const dx = b.x - a.x, dz = b.z - a.z, alongX = Math.abs(dx) > Math.abs(dz), end = (s, k) => alongX ? new THREE.Vector3(s.x + k * Math.sign(dx) * (s.w / 2 - 1.5), s.h + 3.1, (a.z + b.z) / 2) : new THREE.Vector3((a.x + b.x) / 2, s.h + 3.1, s.z + k * Math.sign(dz) * (s.d / 2 - 1.5));
    const A = end(a, 1), B = end(b, -1), len = A.distanceTo(B), sag = len * .06, at = (t, o) => { o.lerpVectors(A, B, t); o.y -= 4 * sag * t * (1 - t); return o; }; if (len < 12 || len > 150) return;
    const curve = new THREE.CatmullRomCurve3(Array.from({ length: 13 }, (_, i) => at(i / 12, new THREE.Vector3()))); rails.push({ A, B, len, at });
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 24, .10, 5), wire)); for (const e of [A, B]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(.16, .22, 3.3, 7), inkM); m.position.set(e.x, e.y - 1.6, e.z); scene.add(m); }
  };
  const at = (i, j) => solids.filter(b => Math.round(b.x / PITCH) === i && Math.round(b.z / PITCH) === j).sort((a, b) => b.w * b.d - a.w * a.d)[0];
  for (let i = -HALF; i <= HALF; i++) for (let j = -HALF; j <= HALF; j++) for (const [a, b] of [[1, 0], [0, 1]]) { const p = at(i, j), q = at(i + a, j + b); if (p && q && p !== tower && q !== tower && Math.abs(p.h - q.h) < 24 && R() > .42) p.h > q.h ? cable(p, q) : cable(q, p); }

  // ---- signs
  const sign = (word, b, colour, side, y) => { const c = document.createElement('canvas'), W = 150 + word.length * 74; c.width = W; c.height = 190; const g = c.getContext('2d'); g.fillStyle = '#100d24'; g.fillRect(0, 0, W, 190); g.strokeStyle = colour; g.lineWidth = 8; g.shadowColor = colour; g.shadowBlur = 24; g.strokeRect(16, 16, W - 32, 158); g.font = '900 126px Display'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = colour; g.fillText(word, W / 2, 101); g.shadowBlur = 8; g.fillStyle = '#fff'; g.globalAlpha = .75; g.fillText(word, W / 2, 101);
    const t = new THREE.CanvasTexture(c), h = 7.5, m = new THREE.Mesh(new THREE.PlaneGeometry(h * W / 190, h), new THREE.MeshBasicMaterial({ map: t, side: THREE.DoubleSide })); t.colorSpace = THREE.SRGBColorSpace; m.position.set(b.x + (side === 'x' ? b.w / 2 + .5 : 0), y, b.z + (side === 'z' ? b.d / 2 + .5 : 0)); if (side === 'x') m.rotation.y = Math.PI / 2; scene.add(m); };
  const pick = (i, j) => at(i, j) || home; sign('RADIO', pick(-1, 1), '#5fe0ff', 'z', pick(-1, 1).h - 9); sign('HOTEL', pick(1, 0), '#ff6aa8', 'z', pick(1, 0).h - 9); sign('NOODLES', pick(-1, 0), '#ff7a4a', 'z', pick(-1, 0).h - 10); sign('BOOKS', pick(1, 1), '#ffd75e', 'z', pick(1, 1).h - 8); sign('CINEMA', pick(-2, -1), '#c89bff', 'z', pick(-2, -1).h - 9);
  return { solids, all: [...solids, ...extras], rails, home, tower, street,
    set(b) { live.array[b.slot * 4 + 1] = b.lit; live.array[b.slot * 4 + 3] = b.on; live.needsUpdate = true; },
    near(p) { if (wait-- > 0) return; wait = 10; for (const b of every) { const x = Math.max(b.x0 - p.x, 0, p.x - b.x1), z = Math.max(b.z0 - p.z, 0, p.z - b.z1); b.far = x * x + z * z; } every.sort((a, b) => a.far - b.far); fill(); town.instanceMatrix.needsUpdate = box.attributes.aSize.needsUpdate = live.needsUpdate = true; },   // nearest first, so a graphics chip can skip what they hide
    tick(dt) { for (const c of cars) { c.at += c.v * c.side * dt; if (Math.abs(c.at) > 250) c.at = -c.side * 250; const lane = c.lane + (c.along ? -1 : 1) * c.side * 3; c.along ? P.set(c.at, .0, lane) : P.set(lane, 0, c.at); mesh[c.k].setMatrixAt(c.id, M.compose(P, Q.setFromAxisAngle(UP, c.along ? (c.side > 0 ? Math.PI / 2 : -Math.PI / 2) : (c.side > 0 ? 0 : Math.PI)), S.setScalar(9))); mesh[c.k].instanceMatrix.needsUpdate = true; } } };
}
