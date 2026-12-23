// The job: Meridian's lantern drones carry the light they took from Ninth Street. Break the cages, face the Collector, then choose who gets it.
import * as THREE from 'three';
import { mergeGeometries } from './vendor/BufferGeometryUtils.js';
import { propMaterial, depthMaterial } from './look.js';
import { PITCH } from './world.js';

// every number that decides whether a fight is fair
export const F = { see: 80, leash: 95, speed: 15, near: 15, aim: .9, lock: .28, bolt: 50, range: 62, gap: .7, atOnce: 2, rest: 2.0, safe: 1.4, reach: 2.9, bossReach: 5, bossHp: 3, hold: .9, lead: .55, turn: 1.5, stun: 1.5, dive: 34, diveTime: .8 };
const LANTERN = 0, SHUTTER = 1, MOTH = 2;   // three questions: can you aim, can you get behind it, can you keep moving
const $ = id => document.getElementById(id), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), rgb = (r, g, b) => new THREE.Color().setRGB(r, g, b, ''), clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const GOLD = [1, .68, .28], HOT = [1, .88, .55], ROSE = [1, .25, .5], UP = V(0, 1, 0);

const paint = parts => (g, c, x = 0, y = 0, z = 0) => { g.translate(x, y, z); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); g.deleteAttribute('uv'); parts.push(g); };
function shutter() {                                                    // a curved steel blind, ribbed, with Meridian's yellow edge
  const parts = [], add = paint(parts), steel = [.36, .40, .74], dark = [.16, .15, .38], sun = [1, .78, .24];
  for (let i = 0; i < 7; i++) add(new THREE.CylinderGeometry(1.72, 1.72, .30, 12, 1, true, -.95, 1.9), i % 2 ? steel : dark, 0, -1.02 + i * .34); for (const y of [-1.25, 1.24]) add(new THREE.CylinderGeometry(1.80, 1.80, .16, 12, 1, true, -1, 2), sun, 0, y);
  for (const g of parts.slice()) { const k = g.clone(), n = k.attributes.normal.array, ix = k.index.array; for (let i = 0; i < n.length; i++) n[i] *= -1; for (let i = 0; i < ix.length; i += 3) [ix[i], ix[i + 1]] = [ix[i + 1], ix[i]]; k.scale(.96, 1, .96); parts.push(k); } return mergeGeometries(parts);
}
function moth() {                                                       // a small thing with paper wings and one lit belly
  const parts = [], add = paint(parts), ink = [.13, .11, .30], rose = [1, .28, .52], sun = [1, .78, .24];
  const body = new THREE.ConeGeometry(.34, 1.3, 6); body.rotateX(Math.PI / 2); add(body, ink, 0, 0, .5); add(new THREE.CylinderGeometry(.40, .40, .1, 8).rotateX(Math.PI / 2), sun, 0, 0, -.1);
  for (const k of [-1, 1]) { for (const [w, z, sweep, c] of [[1.75, .15, -.35, rose], [1.15, -.55, .35, sun]]) { const g = new THREE.ConeGeometry(.62, w, 4); g.scale(1, 1, .12); g.rotateX(Math.PI / 2); g.rotateY(Math.PI / 2 * -k + sweep * k); add(g, c, k * w * .55, .12, z); } const f = new THREE.ConeGeometry(.05, .8, 4); f.rotateX(1.1); f.rotateY(k * .5); add(f, sun, k * .22, .35, 1.2); }
  return mergeGeometries(parts);
}
function lantern() {                                                    // Meridian's own badge, hung over a cage, with claws
  const parts = [], add = (g, c, x = 0, y = 0, z = 0) => { g.translate(x, y, z); const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set(c, i * 3); g.setAttribute('color', new THREE.BufferAttribute(a, 3)); g.deleteAttribute('uv'); parts.push(g); };
  const ink = [.13, .11, .30], sun = [1, .78, .24], steel = [.42, .40, .66];
  add(new THREE.ConeGeometry(1.08, .72, 8), ink, 0, 1.0); add(new THREE.CylinderGeometry(1.12, 1.12, .17, 8), sun, 0, .62); add(new THREE.CylinderGeometry(.92, .62, .34, 8), ink, 0, -.74); add(new THREE.CylinderGeometry(.96, .96, .1, 8), sun, 0, -.56);
  for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + .52; add(new THREE.CylinderGeometry(.065, .065, 1.2, 5), steel, Math.cos(a) * .84, 0, Math.sin(a) * .84); }
  const horn = new THREE.TorusGeometry(1.25, .17, 6, 18, Math.PI * 1.25); horn.rotateZ(-Math.PI * 1.125 + Math.PI); horn.scale(1, 1, .7); horn.rotateZ(Math.PI); add(horn, sun, 0, 1.55);
  for (let i = 0; i < 3; i++) { const a = i * 2.094 + .5, g = new THREE.ConeGeometry(.13, 1.15, 5); g.rotateX(Math.PI); g.rotateZ(Math.cos(a) * .35); g.rotateX(-Math.sin(a) * .35); add(g, steel, Math.cos(a) * .6, -1.35, Math.sin(a) * .6); }
  add(new THREE.BoxGeometry(.78, .42, .3), ink, 0, .62, 1.05); return mergeGeometries(parts);
}

