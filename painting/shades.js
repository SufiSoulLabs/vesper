// What he takes comes back as him. Every light he drinks lets one shadow of himself out; beat it and it goes home into him as gold.
// The gold is the only counter there is. Heat is how far the comic has spread through the painting: it starts at a blow and dies away.
import * as THREE from 'three';
import { U, WET } from './look.js';
import { Cape } from './cape.js';
import { makeWarn } from './warn.js';

// every number that decides whether a shadow is fair. n is which shadow this is, 1 to 5
export const S = { lights: 5, light: .10, shade: .11, near: 7.5, reach: 3.3, hurt: 1.9, lock: .28, safe: 1.4, open: 1.6, slip: 9, guard: .9, cost: .035, cool: .20,
  hp: n => [0, 2, 3, 3, 4, 5][n], aim: n => 1.08 - .05 * n, rest: n => 2.6 - .22 * n, strike: n => 50 + 3 * n, time: .72, combo: n => n > 4 ? 3 : n > 3 ? 2 : 1, reads: n => n > 2, size: n => n > 4 ? 1.22 : 1 + .02 * n };
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), ease = (r, dt) => 1 - Math.exp(-r * dt), HOT = [1, .80, .42], ROSE = [1, .42, .34];

// ---- his own body and moves in ink, coming apart at the edges
function makeBody(scene, { root, skins, lite, clips }) {
  const u = { uAt: { value: V() }, uLeft: { value: 1 }, uAim: { value: 0 }, uHit: { value: 0 } }, uniforms = { ...U, ...u };
  const frag = `uniform vec3 uCam, uAt; uniform float uTime, uLeft, uAim, uHit; varying vec3 vN, vW, vB; varying float vE;
float h(vec3 p){ p = fract(p * .3183 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); } float n(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f); return mix(mix(mix(h(i), h(i + vec3(1, 0, 0)), f.x), mix(h(i + vec3(0, 1, 0)), h(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(h(i + vec3(0, 0, 1)), h(i + vec3(1, 0, 1)), f.x), mix(h(i + vec3(0, 1, 1)), h(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
void main(){ vec3 N = normalize(vN), V = normalize(uCam - vW); float v = 1. - abs(dot(N, V)), d = length(vW - uAt), q = n(vW * 7. - vec3(0., uTime * 1.2, 0.)) * .6 + n(vW * 19.) * .4; if (q < smoothstep(1.0, 2.4, d) * .50 + (1. - uLeft) * 1.05 - .03) discard;
  vec3 c = mix(vec3(.040, .022, .075), vec3(.98, .42, .34), smoothstep(.70, .97, v) * .75); c = mix(c, vec3(1., .86, .58), uAim * smoothstep(.55 - uAim * .35, .92, v)); c = mix(c, vec3(1., .95, .84), uHit); float g = uAim * .22 * v + uHit * .3; if (vE > .5) { c = mix(vec3(.96, .56, .44), vec3(1., .90, .60), uAim); g = .5; } float edge = smoothstep(.10, 0., q - (1. - uLeft) * 1.05) * step(uLeft, .98); c = mix(c, vec3(1., .74, .36), edge); gl_FragColor = vec4(c, g + edge * .5); }`;
  const skinned = eyes => new THREE.ShaderMaterial({ uniforms, vertexColors: eyes, side: THREE.DoubleSide, fragmentShader: frag, vertexShader: `#include <common>\n#include <skinning_pars_vertex>\nvarying vec3 vN, vW, vB; varying float vE; void main(){\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\n vB = position; vE = ${eyes ? 'step(.5, color.a) * step(color.a, .8) * step(1.08, position.y)' : '0.'}; vN = normalize(mat3(modelMatrix) * objectNormal); vec4 w = modelMatrix * vec4(transformed, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }` });
  const cloth = new THREE.ShaderMaterial({ uniforms, side: THREE.DoubleSide, fragmentShader: frag, vertexShader: 'varying vec3 vN, vW, vB; varying float vE; void main(){ vB = vec3(0.); vE = 0.; vN = normal; vW = position; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }' });
  const body = new THREE.Group(), copy = root.clone(true), bones = {}, old = []; copy.traverse(o => { if (o.isBone) bones[o.name] = o; if (o.isMesh) old.push(o); }); old.forEach(o => o.removeFromParent()); body.add(copy); scene.add(body);
  for (const b of skins[0].skeleton.bones) if (b.userData.rest) bones[b.name].quaternion.copy(b.userData.rest);
  for (const s of skins) { const face = !s.geometry.attributes.color, o = new THREE.SkinnedMesh(face ? s.geometry : lite, skinned(!face)); o.bind(new THREE.Skeleton(s.skeleton.bones.map(b => bones[b.name]), s.skeleton.boneInverses), s.bindMatrix); o.frustumCulled = false; copy.add(o); }
  const cape = new Cape(scene, bones, cloth), mixer = new THREE.AnimationMixer(copy), acts = {}; for (const c of clips) acts[c.name] = mixer.clipAction(c); let now = '', hold = 0;
  return { body, u, cape: cape.m, show(on) { body.visible = cape.m.visible = on; if (on) cape.fresh = 1; }, play(n, rate = 1, fade = .12) { const a = acts[n]; a.timeScale = rate; if (now === n) return; a.reset().fadeIn(fade).play(); if (now) acts[now].fadeOut(fade); now = n; },
    tick(dt, vel, floor, time, quick) { hold += dt; if (quick || hold >= 1 / 14) { mixer.update(hold); hold = 0; } body.updateWorldMatrix(true, true); cape.tick(dt, body.position, vel, V(-1, 0, 0).applyQuaternion(body.quaternion), Math.max(floor - body.position.y, -60), time); } };
}

