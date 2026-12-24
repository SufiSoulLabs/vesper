// The runaway: a Meridian truck with stolen light on its roof, going far too fast down the middle of the road. Hit it three times before it gets out of the district.
import * as THREE from 'three';
import { runner, carLight, lightMaterial } from './street.js';
import { thingMaterial, depthMaterial } from './look.js';

export const R = { first: 20, again: 80, afterCages: 2, cruise: 13, flee: 22, perHit: 1.5, corner: 15, wake: 46, turn: 7, time: 80, leave: 30, lost: 125, reach: 4.4, warn: 46, size: 1.2, roof: 2.9 };
const DX = [1, 0, -1, 0], DZ = [0, 1, 0, -1], LOW = -4, HIGH = 3;       // the crossings that have traffic
const $ = id => document.getElementById(id);

export function makeChase({ scene, W, P, J, fx, Sound, city, pitch, foe, foes, wasp, touch, rnd = Math.random }) {
  const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), S = V(), a = V(), b = V(), O = new THREE.Matrix4().makeScale(0, 0, 0);
  const one = (g, m) => { const q = new THREE.InstancedMesh(g, m, 1); q.frustumCulled = false; q.setMatrixAt(0, O); scene.add(q); return q; }, shape = runner();
  const body = one(shape, thingMaterial()); body.setColorAt(0, new THREE.Color(1, 1, 1)); const shine = one(carLight(6), lightMaterial()); shine.instanceMatrix = body.instanceMatrix; shine.renderOrder = 6;
  const dark = new THREE.InstancedMesh(shape, depthMaterial(), 1); dark.instanceMatrix = body.instanceMatrix; dark.frustumCulled = false; W.shadows.add(dark);
  const cells = new THREE.InstancedMesh(new THREE.OctahedronGeometry(.42, 1), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(1, .84, .42, '') }), 3); cells.frustumCulled = false; for (let i = 0; i < 3; i++) cells.setMatrixAt(i, O); scene.add(cells);
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(1.5, .7, 90, 10, 1, true).translate(0, 45, 0), new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(1, .30, .46, ''), transparent: true, opacity: .2, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending })); beam.frustumCulled = false; beam.visible = false; scene.add(beam);

  // state: '' nothing, 'cruise' has not noticed him, 'flee', 'leave' running for the edge, 'crash' stopping, 'wreck' stopped
  const T = { state: '', p: V(0, -99, 0), v: V(), top: V(0, -99, 0), pace: 0, foe: null, stopped: 0, missed: 0, siren: { on: false, p: V(), x: 0, z: 0 } }; W.siren = T.siren;
  let wait = R.first, clock = 0, left = 0, cross = [0, 0], dir = 0, next = 0, s = 0, yaw = 0, wob = 0, honk = 0, beat = -1;
  const mid = i => (i + .5) * pitch, inside = (i, j) => i >= LOW && i <= HIGH && j >= LOW && j <= HIGH, straight = pitch - 2 * R.turn, bend = () => next === dir ? 2 * R.turn : Math.PI * R.turn / 2;
  function choose() {                                                   // stay near him while it is a chase, get away from him when it is not
    let best = dir, score = Infinity; for (const k of [0, 1, 3]) { const d = (dir + k) % 4, i = cross[0] + DX[d], j = cross[1] + DZ[d]; if (!inside(i, j)) continue; const far = Math.hypot(mid(i) - P.p.x, mid(j) - P.p.z) / pitch, c = (T.state === 'leave' ? -far * 2 : Math.max(0, far - 1.3) * 2) + rnd() + (k ? .25 : 0); if (c < score) { score = c; best = d; } } next = best; }
  function at(q, o) {                                                   // along the street, then straight on or round the corner
    const x = mid(cross[0]), z = mid(cross[1]), r = R.turn; if (q <= straight) { yaw = Math.atan2(DX[dir], DZ[dir]); return o.set(x - DX[dir] * (r + straight - q), 0, z - DZ[dir] * (r + straight - q)); }
    const e = q - straight; if (next === dir) { yaw = Math.atan2(DX[dir], DZ[dir]); return o.set(x - DX[dir] * (r - e), 0, z - DZ[dir] * (r - e)); }
    const t = e / r, sin = Math.sin(t) * r, cos = (1 - Math.cos(t)) * r; yaw = Math.atan2(DX[dir] * Math.cos(t) + DX[next] * Math.sin(t), DZ[dir] * Math.cos(t) + DZ[next] * Math.sin(t)); return o.set(x - DX[dir] * r + DX[dir] * sin + DX[next] * cos, 0, z - DZ[dir] * r + DZ[dir] * sin + DZ[next] * cos); }
  const block = { soft: 1, x: 0, z: 0, x0: 0, x1: 0, z0: 0, z1: 0, y0: 0, y1: 0 }, unblock = () => { const i = W.all.indexOf(block); if (i >= 0) W.all.splice(i, 1); };
  function hide() { unblock(); T.state = ''; T.siren.on = false; T.pace = 0; T.p.y = T.top.y = -99; beam.visible = false; body.setMatrixAt(0, O); body.instanceMatrix.needsUpdate = true; for (let i = 0; i < 3; i++) cells.setMatrixAt(i, O); cells.instanceMatrix.needsUpdate = true; if (T.foe) { T.foe.hp = 0; T.foe = null; } $('truck').style.opacity = 0; }
  function start(near) {
    hide(); let best = null, score = Infinity; for (let i = LOW; i <= HIGH; i++) for (let j = LOW; j <= HIGH; j++) for (let d = 0; d < 4; d++) { if (!inside(i - DX[d], j - DZ[d])) continue; const x = mid(i) - DX[d] * pitch, z = mid(j) - DZ[d] * pitch, far = Math.hypot(x - P.p.x, z - P.p.z), to = Math.hypot(mid(i) - P.p.x, mid(j) - P.p.z); const c = Math.abs(far - (near || 100)) + (to < far ? 0 : 60) + rnd() * 12; if (c < score) { score = c; best = [i, j, d]; } }
    cross = [best[0], best[1]]; dir = best[2]; T.state = 'cruise'; choose(); s = 0; T.pace = R.cruise; left = R.time; wob = 0; at(0, T.p); T.top.copy(T.p).setY(R.roof);
    const f = T.foe = foe(T.p.x, R.roof, T.p.z, 1, false); Object.assign(f, { van: true, extra: true, side: true, hp: 3, rest: 9 }); f.home = T.top; for (let i = foes.length - 1; i >= 0; i--) if (foes[i].hp <= 0) foes.splice(i, 1); foes.push(f);
    Sound.play('honk'); fx.say('A Meridian truck is running with stolen light. Stop it.', 3.5);
  }
  function struck(cold) {                                               // the light it carried is his. Everything else is momentum
    const f = T.foe; if (!f) return; wob = 1; W.walkers.cheer(T.p, 46);
    if (f.hp > 0) { f.guard = 1; f.rest = 1.5; f.aim = 0; if (T.state === 'cruise') T.state = 'flee'; P.v.set(T.v.x * .95, 15, T.v.z * .95); Sound.play('skid'); fx.say(f.hp === 2 ? 'Two more. It has a gun on the roof.' : 'One more. It called for moths.', 3); if (f.hp === 1) for (let i = 0; i < 2; i++) wasp(T.top, T.top); return; }
    T.state = 'crash'; T.stopped++; T.foe = null; wait = R.again; $('truck').style.opacity = 0; Sound.play('skid'); fx.word('SKREEEE!', a.copy(T.p).setY(6), 1.3, '#ffd75e', .9); if (!J.life.today.includes('truck')) J.life.today.push('truck'); const first = city.trucks < 2; if (first) { city.trucks++; city.save(); }
    if (cold) fx.say('You stopped it, but the light burned too.', 4); else if (J.stage === 'done') fx.say(first ? 'Stopped. The next district will lend you one light more.' : 'Stopped. The street saw all of it.', 5); else { J.light++; J.lent++; fx.bolt(T.top, null, { life: .5, w: .2, split: 2 }); fx.say('Stopped. You have one light more than you came for.', 5); }
  }
  function crunch() { T.state = 'wreck'; T.siren.on = false; T.pace = 0; T.v.set(0, 0, 0); beam.visible = false; const l = DX[dir] ? 3.2 : 1.3, w = DX[dir] ? 1.3 : 3.2; Object.assign(block, { x: T.p.x, z: T.p.z, x0: T.p.x - l, x1: T.p.x + l, z0: T.p.z - w, z1: T.p.z + w, y1: 2.65 }); W.all.push(block); if (Math.abs(P.p.x - T.p.x) < l + .6 && Math.abs(P.p.z - T.p.z) < w + .6 && P.p.y < 2.7) { P.p.y = 2.75; P.v.y = Math.max(P.v.y, 9); if (P.mode === 'ground') P.mode = 'air'; } a.copy(T.p).setY(1.4); fx.word('KRUNCH!', b.copy(a).setY(5.4), 1.4, '#ff3f7f', 1); fx.ring(a, UP, 26, [1, .84, .42], .8); fx.burst(a, 70, 22, [1, .84, .5], 1.1); fx.shake(.5); Sound.play('boom'); W.walkers.cheer(T.p, 60); setTimeout(() => Sound.play('cheer'), 450); }

  function tick(dt, now) {
    clock = now; if (dt <= 0) return; const busy = J.cut > 0 || J.choosing;
    if (!T.state || T.state === 'wreck') { if (!busy && !J.rival.on && (J.stage === 'done' || J.stage === 'cages' && J.cages >= R.afterCages)) wait -= dt; if (T.state === 'wreck' && T.p.distanceTo(P.p) > 70) hide(); if (wait <= 0) { wait = R.again; start(); } if (!T.state) return; }
    if (T.foe && !foes.includes(T.foe)) { hide(); return; } if (T.foe && T.state !== 'leave' && (J.stage === 'boss' || J.stage === 'ship')) T.state = 'leave';
    if (!busy && T.state !== 'wreck') {
      const far = T.p.distanceTo(P.p); if (T.state === 'cruise' && far < R.wake) { T.state = 'flee'; Sound.play('honk'); } left -= dt; if (left <= 0 && (T.state === 'flee' || T.state === 'cruise')) { T.state = 'leave'; fx.say('It is getting away.', 3); }
      if (T.state === 'leave' && far > R.lost) { T.missed++; hide(); wait = R.again * .6; return; }
      // how fast: slower for a corner, slower again if he has fallen behind, never through somebody already in the crossing
      const hits = T.foe ? 3 - T.foe.hp : 0, toBend = straight - s; let want = T.state === 'crash' ? (s > 9 && s < straight - 9 ? 0 : 9) : T.state === 'cruise' ? R.cruise : T.state === 'leave' ? R.leave : far > 80 ? R.cruise : R.flee + hits * R.perHit;
      if (T.state !== 'crash' && next !== dir) want = Math.min(want, toBend > 0 ? Math.sqrt(R.corner ** 2 + 2 * 20 * toBend) : R.corner);
      const cx = mid(cross[0]), cz = mid(cross[1]); T.held = false; if (toBend > -1 && toBend < 26) for (const c of W.cars) { const z = c.lane.z + (c.along ? -1 : 1) * c.side * 3, x = c.along ? c.at : z, y = c.along ? z : c.at, reach = 5.4 + c.long / 2; if (c.along ? Math.abs(y - cz) < 4 && Math.abs(x - cx) < reach && (DZ[dir] || next !== dir) : Math.abs(x - cx) < 4 && Math.abs(y - cz) < reach && (DX[dir] || next !== dir)) { want = Math.min(want, Math.sqrt(Math.max(0, toBend) * 40)); T.held = true; } }
      T.pace += Math.max(-22 * dt, Math.min(9 * dt, want - T.pace)); s += T.pace * dt; const len = straight + bend(); if (s >= len) { s -= len; dir = next; cross = [cross[0] + DX[dir], cross[1] + DZ[dir]]; choose(); }
      a.copy(T.p); at(s, T.p); T.v.subVectors(T.p, a).divideScalar(dt); T.top.copy(T.p).setY(R.roof); wob = Math.max(0, wob - dt * .8);
      const g = T.siren; g.on = true; g.p.copy(T.p); g.x = mid(cross[0]); g.z = mid(cross[1]); g.far = toBend;
      if (T.state === 'crash' && T.pace < .3) crunch();
      if (T.state === 'flee' || T.state === 'leave') { if ((honk -= dt) <= 0 && far < 70) { honk = 2.4 + rnd() * 1.4; Sound.play('honk'); } }
      if (T.pace > 15 || T.state === 'crash') { b.set(Math.sin(yaw), 0, Math.cos(yaw)); if (rnd() < dt * 40) fx.dot(T.p.x - b.x * 3 + (rnd() - .5) * 2, .3, T.p.z - b.z * 3 + (rnd() - .5) * 2, (rnd() - .5) * 5, 2 + rnd() * 5, (rnd() - .5) * 5, .5, .5, [1, .68, .28], 1); }
      // in its way, or coming down on its roof
      const dx = P.p.x - T.p.x, dz = P.p.z - T.p.z, ahead = dx * b.set(Math.sin(yaw), 0, Math.cos(yaw)).x + dz * b.z, off = Math.abs(dx * b.z - dz * b.x);
      if (Math.abs(ahead) < 4 && off < 2) { if (P.p.y < 2 && T.pace > 8 && P.dashT <= 0) J.hurt(T.p); else if (T.foe && P.mode === 'air' && P.p.y >= 2 && P.p.y < 4.4 && P.v.y < 0 && P.dashT <= 0) { if (T.foe.guard > 0) { P.v.set(T.v.x, 12, T.v.z); Sound.play('tink'); } else J.smash(T.foe); } }
    }
    const step = Math.floor(clock * 12) / 12, live = T.foe ? T.foe.hp : 0; Q.setFromAxisAngle(UP, yaw + (T.state === 'wreck' ? .07 : Math.sin(clock * 11) * .16 * wob)).multiply(Q2.setFromAxisAngle(a.set(1, 0, 0), T.state === 'crash' ? .035 : T.pace > 16 ? -.012 : 0)); M.compose(a.copy(T.p).setY(T.state === 'wreck' ? -.08 : Math.abs(Math.sin(step * 17)) * .04 * Math.min(1, T.pace / 12)), Q, S.setScalar(R.size)); body.setMatrixAt(0, M); body.instanceMatrix.needsUpdate = true;
    for (let i = 0; i < 3; i++) { if (i < live) M.compose(b.set(0, 2.72, -.2 - i * .92).multiplyScalar(R.size).applyQuaternion(Q).add(a), Q2.setFromAxisAngle(UP, step * 3 + i), S.setScalar(R.size * (.9 + .12 * Math.sin(step * 9 + i)))); else M.copy(O); cells.setMatrixAt(i, M); } cells.instanceMatrix.needsUpdate = true;
    beam.visible = !!T.foe; beam.position.copy(T.top); beam.material.opacity = .17 + .05 * Math.sin(step * 6);
  }
  function hud(pin) { const el = $('truck'); if (!T.foe || J.cut > 0 || J.choosing) { el.style.opacity = 0; return; } pin(el, a.copy(T.top).setY(R.roof + 3.4), true); const m = `${'◆'.repeat(T.foe.hp)}${'◇'.repeat(3 - T.foe.hp)} ${Math.round(T.p.distanceTo(P.p))} m`; if (el.lastElementChild.textContent !== m) el.lastElementChild.textContent = m; }
  hide(); return Object.assign(T, { tick, hud, struck, start, reset() { hide(); wait = R.first; T.stopped = T.missed = 0; } });
}