export function makeJob({ scene, W, P, C, T, U, cam, Sound, touch, calm, fx }) {
  const N = 14, foes = [], bolts = [], M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = V(), a = V(), b = V(), d = V();
  const J = { stage: 'cages', cages: 0, light: 0, hurts: 0, safe: 0, heat: 0, time: 0, choice: '', cut: 0, hold: 0, choosing: false, best: 0 }; let gap = 0, dirty = '', clock = 0, wave = [];
  const inst = (g, m, n, shade) => { const q = new THREE.InstancedMesh(g, m, n); q.frustumCulled = false; scene.add(q); if (shade) { const s = new THREE.InstancedMesh(g, depthMaterial(), n); s.instanceMatrix = q.instanceMatrix; s.frustumCulled = false; W.shadows.add(s); } return q; }, glow = () => new THREE.MeshBasicMaterial({ color: 0xffffff });
  const body = inst(lantern(), propMaterial(), N, true), plate = inst(shutter(), propMaterial(), N, true), wings = inst(moth(), propMaterial(), N, true), core = inst(new THREE.OctahedronGeometry(.52, 1), glow(), N), eye = inst(new THREE.SphereGeometry(.19, 8, 6), glow(), N), shot = inst(new THREE.SphereGeometry(.34, 8, 6), glow(), 14), bit = inst(new THREE.BoxGeometry(1, 1, 1), glow(), 60), bits = Array.from({ length: 60 }, () => ({ life: 0, p: V(), v: V(), r: 0, s: 1 })); let bitAt = 0;
  for (let i = 0; i < 60; i++) bit.setColorAt(i, i % 3 ? rgb(.10, .08, .22) : rgb(1, .78, .24)); for (let i = 0; i < 14; i++) shot.setColorAt(i, rgb(1, .30, .52));
  const lines = Array.from({ length: 4 }, () => { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1).translate(0, 0, .5), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, color: rgb(1, .22, .45) })); m.visible = false; m.frustumCulled = false; scene.add(m); return m; });

  // ---- Ninth Street: four blocks with nothing left in them, and the lamp that used to light it
  const street = W.groups.filter(g => { const i = Math.round(g.x / PITCH), j = Math.round(g.z / PITCH); return g !== W.tower && (i === 1 || i === 2) && (j === 0 || j === 1); }), roof = street.filter(g => Math.round(g.x / PITCH) === 1).map(g => g.parts.at(-1)).sort((p, q) => q.w * q.d - p.w * p.d)[0];
  const lamp = V(roof.x - roof.w * .22, roof.y1, roof.z + roof.d * .22), post = new THREE.Group(); { const m = propMaterial(), g = lantern(), one = new THREE.Mesh(g, m), pole = new THREE.CylinderGeometry(.22, .5, 6, 8), n = pole.attributes.position.count, c = new Float32Array(n * 3); for (let i = 0; i < n; i++) c.set([.42, .40, .66], i * 3); pole.setAttribute('color', new THREE.BufferAttribute(c, 3)); const stick = new THREE.Mesh(pole, m); stick.position.y = 3; one.position.y = 7.4; one.scale.setScalar(1.5); post.add(stick, one); post.position.copy(lamp); post.updateMatrixWorld(true);
    for (const q of [stick, one]) { const s = new THREE.InstancedMesh(q.geometry, m, 1); s.setMatrixAt(0, q.matrixWorld); s.frustumCulled = false; scene.add(s); } }
  const flame = new THREE.Mesh(new THREE.OctahedronGeometry(.9, 1), new THREE.MeshBasicMaterial({ color: rgb(1, .84, .42) })), beam = new THREE.Mesh(new THREE.CylinderGeometry(1.1, .5, 170, 12, 1, true).translate(0, 85, 0), new THREE.MeshBasicMaterial({ color: rgb(1, .8, .4), transparent: true, opacity: .2, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending })); flame.position.copy(lamp).y += 7.4; beam.position.copy(lamp).y += 7; scene.add(flame, beam);

  J.middle = V(street.reduce((s, g) => s + g.x, 0) / street.length, 0, street.reduce((s, g) => s + g.z, 0) / street.length);
  const top = (x, z) => { let h = 0; for (const q of W.solids) if (x > q.x0 - 3 && x < q.x1 + 3 && z > q.z0 - 3 && z < q.z1 + 3) h = Math.max(h, q.y1); return h; };
  const foe = (x, y, z, i, boss, kind = LANTERN) => ({ kind, stun: 0, dull: 0, dive: 0, extra: false, shut: kind === SHUTTER, home: V(x, y, z), p: V(x, y, z), v: V(), hp: boss ? F.bossHp : 1, boss, i, on: false, aim: 0, rest: 1 + i * .5, dir: V(0, 0, 1), face: V(0, 0, 1), hit: 0, turn: i * 2.1, guard: 0 });
  function reset() {
    foes.length = bolts.length = 0; met.clear(); for (const [x, z, y] of [[0, 2, 0], [-PITCH * 2, 0, 0], [0, -PITCH + 27, 86]]) for (let k = 0; k < 3; k++) { const px = x + (k - 1) * 9, pz = z + (k === 1 ? 6 : 0); foes.push(foe(px, y ? y + k * 4 : top(px, pz) + 6 + k, pz, foes.length, false, [LANTERN, LANTERN, LANTERN, LANTERN, SHUTTER, LANTERN, MOTH, SHUTTER, MOTH][foes.length])); }
    Object.assign(J, { stage: 'cages', cages: 0, light: 0, hurts: 0, safe: 0, heat: 0, time: 0, choice: '', cut: 0, hold: 0, choosing: false, best: 0, wake: 0 }); T.dashes = 2; wave = []; for (const g of street) { g.lit = 0; g.on = 0; g.rest = 1e9; W.set(g); } flame.visible = beam.visible = false; W.news('');
    close(); $('d3').hidden = true; Sound.mood(''); Sound.boss(false);
  }

  const close = () => { $('end').hidden = true; if (touch && !$('play').hidden) $('pad').hidden = false; };
  const met = new Set(), intro = { [SHUTTER]: 'A Shutter. Armour in front, glass behind.', [MOTH]: 'Moths. They dive at whoever stands still.' };
  const alive = f => f.hp > 0, sight = (from, to) => { b.subVectors(to, from); const n = b.length(); return fx.ray(from, b.divideScalar(n || 1), n) >= n - .01; };
  function shatter(p, n, k) { for (let i = 0; i < n; i++) { const q = bits[bitAt = (bitAt + 1) % 60]; q.life = 1.1 + Math.random() * .5; q.p.copy(p); q.v.set(Math.random() - .5, Math.random() * .8, Math.random() - .5).multiplyScalar(30).addScaledVector(P.v, .25); q.s = (.16 + Math.random() * .34) * k; q.r = Math.random() * 9; } }
  function smash(f, thrown) {                                           // a hit lands in four channels at once, then gets out of the way
    if (f.guard > 0 || f.dull > 0) return false; f.aim = f.dive = 0; if (thrown) f.dull = .6;
    if (f.shut && f.stun <= 0 && !thrown && d.copy(P.p).setY(P.p.y + 1).sub(f.p).setY(0).normalize().dot(a.copy(f.face).setY(0).normalize()) > .1) {   // the blind throws you over the top, which is exactly where you want to be
      f.stun = F.stun; f.dull = .3; f.rest = Math.max(f.rest, 1.8); f.v.copy(a).multiplyScalar(-6); fx.leave(); P.dashT = 0; P.fly = 0; P.aim = null; P.v.copy(a).multiplyScalar(-15); P.v.y = 17; fx.refill(); fx.flip(.55); fx.freeze(.05); fx.shake(.3); fx.word('TINK!', a.copy(f.p).setY(f.p.y + 2.4), .8, '#26c9f2', .5); fx.ring(f.p, f.face, 6, [.35, .85, 1], .4); fx.burst(f.p, 14, 12, [.35, .85, 1], .5); Sound.play('tink'); fx.say('The shutter is stunned. Hit it now, from behind.', 2.4); return false; }
    f.hp--; if (!f.extra) J.light++; for (const o of foes) if (o !== f && alive(o) && o.on && o.p.distanceTo(f.p) < 40) { o.v.add(a.subVectors(o.p, f.p).setLength(26)); o.rest = Math.min(o.rest, .15 + Math.random() * .3); gap = Math.min(gap, .1); } /* the others scatter, then answer */ P.chain++; P.chainT = 5; J.best = Math.max(J.best, P.chain); const dead = f.hp <= 0; if (!f.boss && !f.extra) J.cages++;
    fx.freeze(dead && f.boss ? .11 : .06); fx.flash(.07); fx.shake(f.boss ? .55 : .34); fx.word(f.boss ? (dead ? 'SMASH!' : 'KLANG!') : ['KRAK!', 'POW!', 'KLANG!'][J.cages % 3], a.copy(f.p).add(d.set(-Math.cos(C.yaw), 0, Math.sin(C.yaw)).multiplyScalar(J.light % 2 ? -2.6 : 2.6)).setY(f.p.y + 1.8), f.boss ? 1.05 : .78, dead ? '#ff3f7f' : '#26c9f2', .6);
    fx.ring(f.p, UP, f.boss ? 16 : 8, HOT, .5); fx.burst(f.p, f.boss ? 46 : 24, 16, HOT, .7); shatter(f.p, f.boss ? 26 : 13, f.boss ? 1.8 : 1); for (let i = 0; i < 16; i++) fx.dot(f.p.x + (Math.random() - .5) * 2, f.p.y + (Math.random() - .5) * 2, f.p.z + (Math.random() - .5) * 2, (Math.random() - .5) * 12, Math.random() * 9, (Math.random() - .5) * 12, .9, 1.1, GOLD, 1);
    Sound.play('hit'); Sound.play(f.boss || dead ? 'boom' : 'blast'); Sound.note(P.chain); fx.said('smash');
    if (!thrown) { P.dashT = 0; P.fly = 0; P.v.multiplyScalar(.32); P.v.y = 15; P.kick = 1; P.aim = null; fx.refill(); fx.flip(.45); } if (f.boss && !dead) { f.guard = 1.7; f.turn += 2.3; f.rest = 1.6; f.v.copy(f.p).sub(P.p).setLength(34); f.shut = f.hp === 2; if (f.hp === 2) fx.say('It closed its shutter. Bounce off, then hit it from behind.', 4); else { fx.say('It called for moths. One more hit.', 3.5); for (const k of [-1, 1]) { const m = foe(f.p.x + k * 6, f.p.y + 3, f.p.z, foes.length, false, MOTH); m.extra = m.on = true; m.home = f.home; foes.push(m); } } }
    if (!f.boss && !f.extra && J.cages === 9) { J.stage = 'boss'; const c = foe(PITCH * 1.5, Math.max(top(PITCH * 1.5, PITCH * .5) + 14, 50), PITCH * .5, 9, true); c.rest = 3; foes.push(c); J.wake = .9; } else if (dead && f.boss) { J.stage = 'lamp'; beam.visible = true; bolts.length = 0; for (const o of foes) if (o.extra && alive(o)) { o.hp = 0; shatter(o.p, 6, .7); fx.burst(o.p, 10, 9, ROSE, .5); } Sound.boss(false); fx.say('Take the light to the old lamp on Ninth Street.', 6); } else if (!f.boss && !f.extra && J.cages % 3 === 0) fx.say(`${9 - J.cages} cages left. Follow the marker.`, 4);
    return true;
  }
  function hurt(from) {
    if (J.safe > 0 || P.dashT > 0 || J.cut > 0) return; J.safe = F.safe; J.hurts++; const lost = J.light > 0; if (lost) J.light--; P.chain = 0; if (!P.drain) { d.subVectors(P.p, from).setY(0).normalize(); fx.leave(); P.v.set(d.x * 13, 10, d.z * 13); }
    Sound.play('hurt'); fx.shake(.55); fx.freeze(.05); fx.word('OOF!', a.copy(P.p).setY(P.p.y + 2.4), .9, '#26c9f2', .5); fx.burst(P.p, lost ? 30 : 12, 12, lost ? HOT : ROSE, .7); if (lost) fx.say('You dropped a light. When a drone flashes, move.', 3); else if (J.hurts === 1) fx.say('A pink line means it is about to fire. Move or dash.', 3.5);
  }

  const seen = p => { b.copy(p).project(cam); return b.z < 1 && Math.abs(b.x) < .95 && Math.abs(b.y) < .95; };   // nothing fires from where you cannot see it
  function fly(f, dt) {
    f.guard -= dt; f.stun -= dt; f.dull -= dt; f.hit = Math.max(0, f.hit - dt); const far = f.p.distanceTo(P.p), gone = f.home.distanceTo(P.p) > F.leash * (f.boss ? 2 : 1); const was = f.on; f.on = !gone && !J.cut && (f.on ? far < F.see * 1.3 : far < F.see); if (f.on && !was) { f.rest = .3 + f.i % 3 * .5; if (f.i % 3 === 0) Sound.play('aim'); if (intro[f.kind] && !met.has(f.kind)) { met.add(f.kind); fx.say(intro[f.kind], 4); } }
    f.turn += dt * (f.boss ? .35 : .5) * (f.i % 2 ? 1 : -1); if (f.on) a.set(Math.cos(f.turn), 0, Math.sin(f.turn)).multiplyScalar(F.near * (f.boss ? 1.6 : 1)).add(P.p).setY(P.p.y + 3.5 + f.i % 3 * 1.4 + (f.boss ? 4 : 0)); else a.set(Math.cos(f.turn) * 6, Math.sin(f.turn * 1.7) * 1.2, Math.sin(f.turn) * 6).add(f.home);
    a.sub(f.p); const n = a.length(), pace = f.stun > 0 ? 0 : (f.boss ? 12 : f.kind === MOTH ? 21 : f.shut ? 10 : F.speed) * Math.min(1, n / 9) * (f.aim > 0 ? .25 : 1); a.setLength(pace); if (f.dive > 0) { f.dive -= dt; f.v.copy(f.dir).multiplyScalar(F.dive); if (f.p.distanceTo(d.copy(P.p).setY(P.p.y + 1)) < 1.9 && P.dashT <= 0) { f.dive = 0; hurt(f.p); } } else f.v.lerp(a, 1 - Math.exp(-2.6 * dt)); for (const o of foes) if (o !== f && alive(o)) { d.subVectors(f.p, o.p); const l = d.length(); if (l < 7 && l > .01) f.v.addScaledVector(d, (7 - l) / l * 5 * dt); } f.p.addScaledVector(f.v, dt); f.p.y = Math.max(f.p.y, 3);
    const m = f.boss ? 4 : 1.8; for (const q of W.solids) if (f.p.x > q.x0 - m && f.p.x < q.x1 + m && f.p.z > q.z0 - m && f.p.z < q.z1 + m && f.p.y < q.y1 + m && f.p.y > q.y0 - m) { const e = [f.p.x - q.x0 + m, q.x1 + m - f.p.x, f.p.z - q.z0 + m, q.z1 + m - f.p.z, q.y1 + m - f.p.y], i = e.indexOf(Math.min(...e)); if (i < 2) f.p.x += (i ? 1 : -1) * e[i]; else if (i < 4) f.p.z += (i === 3 ? 1 : -1) * e[i]; else f.p.y += Math.min(e[4], 30 * dt); f.v.y += 14 * dt; }
    b.copy(P.p).setY(P.p.y + 1); if (J.cages >= 3) b.addScaledVector(P.v, Math.min(1, far / F.bolt) * F.lead); b.sub(f.p).normalize(); if (f.dive <= 0 && f.stun <= 0 && (f.aim <= 0 || f.aim > F.lock)) { f.dir.copy(b); f.face.lerp(f.on ? b : d.copy(f.v).setLength(1), 1 - Math.exp(-(f.shut ? F.turn : 6) * dt)).normalize(); }   // after the first three they aim where you are going
    f.rest -= dt; if (f.aim > 0) { f.aim -= dt; if (f.aim <= 0 && f.kind === MOTH) { f.dive = F.diveTime; f.rest = 1.6 + Math.random(); Sound.play('dash'); } else if (f.aim <= 0) { const k = f.boss ? 3 : 1; for (let i = 0; i < k; i++) if (bolts.length < 14) bolts.push({ p: f.p.clone().addScaledVector(f.dir, f.boss ? 3.4 : 1.8), v: f.dir.clone().applyAxisAngle(UP, (i - (k - 1) / 2) * .16).multiplyScalar(F.bolt), life: 2, near: false }); f.rest = F.rest + Math.random(); Sound.play('blast'); } }
    else if (f.on && f.rest <= 0 && f.guard <= 0 && f.stun <= 0 && f.dive <= 0 && gap <= 0 && far < (f.kind === MOTH ? 24 : F.range) && far > 5 && seen(f.p) && foes.filter(o => o.aim > 0).length < F.atOnce + (J.cages >= 6 ? 1 : 0) && sight(f.p, d.copy(P.p).setY(P.p.y + 1).clone())) { f.aim = F.aim; gap = F.gap; Sound.play('aim'); }
  }

  // ---- arrow to the job, brackets on whatever a dash would hit
  const place = (el, p, edge) => { a.copy(p).project(cam); const back = a.z > 1; let x = back ? -a.x : a.x, y = back ? -a.y : a.y; const k = Math.max(Math.abs(x) / .88, Math.abs(y) / .70), off = k > 1 || back; if (off && !edge) { el.style.opacity = 0; return; } if (off) { x /= Math.max(k, .001); y /= Math.max(k, .001); } el.style.opacity = 1; el.style.transform = `translate3d(${((x + 1) * innerWidth / 2).toFixed(1)}px,${((1 - y) * innerHeight / 2).toFixed(1)}px,0) translate(-50%,-50%)`; el.classList.toggle('off', off); };
  const goal = () => J.stage === 'lamp' ? lamp : J.stage === 'cages' || J.stage === 'boss' ? foes.filter(alive).reduce((m, f) => !m || f.p.distanceToSquared(P.p) < m.p.distanceToSquared(P.p) ? f : m, null)?.p : null;
  function hud(target) {
    const g = goal(); if (g && !J.cut) { place($('mark'), d.copy(g).setY(g.y + (J.stage === 'lamp' ? 11 : 3.6)), true); const m = `${Math.round(g.distanceTo(P.p))} m`; if ($('mark').lastElementChild.textContent !== m) $('mark').lastElementChild.textContent = m; } else $('mark').style.opacity = 0;
    if (target && !J.cut) place($('lock'), target.p, false); else $('lock').style.opacity = 0;
    const boss = foes.find(f => f.boss && alive(f)), t = J.stage === 'cages' ? `CAGES ${J.cages}/9` : J.stage === 'boss' ? `THE COLLECTOR ${'◆'.repeat(boss ? boss.hp : 0)}${'◇'.repeat(F.bossHp - (boss ? boss.hp : 0))}` : J.stage === 'lamp' ? 'TO NINTH STREET' : J.choice === 'give' ? 'NINTH STREET IS LIT' : 'THE LIGHT IS YOURS', full = `${t}|${J.light}`; if (full !== dirty) { dirty = full; $('task').textContent = t; $('have').textContent = `LIGHT ${J.light}`; }
    $('pick').hidden = !J.choosing; if (J.choosing) { fx.hush(); $('giving').style.transform = `scaleX(${clamp(J.hold, 0, 1)})`; $('keeping').style.transform = `scaleX(${clamp(-J.hold, 0, 1)})`; }
  }
  function choose(kind) {
    J.choice = kind; J.stage = 'done'; J.choosing = false; J.cut = 1; P.v.set(0, 0, 0); fx.hush(); Sound.play(kind); Sound.mood(kind); fx.flash(.07); W.news(kind);
    if (kind === 'give') { flame.visible = true; const n = Math.ceil(street.length * J.light / 12); wave = [...street].sort((p, q) => Math.hypot(p.x - lamp.x, p.z - lamp.z) - Math.hypot(q.x - lamp.x, q.z - lamp.z)).slice(0, Math.max(1, n)).map((g, i) => ({ g, t: 2.4 + i * .55 })); fx.ring(flame.position, UP, 60, GOLD, 1.6); fx.burst(flame.position, 80, 24, HOT, 1); }
    else { beam.visible = false; T.dashes = 3; $('d3').hidden = false; for (let i = 0; i < 90; i++) fx.dot(lamp.x + (Math.random() - .5) * 26, lamp.y + Math.random() * 14, lamp.z + (Math.random() - .5) * 26, 0, 4, 0, 1.4, 1.3, GOLD, 1); fx.shake(.5); }
    fx.refill(); fx.story(kind, () => { J.cut = 0; ending(); Sound.mood(''); });
  }
  function ending() {
    const give = J.choice === 'give', min = Math.floor(J.time / 60), all = J.light >= 12; $('end').className = J.choice; $('endhead').textContent = give ? 'NINTH STREET IS BACK' : 'NINTH STREET STAYS DARK'; $('endline').textContent = give ? (all ? 'Every window. Somebody up there is already cooking dinner.' : 'Most of the windows. The rest went out when you were hit.') : 'You have a third dash now, and a street that knows your name.';
    $('endstats').textContent = `${min}:${String(Math.floor(J.time % 60)).padStart(2, '0')} · ${J.light} of 12 lights · best chain ${J.best} · hit ${J.hurts} ${J.hurts === 1 ? 'time' : 'times'}`; $('end').hidden = false; $('pad').hidden = true;
  }

  function tick(dt, held) {
    clock += dt; gap -= dt; J.safe -= dt; if (J.stage !== 'done') J.time += dt; let i = 0, hot = false, l = 0; for (const f of foes) if (alive(f)) { if (dt > 0 && !J.cut) fly(f, dt); if (f.on) hot = true; } J.heat += ((hot ? .85 : 0) - J.heat) * Math.min(1, dt * 1.5);
    for (const q of lines) q.visible = false;
    for (let k = 0; k < N; k++) { const f = foes[k]; if (!f || !alive(f)) { M.makeScale(0, 0, 0); for (const q of [body, plate, wings, core, eye]) q.setMatrixAt(k, M); continue; }
      const step = Math.floor(clock * 12) / 12, w = f.aim > 0 ? 1 - f.aim / F.aim : 0, bug = f.kind === MOTH, s = (f.boss ? 3.2 : bug ? 1.15 : 1.35) * (1 + .12 * w), tilt = d.copy(f.face).setY(f.face.y * .35).normalize(); Q.setFromRotationMatrix(M.lookAt(tilt, a.set(0, 0, 0), UP)); if (f.guard > 0) Q.multiply(new THREE.Quaternion().setFromAxisAngle(UP, step * 14)); a.copy(f.p).setY(f.p.y + Math.sin(step * 3 + k) * .25);
      M.compose(a, Q, S.setScalar(bug ? 0 : s)); body.setMatrixAt(k, M); M.compose(b.set(0, f.stun > 0 ? .75 * s : 0, 0).applyQuaternion(Q).add(a), Q, S.setScalar(f.shut ? s : 0)); plate.setMatrixAt(k, M); M.compose(a, Q, S.set(s * (bug ? (Math.floor(clock * 14) % 2 ? 1 : .55) : 0), bug ? s : 0, bug ? s : 0)); wings.setMatrixAt(k, M); core.setMatrixAt(k, M.compose(b.copy(a), Q, S.setScalar(s * (bug ? .7 : 1) * (.85 + .15 * Math.sin(step * 8 + k))))); core.setColorAt(k, w > 0 ? rgb(1, .84 - w * .5, .42) : rgb(1, .84, .42)); b.set(0, bug ? .1 : .62, 1.24).multiplyScalar(s).applyQuaternion(Q).add(a); eye.setMatrixAt(k, M.compose(b, Q, S.setScalar(s * (1 + w * 1.5)))); eye.setColorAt(k, f.aim > 0 && f.aim < F.lock ? rgb(1, 1, 1) : rgb(1, .22 + w * .2, .42));
      if (f.aim > 0 && l < 4) { const q = lines[l++], locked = f.aim < F.lock, t = locked ? .10 : .035 + .02 * (Math.floor(clock * 16) % 2); q.visible = true; q.position.copy(b); q.lookAt(d.copy(b).add(f.dir)); q.scale.set(t, t, 60); q.material.opacity = locked ? 1 : .35 + w * .4; q.material.color.copy(locked ? rgb(1, .92, .95) : rgb(1, .22, .45)); } }
    for (let k = bolts.length - 1; k >= 0; k--) { const q = bolts[k]; for (let n = 0; n < 2; n++) { q.p.addScaledVector(q.v, dt / 2); const near = q.p.distanceTo(a.copy(P.p).setY(P.p.y + 1)); if (P.dashT > 0 && near < 3.6 && !q.near) { q.near = true; fx.slow(.35); fx.refill(); fx.word('SMOOTH!', d.copy(P.p).setY(P.p.y + 2.6), .8, '#26c9f2', .5); Sound.play('spring'); } if (near < 1.35 && P.dashT <= 0 && J.safe <= 0) { hurt(q.p); q.life = 0; } } q.life -= dt; for (const w of W.solids) if (q.p.x > w.x0 && q.p.x < w.x1 && q.p.z > w.z0 && q.p.z < w.z1 && q.p.y < w.y1 && q.p.y > w.y0) { fx.burst(q.p, 6, 6, ROSE, .4); q.life = 0; break; } if (q.p.y < 0) q.life = 0; if (q.life <= 0) bolts.splice(k, 1); }
    for (let k = 0; k < 14; k++) { const q = bolts[k]; if (q) { Q.setFromUnitVectors(UP, a.copy(q.v).normalize()); M.compose(q.p, Q, S.set(1, 4.5, 1)); } else M.makeScale(0, 0, 0); shot.setMatrixAt(k, M); }
    for (const q of bits) { if (q.life > 0) { q.life -= dt; q.v.y -= 34 * dt; q.p.addScaledVector(q.v, dt); q.r += dt * 9; M.compose(q.p, Q.setFromAxisAngle(a.set(.6, .5, .62), q.r), S.set(q.s, q.s * 2.4, q.s * .6).multiplyScalar(Math.min(1, Math.max(0, q.life) * 3))); } else M.makeScale(0, 0, 0); bit.setMatrixAt(i++, M); }
    for (const q of [body, plate, wings, core, eye, shot, bit]) { q.instanceMatrix.needsUpdate = true; if (q.instanceColor) q.instanceColor.needsUpdate = true; }
    if (flame.visible) { flame.rotation.y = clock * 2; flame.scale.setScalar(1 + .12 * Math.sin(clock * 9)); } beam.material.opacity = J.stage === 'lamp' ? .2 + .08 * Math.sin(clock * 4) : .12;
    for (const w of wave) { w.t -= dt; if (w.t < 0 && w.g.lit < w.g.h) { if (!w.rung) { w.rung = 1; Sound.note(++wave.rung || (wave.rung = 1)); } w.g.lit = Math.min(w.g.h, w.g.lit + dt * 38); w.g.on = w.g.lit < w.g.h ? 1 : 0; w.g.rest = 0; W.set(w.g); } }
    J.choosing = J.stage === 'lamp' && P.mode === 'ground' && Math.hypot(P.p.x - lamp.x, P.p.z - lamp.z) < 9 && Math.abs(P.p.y - lamp.y) < 3; const want = J.choosing ? (held.E ? 1 : 0) - (held.X ? 1 : 0) : 0; if (want && J.hold * want < 0) J.hold = 0; J.hold = want ? J.hold + want * dt / F.hold : 0; if (Math.abs(J.hold) >= 1) choose(J.hold > 0 ? 'give' : 'keep');
    if (J.wake > 0 && (J.wake -= dt) <= 0) { Sound.play('dark'); Sound.boss(true); J.cut = 1; fx.story('boss', () => { J.cut = 0; fx.say('Three cages. Break them all.', 4); }); }
  }
  // what a dash would hit: a drone beats a spark, and near the middle of the view beats near you
  function pick(from, dir) { let best = null, score = Infinity; for (const f of foes) if (alive(f) && f.guard <= 0) { a.subVectors(f.p, from).setY(f.p.y - from.y - 1); const n = a.length(), c = a.dot(dir) / n; if (n < 46 && c > .80 && sight(d.copy(from).setY(from.y + 1).clone(), f.p)) { const s = n * (1 + (1 - c) * 9); if (s < score) { score = s; best = f; } } } return best; }
  const touchAll = () => { if (!(P.dashT > 0 || P.fly > 0 || P.v.lengthSq() > 34 * 34)) return; for (const f of foes) if (alive(f) && f.p.distanceTo(a.copy(P.p).setY(P.p.y + 1)) < (f.boss ? F.bossReach : F.reach)) { smash(f); return; } };
  const blast = (p, r) => { for (const f of foes) if (alive(f) && f.p.distanceTo(p) < r + (f.boss ? 3 : 0)) smash(f, true); };
  J.still = (dt, on) => { const c = J.cut; J.cut = 1; tick(dt * (on ? 1 : 0), {}); J.cut = c; };   // the city keeps breathing behind a comic page, and nobody moves
  return Object.assign(J, { reset, close, street, tick, hud, pick, touch: touchAll, blast, alive, lamp, foes, hurt });
}
