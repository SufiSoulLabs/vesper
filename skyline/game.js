import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { HERO } from './hero.js';
import { U, SUN, heroMaterial } from './look.js';
import { makeWorld, EDGE } from './world.js';

// ---------------------------------------------------------------- every number that decides how it feels
export const T = { run: 16, quick: 14, air: 3.2, jump: 17.5, gravity: 44, dive: 78, glideFall: 5, glideSpeed: 25, swoop: .85, climb: 21, wallJump: 17, rail: 32, drainTime: 1.7, launch: 42, launchMore: 62, coyote: .12, buffer: .3 };
const $ = id => document.getElementById(id), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = (r, dt) => 1 - Math.exp(-r * dt);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(pointer: coarse)').matches, UP = V(0, 1, 0), DOWN = V(0, -1, 0);
const gl = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' }); gl.outputColorSpace = THREE.LinearSRGBColorSpace; document.body.prepend(gl.domElement);
let ratio = Math.min(devicePixelRatio, touch ? 1.6 : 2); const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(62, 1, .3, 2600);
const size = () => { gl.setPixelRatio(ratio); gl.setSize(innerWidth, innerHeight); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }; addEventListener('resize', size); size();

let W, hero, mixer, bones = {}, acts = {}, current = '', state = 'title', time = 0, sayT = 0, stop = 0, trauma = 0, slow = .016;
const P = { p: V(), old: V(), show: V(), v: V(), mode: 'air', wall: null, n: V(), rail: null, t: 0, dir: 1, charge: 0, drain: null, fly: 0, land: 0, coyote: 0, buffer: 0, noRail: 0, noWall: 0, air: 0, lead: V(0, 0, -1), glide: false, roof: null, open: 0, top: 0 };
const C = { yaw: 0, pitch: .12, dist: 7, idle: 9, at: V(), fov: 62, pull: 0 }, held = {}, hit = {}, said = {}, stats = { drained: 0, climbs: 0, fast: 0, best: 0, launches: 0 };

// ---------------------------------------------------------------- input
const KEY = { KeyW: 'F', KeyS: 'B', KeyA: 'L', KeyD: 'R', Space: 'J', KeyE: 'E', ShiftLeft: 'E', ArrowLeft: 'cl', ArrowRight: 'cr', ArrowUp: 'F', ArrowDown: 'B' }, press = k => { if (!held[k]) hit[k] = 1; held[k] = 1; }, lift = k => { held[k] = 0; }, stick = { x: 0, y: 0 };
addEventListener('keydown', e => { const k = KEY[e.code]; if (state === 'play' && k) { e.preventDefault(); if (!e.repeat) press(k); } if (e.code === 'KeyR' && state === 'play') reset(); }); addEventListener('keyup', e => { const k = KEY[e.code]; if (k) lift(k); }); addEventListener('blur', () => { for (const k in held) held[k] = 0; });
const look = (dx, dy, k) => { if (!dx && !dy) return; C.yaw -= dx * k; C.pitch = clamp(C.pitch + dy * k, -1.1, 1.25); C.idle = 0; };
gl.domElement.addEventListener('mousedown', e => { if (state !== 'play' || touch) return; if (document.pointerLockElement !== gl.domElement) { try { gl.domElement.requestPointerLock()?.catch?.(() => {}); } catch {} drag = 1; } }); let drag = 0; addEventListener('mouseup', () => { drag = 0; });
let lockAt = 0; document.addEventListener('pointerlockchange', () => { lockAt = performance.now(); });   // browsers report a false jump as they capture the mouse
addEventListener('mousemove', e => { if (performance.now() - lockAt < 200 || Math.abs(e.movementX) + Math.abs(e.movementY) > 320) return; if (state === 'play' && (document.pointerLockElement === gl.domElement || drag)) look(e.movementX, e.movementY, .0026); });
let left = null, right = null; const knob = (x, y) => { $('knob').style.transform = `translate(${x * 40}px,${y * 40}px)`; };
gl.domElement.addEventListener('touchstart', e => { for (const t of e.changedTouches) if (t.clientX < innerWidth * .45 && !left) left = { id: t.identifier, x: t.clientX, y: t.clientY }; else if (!right) right = { id: t.identifier, x: t.clientX, y: t.clientY }; e.preventDefault(); }, { passive: false });
gl.domElement.addEventListener('touchmove', e => { for (const t of e.changedTouches) { if (left && t.identifier === left.id) { const x = (t.clientX - left.x) / 46, y = (t.clientY - left.y) / 46, l = Math.max(1, Math.hypot(x, y)); stick.x = x / l; stick.y = y / l; knob(stick.x, stick.y); } if (right && t.identifier === right.id) { look(t.clientX - right.x, t.clientY - right.y, .0062); right.x = t.clientX; right.y = t.clientY; } } e.preventDefault(); }, { passive: false });
for (const n of ['touchend', 'touchcancel']) gl.domElement.addEventListener(n, e => { for (const t of e.changedTouches) { if (left && t.identifier === left.id) { left = null; stick.x = stick.y = 0; knob(0, 0); } if (right && t.identifier === right.id) right = null; } });
for (const k of ['J', 'E']) { const b = $(k); b.addEventListener('pointerdown', e => { b.setPointerCapture(e.pointerId); b.classList.add('on'); press(k); e.preventDefault(); }); for (const n of ['pointerup', 'pointercancel']) b.addEventListener(n, () => { b.classList.remove('on'); lift(k); }); }