export function makeShades({ scene, W, P, C, cam, Sound, touch, fx }) {
  const J = { gold: 0, taken: 0, beaten: 0, lost: 0, hurts: 0, n: 0, foe: null, heat: 0, spread: 0, met: {} }, a = V(), b = V(), d = V(), X = V(), Y = V(), Z = V(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), look = makeBody(scene, fx.body); look.show(false);
  const F = { p: V(), v: V(), face: V(0, 0, 1), mid: V(0, -999, 0), dir: V(), state: '', t: 0, hp: 0, rest: 0, guard: 0, turn: 0, left: 0, quick: false }, warn = makeWarn({ cam, colour: '#e8705a', ready: '#fff4e0', onNew: s => Sound.play('near', s) }), from = V(), to = V(), focus = V(0, -999, 0), fading = [];
  const line = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1).translate(0, 0, .5), new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false })); line.visible = false; line.frustumCulled = false; scene.add(line); WET.under.push(line);
  let wait = 0, clock = 0, next = false; const once = (k, words, s) => { if (J.met[k]) return; J.met[k] = 1; fx.say(words, s); }, me = o => o.copy(P.p).setY(P.p.y + 1), floor = (x, y, z) => fx.floor(x, y, z), sight = (p, q) => { b.subVectors(q, p); const n = b.length(); return fx.ray(p, b.divideScalar(n || 1), n) >= n - .01; };
  const go = s => { F.state = s; F.t = 0; }, chaos = (p, k) => { focus.copy(p); J.heat = Math.max(J.heat, k); };
  const spot = (o, side = 0) => { let y = C.yaw + side, r = 0; me(a); for (const k of [0, -side * 2, .9, -.9, 1.6, -1.6, 3.1]) { const w = C.yaw + side + k, n = Math.min(S.near, fx.ray(a, d.set(-Math.sin(w), 0, -Math.cos(w)), S.near + 1.5) - 1.5); if (n > r + 1) { r = n; y = w; } if (r > S.near - 1) break; }   /* the clearest way out, nearest to where he looks */
    r = Math.max(2, r); o.set(P.p.x - Math.sin(y) * r, 0, P.p.z - Math.cos(y) * r); const f = floor(o.x, P.p.y + 3, o.z); o.y = P.mode !== 'air' && Math.abs(f - P.p.y) < 5 ? f : P.mode === 'air' ? Math.max(f, P.p.y - .5) : Math.max(f, P.p.y + 1); return o; };

  J.reset = () => { Object.assign(J, { gold: 0, clean: 0, taken: 0, beaten: 0, lost: 0, hurts: 0, n: 0, foe: null, heat: 0, spread: 0 }); wait = 0; next = false; F.state = ''; look.show(false); line.visible = false; fading.length = 0; for (const g of W.groups) { g.lit = g.h; g.on = 0; W.set(g); } Sound.boss(false); };
  J.can = g => g.h > WET.H + 4 && g.lit > WET.H + 2;
  // one building, all of it: gold rises in him, and what he was before gets up
  J.take = g => { g.lit = WET.H; fading.push(g); if (J.lost > 0) J.lost = 0; if (J.foe || next || J.taken >= S.lights) return; J.taken++; next = true; wait = 3.4; if (J.taken === 1) fx.say('The water remembers who lived here.', 3); };
  function rise() {
    next = false; J.n = J.taken; J.foe = F; F.hp = S.hp(J.n); F.rest = 1.5; F.guard = 1; F.turn = Math.random() < .5 ? .5 : -.5; spot(to, .12); const f = floor(to.x, P.p.y + 3, to.z); if (P.p.y - f < 12) { to.y = f; from.copy(to).setY(f - 2.1); } else from.copy(P.p); F.p.copy(from); F.v.set(0, 0, 0); F.face.subVectors(P.p, to).setY(0).normalize(); look.u.uLeft.value = 0; look.body.scale.setScalar(S.size(J.n)); look.show(true); go('rise'); Sound.play('dark'); Sound.boss(J.n === S.lights ? 'boss' : false);
    fx.say(['', from.y < f ? 'Something is getting up out of your reflection.' : 'Something is stepping out of you.', 'Another one. It learned from the last.', 'This one has seen you dash.', 'It hits twice now.', 'This one has a name. Umbra.'][J.n], 4.5);
  }
  function hurt() {
    if (J.safe > 0 || P.dashT > 0) return; J.safe = S.safe; J.hurts++; if (J.lost < .1) J.lost += S.cost; d.subVectors(P.p, F.p).setY(0).normalize(); fx.leave(); P.drain = null; P.charge = 0; P.v.set(d.x * 15, 11, d.z * 15); chaos(me(a), .95); Sound.play('hurt'); fx.shake(.5); fx.freeze(.05); fx.word('OOF!', a.copy(P.p).setY(P.p.y + 2.6), .8, '#e8705a', .5); fx.burst(P.p, 26, 11, HOT, .6); once('hurt', touch ? 'When its edge glows, it is coming. Step aside or tap DASH.' : 'When its edge glows, it is coming. Step aside or press Shift.', 4.5);
  }
  J.alive = f => f === F && !!J.foe && F.state !== 'rise' && F.state !== 'home';
  function smash() {
    if (!J.alive(F) || F.guard > 0) return false; const known = S.reads(J.n) && P.dashT > 0 && F.state === 'follow' && !F.slipped;
    if (known) { F.slipped = true; F.guard = .35; X.copy(P.v).setY(0).normalize(); F.v.set(-X.z, .1, X.x).multiplyScalar(F.turn > 0 ? 30 : -30); go('slip'); P.aim = null; fx.refill(); Sound.play('dash'); once('slip', 'It knew. Hit it now, while it is off balance.', 3.5); return false; }
    F.hp--; F.slipped = false; F.guard = S.guard; F.left = 0; line.visible = false; look.u.uHit.value = 1; J.safe = Math.max(J.safe || 0, .5); const end = F.hp <= 0; chaos(F.mid, end ? 2.3 : 1.15); fx.freeze(end ? .10 : .06); fx.shake(end ? .6 : .36); fx.word(end ? 'SMASH!' : F.hp % 2 ? 'KRAK!' : 'POW!', a.copy(F.mid).add(d.set(-Math.cos(C.yaw), 0, Math.sin(C.yaw)).multiplyScalar(2.4)).setY(F.mid.y + 1.6), end ? 1.15 : .85, '#ff5b4a', .7);
    fx.ring(F.mid, UP, end ? 20 : 9, HOT, .6); fx.burst(F.mid, end ? 50 : 24, 15, HOT, .6); Sound.play('hit'); Sound.play(end ? 'boom' : 'blast'); d.copy(P.v).normalize(); P.dashT = 0; P.fly = 0; P.v.multiplyScalar(.3); P.v.y = 14; P.kick = 1; P.aim = null; fx.refill(); fx.flip(.45); fx.said('smash');
    if (end) { fx.slow(.7); go('home'); F.v.copy(d).multiplyScalar(5); J.beaten++; J.lost = 0; Sound.boss(false); } else { go('reel'); F.v.copy(d).multiplyScalar(24).setY(5); F.rest = .5 - .08 * J.n; } return true;   /* the stronger it is, the sooner it answers */
  }
  J.touch = () => { if (J.alive(F) && (P.dashT > 0 || P.v.lengthSq() > 34 * 34) && F.mid.distanceTo(me(a)) < S.reach) smash(); };
  J.blast = (p, r) => { if (J.alive(F) && F.mid.distanceTo(p) < r) smash(); }; J.smash = smash;
  J.pick = (p, dir) => { if (!J.alive(F) || F.guard > 0) return null; a.subVectors(F.mid, p).setY(F.mid.y - p.y - 1); const n = a.length(); return n < 46 && a.dot(dir) / n > .78 && sight(me(d).clone(), F.mid) ? F : null; };

  function move(dt) {
    F.t += dt; F.guard -= dt; F.rest -= dt; const far = F.mid.distanceTo(me(a)), n = J.n; F.quick = false; line.visible = false; look.u.uAim.value = 0;
    if (F.state === 'rise') { const k = Math.min(1, F.t / 1.9), e = k * k * (3 - 2 * k); F.p.lerpVectors(from, to, e); look.u.uLeft.value = Math.min(1, k * 1.5); F.face.lerp(d.subVectors(P.p, F.p).setY(0).normalize(), ease(6, dt)).normalize(); if (k >= 1) { go('follow'); once('fight', touch ? 'It is you, and what you took in. Look at it and tap DASH.' : 'It is you, and what you took in. Look at it and press Shift.', 5); } }
    else if (F.state === 'follow') {                                    // it keeps up with whatever he does, a little ahead and to one side
      spot(to, F.turn); a.subVectors(to, F.p); const l = a.length(); if (l > 130) { F.p.copy(to); F.v.set(0, 0, 0); } else F.v.lerp(a.setLength(Math.min(l * 2.4, 24 + P.v.length() * 1.15 + n)), ease(5, dt)); if (Math.random() < dt * .25) F.turn = -F.turn; F.face.lerp(d.subVectors(P.p, F.p).setY(0).normalize(), ease(8, dt)).normalize();
      if (F.rest <= 0 && F.guard <= 0 && far < 26 && far > 4 && warn.inView(F.mid, .9) && P.dashT <= 0 && sight(F.mid, me(d).clone())) { F.left = S.combo(n); go('aim'); Sound.play('aim'); }
    } else if (F.state === 'aim') { const T = F.again ? .62 : S.aim(n), k = F.t / T, locked = F.t > T - S.lock; F.v.multiplyScalar(1 - ease(7, dt)); if (P.v.length() > 20 && far > 9) F.v.addScaledVector(P.v, ease(5, dt) * .8); if (!locked) { F.dir.copy(me(a)).addScaledVector(P.v, .16 * Math.min(1, n / 3)).sub(F.mid).normalize(); F.face.copy(F.dir).setY(0).normalize(); } look.u.uAim.value = locked ? 1 : k * .7; if (far < 40) { focus.lerp(F.mid, ease(9, dt)); J.heat = Math.max(J.heat, .16 + k * .30); }
      line.visible = locked; line.position.copy(F.mid); line.lookAt(d.copy(F.mid).add(F.dir)); line.scale.set(.025, .025, 24); line.material.color.setRGB(1, .80, .55, ''); line.material.opacity = .6; if (F.t > T) { F.v.copy(F.dir).multiplyScalar(S.strike(n) + Math.max(0, P.v.dot(F.dir)) * .8); go('strike'); Sound.play('dash'); } }
    else if (F.state === 'strike') { F.quick = true; look.u.uAim.value = .6; focus.lerp(F.mid, ease(12, dt)); J.heat = Math.max(J.heat, .5); if (far < S.hurt) { hurt(); F.t = 9; } if (F.t > S.time) { F.v.multiplyScalar(.2); F.left--; F.again = F.left > 0; if (F.again) go('aim'); else { go('open'); F.rest = S.open + S.rest(n) + Math.random() * .6; } } }
    else if (F.state === 'open' || F.state === 'reel' || F.state === 'slip') { F.v.multiplyScalar(1 - ease(F.state === 'slip' ? 5 : 4, dt)); const f = floor(F.p.x, F.p.y + 1, F.p.z); if (F.p.y > f + .1 && F.state !== 'slip') F.v.y -= 16 * dt; if (F.t > (F.state === 'reel' ? .7 : S.open)) { F.slipped = false; go('follow'); } }
    else if (F.state === 'home') { const k = F.t / 1.5; F.v.multiplyScalar(1 - ease(3, dt)); look.u.uLeft.value = 1 - k; for (let i = 0; i < 4; i++) fx.dot(F.p.x + (Math.random() - .5) * 1.1, F.p.y + Math.random() * 1.9 * S.size(n), F.p.z + (Math.random() - .5) * 1.1, (Math.random() - .5) * 5, Math.random() * 5, (Math.random() - .5) * 5, .95, .8, HOT, 1); if (k >= 1) { J.foe = null; look.show(false); F.state = ''; F.mid.y = -999; fx.ring(P.p, UP, 14, HOT, .9); Sound.play('spring'); Sound.note(4 + n); fx.say(['', 'It was yours. It comes back as gold.', 'Heavier now. Draw out another.', 'He can feel it in his chest. Draw out another.', 'One more, if he dares.', 'There is no room left in him.'][n], 5); } return; }
    if (F.state === 'rise') return; F.p.addScaledVector(F.v, dt); const f = floor(F.p.x, F.p.y + 1.2, F.p.z); if (F.p.y < f) { F.p.y = f; F.v.y = Math.max(0, F.v.y); }
    for (const q of W.solids) if (F.p.x > q.x0 - .7 && F.p.x < q.x1 + .7 && F.p.z > q.z0 - .7 && F.p.z < q.z1 + .7 && F.p.y + 1.8 > q.y0 && F.p.y < q.y1 - .05) { if (F.state === 'strike' && F.t > .06) F.t = 9; const e = [F.p.x - q.x0 + .7, q.x1 + .7 - F.p.x, F.p.z - q.z0 + .7, q.z1 + .7 - F.p.z, q.y1 - F.p.y], i = e.indexOf(Math.min(...e)); if (i < 2) F.p.x += (i ? 1 : -1) * e[i]; else if (i < 4) F.p.z += (i === 3 ? 1 : -1) * e[i]; else F.p.y = q.y1; }
  }
  function pose(dt) {
    const s = F.state, size = S.size(J.n), v = F.v.length(), f = floor(F.p.x, F.p.y + .5, F.p.z), air = F.p.y > f + .4; F.mid.copy(F.p).setY(F.p.y + 1.05 * size); if (s === 'strike') { X.copy(F.dir); Z.crossVectors(X, UP).normalize(); Y.crossVectors(Z, X); } else { X.copy(F.face); Y.copy(UP); Z.crossVectors(X, Y).normalize(); } M.makeBasis(X, Y, Z); Q.setFromRotationMatrix(M); look.body.quaternion.slerp(Q, ease(14, dt)); look.body.position.copy(F.p);
    look.play(...(s === 'strike' ? ['fly', 1] : s === 'aim' ? ['crouch', 1] : s === 'reel' || s === 'home' ? ['fall', 1.2] : s === 'open' || s === 'slip' ? ['land', .5] : air ? v > 12 ? ['glide', 1] : ['air', 1] : v > 9 ? ['sprint', clamp(v / 11, .8, 2)] : v > 1.5 ? ['jog', 1] : ['rest', 1])); look.u.uAt.value.copy(F.mid); look.u.uHit.value = Math.max(0, look.u.uHit.value - dt * 7); look.tick(dt, s === 'rise' ? a.set(0, 0, 0) : F.v, air ? -60 : f, clock, F.quick);
  }
  J.tick = (dt, playing) => {
    clock += dt; J.safe = (J.safe || 0) - dt; for (let i = fading.length - 1; i >= 0; i--) { const g = fading[i]; g.lit -= dt * 22; if (g.lit < -9) { g.lit = -9; fading.splice(i, 1); } W.set(g); }
    if (next && playing && (wait -= dt) <= 0 && !P.drain && P.fly <= 0 && (P.v.length() < 42 || wait < -4)) rise(); if (J.foe && dt > 0) { move(dt); if (J.foe) pose(dt); if (P.mode === 'ground' && P.v.lengthSq() < 1 && !P.drain) P.lead.lerp(d.subVectors(F.p, P.p).setY(0).normalize(), ease(5, dt)).normalize(); }
    warn.show(J.foe && playing && (F.state === 'aim' || F.state === 'strike') ? [{ key: F, p: F.mid, heat: F.state === 'strike' ? 1 : F.t }] : [], dt);
    // the comic runs out from the blow at once, and leaves slowly
    J.heat = Math.max(0, J.heat - dt * S.cool * (J.heat > 1 ? 2.2 : 1)); J.spread += (J.heat - J.spread) * ease(J.heat > J.spread ? 7 : 1.6, dt); if (J.foe && F.state !== 'aim') focus.lerp(F.mid, ease(1.5, dt)); d.subVectors(focus, cam.position); if (d.length() < 5) d.setLength(5); U.uHot.value.set(cam.position.x + d.x, cam.position.y + d.y, cam.position.z + d.z, J.spread > .02 ? J.spread : 0);
    const want = Math.max(.001, J.taken * S.light + J.beaten * S.shade), own = Math.max(0, J.beaten * (S.light + S.shade) - J.lost * 3); J.clean = (J.clean || 0) + (own - (J.clean || 0)) * ease(1.6, dt); U.uClean.value = J.clean;   /* red rises when he takes it in, spreads down when he is hit, and turns to gold when he wins */ J.gold += (want - J.gold) * ease(1.3, dt); U.uGold.value = Math.max(.001, J.gold); Sound.heat(J.foe ? .85 : J.spread > .3 ? .7 : 0);
  };
  Object.assign(J, { F, look, S, warn }); return J;
}