// ---------------------------------------------------------------- feedback
const shake = n => { trauma = Math.min(1, trauma + (calm ? 0 : n)); }, say = (t, s = 3.4) => { $('say').textContent = t; $('say').classList.add('on'); sayT = s; };
const MAX = 700, dots = { at: 0, p: new Float32Array(MAX * 3), v: new Float32Array(MAX * 3), life: new Float32Array(MAX), len: new Float32Array(MAX), c: new Float32Array(MAX * 3), s: new Float32Array(MAX), home: new Uint8Array(MAX) }, dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(dots.p, 3)); dg.setAttribute('tint', new THREE.BufferAttribute(dots.c, 3)); dg.setAttribute('size', new THREE.BufferAttribute(new Float32Array(MAX), 1));
const dust = new THREE.Points(dg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { px: { value: 1 } }, vertexShader: 'attribute vec3 tint; attribute float size; uniform float px; varying vec3 c; void main(){ c = tint; vec4 p = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * p; gl_PointSize = size * px / max(.5, -p.z); }', fragmentShader: 'varying vec3 c; void main(){ float d = length(gl_PointCoord - .5) * 2.; float a = pow(max(0., 1. - d), 2.2); gl_FragColor = vec4(c * a + a * a * a, a); }' })); dust.frustumCulled = false; scene.add(dust);
const GOLD = [1, .68, .28], HOT = [1, .88, .55], BLUE = [.35, .85, 1], PEACH = [.9, .55, .5];
function dot(x, y, z, vx, vy, vz, life, s, c, home = 0) { const i = dots.at = (dots.at + 1) % MAX; dots.p.set([x, y, z], i * 3); dots.v.set([vx, vy, vz], i * 3); dots.c.set(c, i * 3); dots.life[i] = dots.len[i] = life; dots.s[i] = s; dots.home[i] = home; }
const burst = (p, n, v, c, s = .5) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, u = Math.random() * 2 - .6, q = v * (.3 + Math.random()); dot(p.x, p.y + .4, p.z, Math.cos(a) * q, u * q * .6, Math.sin(a) * q, .3 + Math.random() * .5, s * (.6 + Math.random()), c); } };
const rings = []; for (let i = 0; i < 5; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(.86, 1, 48), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); m.visible = false; scene.add(m); rings.push({ m, t: 1 }); }
function ring(p, n, r, c, len = .55) { const q = rings.reduce((a, b) => a.t > b.t ? a : b); q.t = 0; q.r = r; q.len = len; q.m.position.copy(p).addScaledVector(n, .15); q.m.quaternion.setFromUnitVectors(V(0, 0, 1), n); q.m.material.color.setRGB(...c); q.m.visible = true; }
const LONG = 46, tail = { pts: Array.from({ length: LONG }, () => V()), g: new THREE.BufferGeometry(), a: new Float32Array(LONG * 6), k: new Float32Array(LONG * 2) }; { const ix = []; for (let i = 0; i < LONG - 1; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); for (let i = 0; i < LONG; i++) tail.k[i * 2] = tail.k[i * 2 + 1] = 1 - i / (LONG - 1); tail.g.setAttribute('position', new THREE.BufferAttribute(tail.a, 3)); tail.g.setAttribute('k', new THREE.BufferAttribute(tail.k, 1)); tail.g.setIndex(ix); }
const ribbon = new THREE.Mesh(tail.g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { a: { value: 0 } }, vertexShader: 'attribute float k; varying float q; void main(){ q = k; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }', fragmentShader: 'varying float q; uniform float a; void main(){ gl_FragColor = vec4(mix(vec3(.9, .22, .12), vec3(1., .7, .28), q) * q * q * a, 1.); }' })); ribbon.frustumCulled = false; scene.add(ribbon);
const shade = new THREE.Mesh(new THREE.CircleGeometry(1, 24).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x05030c, transparent: true, opacity: .55, depthWrite: false })); scene.add(shade);

// ---------------------------------------------------------------- moving
const RAD = .5, TALL = 1.9, tmp = V(), tmp2 = V(), wish = V();
const speed = () => P.v.length(), flat = () => Math.hypot(P.v.x, P.v.z);
function floorAt(x, y, z) { let h = 0; for (const b of W.all) if (x > b.x0 && x < b.x1 && z > b.z0 && z < b.z1 && b.y1 <= y + .6 && b.y1 > h) h = b.y1; return h; }
function reset() { P.p.set(W.home.x, W.home.h, W.home.z + 9); P.old.copy(P.p); P.show.copy(P.p); P.v.set(0, 0, 0); P.mode = 'ground'; P.rail = P.drain = P.wall = null; P.fly = 0; P.charge = 0; P.glide = false; P.lead.set(0, 0, -1); C.yaw = -.10; C.pitch = .02; for (const q of tail.pts) q.copy(P.p); }
function leave(mode) { P.mode = mode; P.rail = null; P.wall = null; P.air = 0; P.glide = false; }
function jump(v) { P.v.y = Math.max(v, P.v.y * .4 + v); P.buffer = 0; P.coyote = 0; leave('air'); Sound.play('jump'); }
const nearby = () => { if (P.mode === 'wall' && P.wall.i !== undefined) return P.wall; let best = null, d = 4; for (const b of W.solids) { const dx = Math.max(b.x0 - P.p.x, 0, P.p.x - b.x1), dz = Math.max(b.z0 - P.p.z, 0, P.p.z - b.z1), dy = Math.max(0, P.p.y - b.y1), q = Math.hypot(dx, dz) + dy; if (q < d) { d = q; best = b; } } return best; };
function launch() {
  const b = P.drain, k = P.charge; P.drain = null; b.on = 0; W.set(b); if (k < .12) { P.charge = 0; return; }
  cam.getWorldDirection(tmp); tmp.y = clamp(tmp.y + .42, .30, .95); if (P.mode === 'wall' && tmp.dot(P.n) < .25) tmp.addScaledVector(P.n, .6 - Math.min(0, tmp.dot(P.n))); tmp.normalize();
  leave('air'); P.v.copy(tmp).multiplyScalar(T.launch + T.launchMore * k); P.p.y += .3; P.fly = 1.5 * k + .5; P.power = k; P.noWall = .3; P.noRail = .5; stats.launches++; said.launch = 1; P.lead.set(tmp.x, 0, tmp.z).normalize();
  Sound.play('boom'); Sound.play('blast'); shake(.75 * k + .2); stop = calm ? 0 : .07; $('white').style.transition = 'none'; $('white').style.opacity = calm ? 0 : .35 * k; requestAnimationFrame(() => { $('white').style.transition = 'opacity .35s'; $('white').style.opacity = 0; }); ring(P.p, tmp, 13, HOT, .7); ring(P.p, UP, 22, GOLD, .8); burst(P.p, 70, 26, HOT, .9);
}
function step(dt) {
  const fx = -Math.sin(C.yaw), fz = -Math.cos(C.yaw), ix = (held.R ? 1 : 0) - (held.L ? 1 : 0) + stick.x, iy = (held.F ? 1 : 0) - (held.B ? 1 : 0) - stick.y; wish.set(fx * iy - fz * ix, 0, fz * iy + fx * ix); if (wish.length() > 1) wish.normalize(); const go = wish.length() > .15;
  P.buffer = hit.J ? T.buffer : P.buffer - dt; hit.J = 0; P.coyote = P.mode === 'ground' ? T.coyote : P.coyote - dt; P.noRail -= dt; P.noWall -= dt; P.land -= dt; P.fly -= dt; P.old.copy(P.p);
  if (go) said.run = 1;

  // drink a building: hold, and let go to launch
  if (P.drain) {
    const b = P.drain; if (held.E && P.charge < 1 && b.lit > 0) { const q = dt / T.drainTime; P.charge = Math.min(1, P.charge + q); b.lit = Math.max(0, b.lit - b.h * q); if (b.lit <= 0) P.charge = 1; b.on = 1; W.set(b); if (b.lit <= 0 || P.charge >= 1) { b.lit = 0; b.on = 0; W.set(b); stats.drained++; said.drain = 1; Sound.play('dark'); shake(.4); } }
    if (!held.E) launch(); else { P.v.multiplyScalar(1 - ease(16, dt)); P.p.y += P.mode === 'air' ? Math.sin(time * 3) * dt * .4 : 0; if (P.mode === 'ground') P.v.y = 0; return; }
  } else if (hit.E) { const b = nearby(); if (b && b.lit > b.h * .3) { P.drain = b; P.charge = 0; if (P.mode === 'rail') leave('air'); Sound.play('drain'); } else { Sound.play('empty'); say(b ? 'This one is already dark.' : 'Get close to a building.', 1.6); } } hit.E = 0;

  if (P.mode === 'rail') {
    const r = P.rail; r.at(P.t, tmp); r.at(clamp(P.t + .01 * P.dir, 0, 1), tmp2); tmp2.sub(tmp); if (tmp2.lengthSq() < 1e-9) tmp2.subVectors(r.B, r.A).multiplyScalar(P.dir); tmp2.normalize(); P.ride = clamp(P.ride + (-tmp2.y * 40 + (T.rail - P.ride) * .8) * dt, 18, 70); P.t += P.dir * P.ride * dt / r.len; r.at(clamp(P.t, 0, 1), P.p); P.v.copy(tmp2).multiplyScalar(P.ride); P.lead.set(tmp2.x, 0, tmp2.z).normalize(); said.rail = 1;
    if (Math.random() < .7) dot(P.p.x, P.p.y, P.p.z, -P.v.x * .3 + (Math.random() - .5) * 8, Math.random() * 8, -P.v.z * .3 + (Math.random() - .5) * 8, .4, .35, Math.random() < .5 ? BLUE : HOT);
    if (P.buffer > 0) { P.noRail = .5; const x = P.v.x, z = P.v.z; jump(T.jump * 1.1); P.v.x = x * 1.1; P.v.z = z * 1.1; } else if (P.t < 0 || P.t > 1) { P.noRail = .5; leave('air'); P.v.y = 9; }
    return;
  }
  if (P.mode === 'wall') {
    const b = P.wall, into = -wish.dot(P.n); tmp.copy(wish).addScaledVector(P.n, into); if (P.buffer > 0) { P.v.copy(P.n).multiplyScalar(T.wallJump).addScaledVector(tmp, 8); P.noWall = .28; P.lead.copy(P.n); P.p.addScaledVector(P.n, .1); jump(T.jump); return; }
    if (into < .1 && go || !go) { if (P.v.y > -7) P.v.y -= 30 * dt; if (into < -.3) { P.noWall = .2; leave('air'); return; } } else P.v.y = mix(P.v.y, T.climb, ease(9, dt));
    P.v.x = tmp.x * 11 - P.n.x * 2; P.v.z = tmp.z * 11 - P.n.z * 2; P.p.addScaledVector(P.v, dt); if (P.n.x) P.p.x = (P.n.x > 0 ? b.x1 : b.x0) + P.n.x * RAD; else P.p.z = (P.n.z > 0 ? b.z1 : b.z0) + P.n.z * RAD;
    const off = P.n.x ? P.p.z < b.z0 - .2 || P.p.z > b.z1 + .2 : P.p.x < b.x0 - .2 || P.p.x > b.x1 + .2;
    if (P.p.y >= b.y1 - .5) { P.p.y = b.y1 + .1; P.v.copy(P.n).multiplyScalar(-11); leave('air'); P.v.y = 11; P.noWall = .2; stats.climbs++; said.climb = 1; Sound.play('jump'); burst(P.p, 10, 5, PEACH, .4); } else if (off) { P.v.addScaledVector(tmp, 5); leave('air'); } else if (P.p.y < .02) { P.p.y = 0; leave('ground'); }
    return;
  }
  if (P.mode === 'ground') {
    const k = ease(go ? T.quick : 16, dt), keep = Math.max(T.run, Math.min(flat(), 40)), top = go ? mix(keep, T.run, ease(1.6, dt)) : 0; P.v.x = mix(P.v.x, wish.x * top, k); P.v.z = mix(P.v.z, wish.z * top, k); if (go) P.lead.lerp(wish, ease(16, dt)).normalize();
    if (P.buffer > 0) jump(T.jump); else { P.v.y = -2; }
  }
  if (P.mode === 'air') {
    P.air += dt; if (P.buffer > 0 && P.coyote > 0) jump(T.jump);
    P.glide = !!held.J && P.v.y < 3 && P.air > .22 && P.fly < .1; const s = flat();
    if (P.glide) {                                                    // opening the scarf turns falling speed into forward speed
      const y = P.v.y, to = mix(y, -T.glideFall, ease(y < -14 ? 3.4 : 7, dt)); let f = s + Math.max(0, to - y) * T.swoop * (y < -10 ? 1 : 0); f = f < T.glideSpeed ? mix(f, T.glideSpeed, ease(2.2, dt)) : mix(f, T.glideSpeed, ease(.16, dt)); f = Math.min(f, 74); P.v.y = to;
      if (go) P.lead.lerp(wish, ease(2.6, dt)).normalize(); P.v.x = P.lead.x * f; P.v.z = P.lead.z * f; if (P.air > 1.2) said.glide = 1; P.open = 1;
    } else {
      const g = P.fly > 0 ? 15 : P.v.y > 0 && !held.J ? T.gravity * 1.6 : P.v.y < 0 ? T.gravity * 1.12 : T.gravity; P.v.y = Math.max(P.v.y - g * dt, -T.dive); if (go) { const cap = Math.max(T.run, s); P.v.x = mix(P.v.x, wish.x * cap, ease(P.fly > 0 ? .9 : T.air, dt)); P.v.z = mix(P.v.z, wish.z * cap, ease(P.fly > 0 ? .9 : T.air, dt)); } if (s > 2) P.lead.set(P.v.x, 0, P.v.z).normalize();
    }
  }
  P.p.addScaledVector(P.v, dt); let ground = false; const fell = P.v.y;
  if (P.p.y <= 0) { P.p.y = 0; ground = true; P.roof = null; }
  for (const b of W.all) if (P.p.x > b.x0 - RAD && P.p.x < b.x1 + RAD && P.p.z > b.z0 - RAD && P.p.z < b.z1 + RAD && P.p.y < b.y1 && P.p.y + TALL > b.y0) {
    if (P.old.y >= b.y1 - .5 - Math.max(0, flat() - 20) * .03 && P.v.y <= 0) { P.p.y = b.y1; ground = true; P.roof = b; continue; }
    const d = [P.p.x - b.x0 + RAD, b.x1 + RAD - P.p.x, P.p.z - b.z0 + RAD, b.z1 + RAD - P.p.z], i = d.indexOf(Math.min(...d)); tmp.set(i === 0 ? -1 : i === 1 ? 1 : 0, 0, i === 2 ? -1 : i === 3 ? 1 : 0); P.p.addScaledVector(tmp, d[i]); const into = P.v.dot(tmp);
    if (!b.soft && into < 0 && P.noWall <= 0 && (go && -wish.dot(tmp) > .35 || into < -20)) { P.mode = 'wall'; P.wall = b; P.n.copy(tmp); P.rail = null; P.glide = false; P.fly = 0; P.v.set(0, clamp(-into * .55 + Math.max(0, P.v.y) * .5, 6, 34), 0); if (into < -20) { shake(.25); Sound.play('hit'); burst(P.p, 12, 8, PEACH, .4); } ground = false; return; }
    if (into < 0) P.v.addScaledVector(tmp, -into);
  }
  if (ground) { if (P.mode === 'air') { P.mode = 'ground'; P.glide = false; P.fly = 0; const hard = -fell; P.land = hard > 30 ? .38 : hard > 14 ? .14 : 0; Sound.play('land'); if (hard > 30) { shake(clamp(hard / 110, .2, .65)); ring(P.p, UP, 5 + hard * .12, GOLD); burst(P.p, 26, 13, GOLD, .6); Sound.play('hit'); } else burst(P.p, 5, 3, PEACH, .35); } P.v.y = 0; } else if (P.mode === 'ground') { leave('air'); P.v.y = Math.min(P.v.y, 0); }
  if (P.mode === 'air' && P.noRail <= 0 && P.v.y < 4) for (const r of W.rails) { tmp.subVectors(r.B, r.A); const t = clamp(tmp2.subVectors(P.p, r.A).dot(tmp) / (r.len * r.len), 0, 1); if (t < .015 || t > .985) continue; r.at(t, tmp2); const near = Math.hypot(P.p.x - tmp2.x, P.p.z - tmp2.z); if (near < 1.9 && P.p.y - tmp2.y < 1.2 && P.old.y - tmp2.y > -1.4) { const a = P.v.x * tmp.x + P.v.z * tmp.z; P.dir = a >= 0 ? 1 : -1; P.ride = Math.max(24, flat()); P.mode = 'rail'; P.rail = r; P.t = t; P.glide = false; P.fly = 0; Sound.play('hit'); shake(.15); burst(tmp2, 14, 8, BLUE, .5); break; } }
  const far = EDGE + 60; P.p.x = clamp(P.p.x, -far, far); P.p.z = clamp(P.p.z, -far, far);
}

// ---------------------------------------------------------------- Vesper
const basis = new THREE.Matrix4(), want = new THREE.Quaternion(), X = V(), Y = V(), Z = V(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), qc = new THREE.Quaternion(), hand = V(), wind = { A: [V(0, -1, 0), V(0, -1, 0), V(0, -1, 0)], B: [V(0, -1, 0), V(0, -1, 0), V(0, -1, 0)] };
function play(n, fade = .12) { if (current === n) return; const a = acts[n]; a.reset().fadeIn(fade).play(); if (current) acts[current].fadeOut(fade); current = n; }
function dress(dt) {
  const s = flat(), v = speed(); let a = 'idle', rate = 1;
  if (P.drain) a = 'drain'; else if (P.mode === 'rail') a = 'grind'; else if (P.mode === 'wall') { a = 'run'; rate = clamp(Math.abs(P.v.y) / 11, .3, 2.2) * (P.v.y < 0 ? 0 : 1); if (P.v.y < 1) a = 'crouch'; } else if (P.mode === 'ground') { a = P.land > 0 ? (P.land > .16 ? 'land' : 'crouch') : s > 1.5 ? 'run' : 'idle'; if (a === 'run') rate = clamp(s / 9.5, .5, 2.3); } else a = P.fly > 0 || (!P.glide && v > 48) ? 'fly' : P.glide ? 'glide' : P.v.y > 2 ? 'jump' : 'fall';
  play(a, a === 'land' ? .05 : .13); acts[a].timeScale = rate; mixer.update(dt);
  X.copy(P.lead); Y.copy(UP); if (P.mode === 'wall') { X.set(0, 1, 0); if (P.v.y < 1) { X.copy(P.n).negate(); Y.copy(UP); } else Y.copy(P.n); } else if (a === 'fly') { X.copy(P.v).normalize(); X.applyAxisAngle(tmp.crossVectors(X, UP).normalize(), .12); Y.crossVectors(tmp, X).normalize(); } else if (P.mode === 'rail') { X.copy(P.v).normalize(); Y.crossVectors(tmp.crossVectors(X, UP).normalize(), X); }
  if (P.drain) { cam.getWorldDirection(tmp); if (P.mode !== 'wall') X.set(tmp.x, 0, tmp.z).normalize(), Y.copy(UP); }
  Z.crossVectors(X, Y).normalize(); if (P.glide) { const turn = clamp(-Z.dot(wish), -1, 1); C.bank = mix(C.bank || 0, turn * .65, ease(5, dt)); Y.applyAxisAngle(X, -C.bank); Z.crossVectors(X, Y); } else C.bank = 0;
  basis.makeBasis(X, Y, Z); want.setFromRotationMatrix(basis); hero.quaternion.slerp(want, ease(P.mode === 'ground' ? 18 : 12, dt)); hero.position.copy(P.show); if (P.mode === 'wall' && P.v.y >= 1) hero.position.addScaledVector(P.n, -RAD); hero.updateWorldMatrix(true, true);
  // the scarf is cloth: each piece follows the wind, a little later than the one before
  tmp.copy(P.v).multiplyScalar(-.10); tmp.y -= 1 - Math.min(.9, v * .03); tmp.addScaledVector(P.lead, -.22);
  for (const k of 'AB') for (let i = 0; i < 3; i++) {
    const b = bones[`Sc${k}${i + 1}`], d = wind[k][i], w = Math.min(1, v / 26); tmp2.copy(tmp).normalize(); const f = Math.sin(time * (7 + v * .28) - i * 1.25 + (k === 'B' ? 1 : 0)) * (.10 + w * .20) * (.6 + i * .45); tmp2.addScaledVector(Z, f * .8).addScaledVector(UP, f * .55 + (k === 'B' ? .06 : 0)).normalize(); d.lerp(tmp2, ease(15 - i * 3.6, dt)).normalize();
    b.parent.getWorldQuaternion(qa); qb.copy(qa).multiply(b.userData.rest); X.set(0, 1, 0).applyQuaternion(qb); qc.setFromUnitVectors(X, d); b.quaternion.copy(qa.invert()).multiply(qc.multiply(qb)); b.updateWorldMatrix(false, true);
  }
  bones.R_Hand.getWorldPosition(hand); U.uPulse.value = P.drain ? .5 + .3 * Math.sin(time * 30) : clamp(P.charge * .5 + P.fly * .5, 0, .8);
}

// ---------------------------------------------------------------- camera
function rayBox(o, d, max) { let best = max; for (const b of W.all) { if (o.x < b.x0 - max || o.x > b.x1 + max || o.z < b.z0 - max || o.z > b.z1 + max) continue; let t0 = 0, t1 = best; for (const [a, v, lo, hi] of [[o.x, d.x, b.x0, b.x1], [o.y, d.y, b.y0, b.y1], [o.z, d.z, b.z0, b.z1]]) { if (Math.abs(v) < 1e-6) { if (a < lo || a > hi) { t1 = -1; break; } continue; } let p = (lo - a) / v, q = (hi - a) / v; if (p > q) [p, q] = [q, p]; t0 = Math.max(t0, p); t1 = Math.min(t1, q); } if (t1 > t0 && t0 > .01) best = Math.min(best, t0); } return best; }
function film(dt) {
  C.idle += dt; const v = speed(); if (held.cl) { C.yaw += 2.3 * dt; C.idle = 0; } if (held.cr) { C.yaw -= 2.3 * dt; C.idle = 0; }
  if (C.idle > 1.1 && v > 6 && P.mode !== 'wall' && !P.drain) { const to = Math.atan2(-P.v.x, -P.v.z); let d = (to - C.yaw + Math.PI * 3) % (Math.PI * 2) - Math.PI; if (Math.abs(d) < 2.4) C.yaw += d * ease(P.mode === 'rail' ? 2.4 : 1.3, dt); C.pitch = mix(C.pitch, P.mode === 'air' ? clamp(.12 - P.v.y * .006, -.1, .5) : P.mode === 'rail' ? .34 : .13, ease(1.1, dt)); }
  if (P.mode === 'wall' && C.idle > .5 && !P.drain) { const to = Math.atan2(P.n.x, P.n.z); let d = (to - C.yaw + Math.PI * 3) % (Math.PI * 2) - Math.PI; C.yaw += d * ease(2.2, dt); C.pitch = mix(C.pitch, -.62, ease(2.8, dt)); }
  C.pull = mix(C.pull, P.drain ? 1 : 0, ease(P.drain ? 3.2 : 6, dt)); const far = state === 'title' ? 3.5 : mix(5.4 + v * .022, 9.5, C.pull); C.at.lerp(tmp.copy(P.show).addScaledVector(P.v, calm ? 0 : .035).add(V(0, (P.mode === 'rail' ? 2.5 : 1.75) + C.pull * .8, 0)), ease(P.mode === 'air' ? 17 : 14, dt)); if (C.at.distanceTo(tmp) > 14) C.at.copy(tmp);
  const cp = Math.cos(C.pitch), d = V(Math.sin(C.yaw) * cp, Math.sin(C.pitch) + .02, Math.cos(C.yaw) * cp).normalize(), side = V(Math.cos(C.yaw), 0, -Math.sin(C.yaw)); const clear = rayBox(C.at, d, far + .6) - .6; C.dist = clear < C.dist ? Math.max(1.1, clear) : mix(C.dist, Math.max(1.1, clear), ease(5, dt)); cam.position.copy(C.at).addScaledVector(d, C.dist).addScaledVector(side, .5 * Math.min(1, C.dist / 5)); cam.position.y = Math.max(.35, cam.position.y);
  tmp2.copy(cam.position).addScaledVector(d, -10); cam.up.copy(UP); cam.lookAt(tmp2); if (state === 'title') { const w = innerWidth, h = innerHeight, tall = w < h; cam.setViewOffset(w, h, tall ? 0 : -w * .27, tall ? h * .16 : h * .03, w, h); } else if (cam.view) cam.clearViewOffset(); trauma = Math.max(0, trauma - dt * 1.6); const k = trauma * trauma; cam.rotateZ(((C.bank || 0) * .16) + k * .05 * Math.sin(time * 41)); cam.rotateX(k * .035 * Math.sin(time * 47)); cam.rotateY(k * .035 * Math.sin(time * 37)); cam.position.y += k * .25 * Math.sin(time * 53);
  C.fov = mix(C.fov, 62 + (calm ? 0 : clamp((v - 14) * .52, 0, 32)) + (innerWidth < innerHeight ? 12 : 0), ease(v > 50 ? 7 : 4, dt)); if (Math.abs(cam.fov - C.fov) > .02) { cam.fov = C.fov; cam.updateProjectionMatrix(); } $('fast').style.opacity = calm ? 0 : clamp((v - 38) / 60, 0, .55) * (.8 + .2 * Math.sin(time * 50)); U.uCam.value.copy(cam.position); Sound.wind(clamp((v - 14) / 70, 0, 1));
}
function effects(dt) {
  if (P.drain && P.charge < 1) { const b = P.drain; for (let i = 0; i < 7; i++) { const s = Math.random() < .5, x = s ? (Math.random() < .5 ? b.x0 : b.x1) : mix(b.x0, b.x1, Math.random()), z = s ? mix(b.z0, b.z1, Math.random()) : Math.random() < .5 ? b.z0 : b.z1; dot(x, clamp(b.lit + (Math.random() - .5) * 6, 0, b.h), z, (x - b.x) * .5, 6 + Math.random() * 10, (z - b.z) * .5, 1.1, 1.2, Math.random() < .6 ? GOLD : HOT, 1); } trauma = Math.max(trauma, calm ? 0 : .22 + P.charge * .22); }
  for (let i = 0; i < MAX; i++) { if (dots.life[i] <= 0) { dg.attributes.size.array[i] = 0; continue; } dots.life[i] -= dt; const j = i * 3, k = Math.max(0, dots.life[i] / dots.len[i]); if (dots.home[i]) { const u = (1 - k) ** 2 * 34 * dt; dots.p[j] += (hand.x - dots.p[j]) * Math.min(1, u); dots.p[j + 1] += (hand.y - dots.p[j + 1]) * Math.min(1, u); dots.p[j + 2] += (hand.z - dots.p[j + 2]) * Math.min(1, u); } else dots.v[j + 1] -= 14 * dt; for (let a = 0; a < 3; a++) dots.p[j + a] += dots.v[j + a] * dt * (dots.home[i] ? k : 1); dg.attributes.size.array[i] = dots.s[i] * k; } dg.attributes.position.needsUpdate = dg.attributes.size.needsUpdate = dg.attributes.tint.needsUpdate = true; dust.material.uniforms.px.value = innerHeight * ratio * .9;
  for (const q of rings) if (q.t < 1) { q.t += dt / q.len; const k = 1 - (1 - Math.min(1, q.t)) ** 3; q.m.scale.setScalar(Math.max(.01, q.r * k)); q.m.material.opacity = Math.max(0, 1 - q.t); q.m.visible = q.t < 1; }
  tail.pts.unshift(tail.pts.pop().copy(hand)); const w = .03 + clamp(speed() / 1200, 0, .05) + (P.fly > 0 ? .03 : 0); for (let i = 0; i < LONG; i++) { const p = tail.pts[i], q = tail.pts[Math.min(LONG - 1, i + 1)], o = tail.pts[Math.max(0, i - 1)]; X.subVectors(o, q); Y.subVectors(cam.position, p); Z.crossVectors(X, Y); if (Z.lengthSq() < 1e-9) Z.set(0, 1, 0); Z.normalize().multiplyScalar(w * (1 - i / LONG) * clamp((Y.length() - 3) / 6, 0, 1)); tail.a.set([p.x + Z.x, p.y + Z.y, p.z + Z.z, p.x - Z.x, p.y - Z.y, p.z - Z.z], i * 6); } tail.g.attributes.position.needsUpdate = true; ribbon.material.uniforms.a.value = clamp((speed() - 12) / 22, 0, .85);
  const f = floorAt(P.show.x, P.show.y, P.show.z), h = P.show.y - f; shade.position.set(P.show.x, f + .06, P.show.z); shade.scale.setScalar(clamp(.48 + h * .03, .48, 2.6)); shade.material.opacity = P.mode === 'wall' ? 0 : clamp(.6 - h * .006, .22, .6);
}

// ---------------------------------------------------------------- teach by doing: a line stays until you have done it
const LESSON = () => [['run', touch ? 'Left thumb runs. Right thumb looks.' : 'WASD to run. Move the mouse to look.'], ['glide', touch ? 'Leap off the roof. Hold JUMP to glide.' : 'Leap off the roof. Hold Space to glide.'], ['climb', 'Run straight into a building.'], ['drain', touch ? 'On any building: hold LIGHT.' : 'On any building: hold E.'], ['launch', 'Look at the sky. Let go.']]; let calmT = 0;
function teach(dt) { if (sayT > 0 && (sayT -= dt) <= 0) $('say').classList.remove('on'); const n = LESSON().find(l => !said[l[0]]); calmT += dt; if (P.drain && P.charge >= 1 && !said.launch) { if ($('say').textContent !== LESSON()[4][1]) say(LESSON()[4][1], 9); } else if (n && n[0] !== 'launch' && $('say').dataset.k !== n[0] && calmT > .7) { $('say').dataset.k = n[0]; say(n[1], 9); calmT = 0; } else if (!n && !said.all) { said.all = 1; say('The city is yours. Find the biggest tower.', 4); } }
let past = performance.now(), acc = 0, frames = 0;
function frame(now) {
  requestAnimationFrame(frame); let dt = Math.min(.05, (now - past) / 1000); past = now; time += dt; U.uTime.value = time;
  if (state === 'play') { slow = mix(slow, dt, .02); if (slow > .026 && ratio > 1 && time > 5) { ratio = Math.max(1, ratio - .3); slow = .016; size(); } }
  if (stop > 0) stop -= dt; else { acc += dt; let n = 0; while (acc >= 1 / 120) { if (state === 'play') step(1 / 120); acc -= 1 / 120; n++; } if (state === 'title') { C.yaw = -.55 + Math.sin(time * .15) * .12; C.pitch = -.12; } } P.show.lerpVectors(P.old, P.p, P.mode === 'rail' ? 1 : acc * 120); if (P.show.distanceTo(P.p) > 5) P.show.copy(P.p);
  W.tick(dt); dress(dt); film(dt); frames++; effects(dt); W.near(cam.position); if (state === 'play') { teach(dt); $('fill').style.transform = `scaleX(${P.charge})`; if (!P.drain) P.charge = Math.max(0, P.charge - dt * .8); $('bar').setAttribute('aria-valuenow', Math.round(P.charge * 100)); stats.fast = Math.max(stats.fast, speed()); Sound.heat(clamp(speed() / 50, 0, 1)); } gl.render(scene, cam);
}
async function boot() {
  await Promise.all([document.fonts.load('900 40px Display'), document.fonts.load('600 17px Body')]).catch(() => {}); W = makeWorld(scene);
  const b = atob(HERO), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); const g = await new GLTFLoader().parseAsync(u.buffer, ''), im = new Image(); im.src = 'face.webp'; await im.decode(); const map = new THREE.Texture(im); map.flipY = false; map.needsUpdate = true;
  hero = new THREE.Group(); hero.add(g.scene); g.scene.scale.setScalar(1.55); scene.add(hero); const skins = []; g.scene.traverse(o => { if (o.isSkinnedMesh) skins.push(o); if (o.isBone) { bones[o.name] = o; o.userData.rest = o.quaternion.clone(); } });
  for (const s of skins) { const G = s.geometry, si = G.attributes.skinIndex, sw = G.attributes.skinWeight, cl = new Float32Array(si.count); for (let i = 0; i < si.count; i++) { let w = 0; for (let k = 0; k < 4; k++) if (/^Sc[AB]/.test(s.skeleton.bones[si.getComponent(i, k)].name)) w += sw.getComponent(i, k); cl[i] = w > .05 ? 1 : 0; } G.setAttribute('cloth', new THREE.BufferAttribute(cl, 1)); const face = !s.geometry.attributes.color; s.material = heroMaterial(face ? 'face' : 'body', map); s.frustumCulled = false; const o = new THREE.SkinnedMesh(s.geometry, heroMaterial('ink')); o.bind(s.skeleton, s.bindMatrix); o.frustumCulled = false; s.parent.add(o); }
  for (const k of 'AB') bones[`Sc${k}1`].scale.setScalar(1.55); mixer = new THREE.AnimationMixer(g.scene); for (const c of g.animations) { c.tracks = c.tracks.filter(t => !/^Sc[AB]/.test(t.name)); acts[c.name] = mixer.clipAction(c); } reset(); P.lead.set(-.42, 0, .9).normalize(); C.at.copy(P.p); requestAnimationFrame(frame);
  $('keys').textContent = touch ? 'Best with sound on, phone held sideways.' : 'WASD, Space, E and the mouse. Best with sound on.'; $('go').disabled = false; $('go').textContent = 'START';
  $('go').onclick = () => { Sound.start(); state = 'play'; reset(); C.idle = 0; $('intro').hidden = true; $('hud').hidden = $('mute').hidden = false; $('pad').hidden = !touch; if (!touch) try { gl.domElement.requestPointerLock()?.catch?.(() => {}); } catch {} };
  $('mute').onclick = () => { $('mute').textContent = Sound.toggle() ? 'Sound on' : 'Sound off'; $('mute').blur(); };
}
window.vesper = { scene, cam, gl, get now() { return { state, frames, time, mode: P.mode, p: P.p.toArray().map(v => +v.toFixed(1)), v: +speed().toFixed(1), vy: +P.v.y.toFixed(1), glide: P.glide, fly: P.fly > 0, charge: +P.charge.toFixed(2), drain: !!P.drain, yaw: +C.yaw.toFixed(2), pitch: +C.pitch.toFixed(2), rails: W.rails.length, stats, calls: gl.info.render.calls, tris: gl.info.render.triangles }; }, aim(y, p) { C.yaw = y; C.pitch = p; C.idle = 0; }, put(x, y, z) { P.p.set(x, y, z); P.old.copy(P.p); P.mode = 'air'; P.v.set(0, 0, 0); C.at.copy(P.p); }, get world() { return { rails: W.rails.map(r => [r.A.toArray(), r.B.toArray()]), tower: W.tower, home: W.home }; } };
boot().catch(e => { console.error(e); $('go').textContent = 'COULD NOT START'; });
