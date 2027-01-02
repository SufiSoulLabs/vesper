// One person with everything connected: any file from hero/person.sh, walking, fighting, feeling, looking and touching. One call instead of an afternoon of wiring.
//   const noor = await makePerson(scene, 'people/noor.glb', { paint: kind => material });      kind: 'body' or 'ink' (the outline: the same mesh drawn a little larger, inside out. Leave paint out for a plain one)
//   noor.play('run', { rate: 1.2 });   noor.play('cross', { once: true, fade: .06, from: 0 });   noor.playing('cross') is true until it is over
//   every picture, after noor.at (her feet) and noor.lead (where she faces, flat) are set:   noor.tick(dt, { look: point or null, mood: { warm: .4 }, hit: { foe: other person, air: false }, lean, run: true })
//     how fast she may go: noor.pace('jog') in metres a second. Play it at rate speed / pace, and her feet do not slide
//     hit: her blow is bent so that it lands on this foe (meet.js). The name of the move says what it is meant for, see AIMS there. run: the standing foot stays where it is
//     ground: (x, z) => height, and both feet stand on the slope or the stair. noor.at is still yours to put on it
//   two who touch:  const t = hold(a, b, list)  from library/motion/folk.json, then t.tick(second, dt) in place of both their ticks
//   just before drawing, for everybody:   noor.seen(cam, 115)      not drawn while she is behind the camera or further away than that. three.js never does this for people by itself
// Order matters: every part takes its own turn off before the recording is played, last one first. That is why this file exists.
import * as THREE from 'three';
import { GLTFLoader } from './vendor/GLTFLoader.js';
import { Alive } from './alive.js'; import { Blend } from './blend.js'; import { Meet, Plant } from './meet.js'; import { Mood } from './mood.js'; import { Eyes } from './eyes.js'; import { Touch } from './touch.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), basis = new THREE.Matrix4(), side = V(), fwd = V(), top = V(), seen = V(), ahead = V(), files = {};
export const NAMES = { Hip: 'pelvis', Spine1: 'spine_02', Spine2: 'spine_03', Neck: 'neck_01', Head: 'Head' };
for (const s of 'LR') for (const [a, b] of Object.entries({ Upperarm: 'upperarm', Forearm: 'lowerarm', Hand: 'hand', Thigh: 'thigh', Calf: 'calf', Foot: 'foot' })) NAMES[`${s}_${a}`] = `${b}_${s.toLowerCase()}`;
const plain = kind => kind === 'ink' ? null : new THREE.MeshLambertMaterial({ vertexColors: true });
export async function makePerson(scene, url, { paint = plain, size = 1 } = {}) {
  const buffer = await (files[url] ||= fetch(url).then(r => { if (!r.ok) throw Error(`${r.status} ${url}`); return r.arrayBuffer(); })), g = await new GLTFLoader().parseAsync(buffer.slice(0), '');   // two of the same: one download
  const group = new THREE.Group(), all = {}, bones = {}, acts = {}, mesh = g.scene.getObjectByProperty('isSkinnedMesh', true); g.scene.rotation.y = Math.PI / 2; group.add(g.scene); group.scale.setScalar(size); scene.add(group);   // the files look along z, every other part wants x
  g.scene.traverse(o => { all[o.name] = o; o.frustumCulled = false; }); for (const k in NAMES) bones[k] = all[NAMES[k]]; mesh.material = paint('body');
  const ink = paint('ink'); if (ink) { const o = new THREE.SkinnedMesh(mesh.geometry, ink); o.bind(mesh.skeleton, mesh.bindMatrix); o.frustumCulled = false; o.morphTargetInfluences = mesh.morphTargetInfluences; o.morphTargetDictionary = mesh.morphTargetDictionary; mesh.parent.add(o); }
  // a recorded walk goes somewhere: 1.4 m in a second, and then it jumps back to begin again. The game moves her, so her walk stays on the spot and only keeps its sway
  for (const c of g.animations) if (/^walk/.test(c.name)) { const k = c.tracks.find(t => t.name === 'pelvis.position'); if (!k) continue; const n = k.times.length, v = k.values, t = k.times; for (const a of [0, 1, 2]) { const go = v[(n - 1) * 3 + a] - v[a], from = (t[n - 1] - t[0]) || 1; for (let i = 0; i < n; i++) v[i * 3 + a] -= go * (t[i] - t[0]) / from; } }
  const mixer = new THREE.AnimationMixer(g.scene), moving = mesh.skeleton.bones.filter(b => !/_Eye$/.test(b.name)); for (const c of g.animations) acts[c.name] = mixer.clipAction(c);
  const alive = new Alive(group, bones), meet = new Meet(group, bones), plant = new Plant(meet, group, bones), blend = new Blend(moving, g.animations), eyes = new Eyes(all, V(0, 0, 1), UP), mood = new Mood(mesh);
  const who = { url, group, mesh, ink, bones, all, acts, mixer, alive, meet, plant, blend, eyes, mood, at: V(), lead: V(1, 0, 0), tilt: V(0, 1, 0), now: '', once: false, t: 0, body: group, bone: n => bones[n] || all[n], held: g.scene.userData.moves, v: V() };
  const head = who.head = (out = V()) => out.setFromMatrixPosition(bones.Head.matrixWorld).addScaledVector(UP, .08);
  who.play = (n, { once = false, fade = .16, rate = 1, from = 0, again = once } = {}) => {
    const a = acts[n]; if (!a) throw Error(`${url} has no move "${n}": name it in "acts" in hero/folk.py`); a.timeScale = rate; if (who.now === n && !again) return who; who.off(); if (who.now) acts[who.now].stop();
    a.reset().play(); a.time = from; a.timeScale = rate; a.setLoop(once ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); a.clampWhenFinished = true; who.now = n; who.once = once; who.t = from; blend.into(fade); return who; };
  who.long = n => acts[n].getClip().duration; who.playing = n => who.now === n && (!who.once || who.t < who.long(n) - .02);
  // how many metres a second this move is made for: play it at rate speed / noor.pace('jog') and no foot slides. Measured on the foot that is down. Ask once, before the game starts
  const paces = {}; who.pace = n => { if (paces[n] !== undefined) return paces[n]; const was = who.now, t = who.t, once = who.once, l = acts[n].getClip().duration, N = 48, x = { L: [], R: [] }, q = V(); who.off(); if (was) acts[was].stop(); const a = acts[n].reset().play(); a.timeScale = 1; group.position.set(0, 0, 0); group.quaternion.identity();
    for (let i = 0; i < N; i++) { a.time = l * i / N; mixer.update(0); group.updateMatrixWorld(true); for (const s of 'LR') { q.setFromMatrixPosition(bones[s + '_Foot'].matrixWorld); x[s].push([q.x, q.y]); } } const v = []; for (const s of 'LR') { const low = Math.min(...x[s].map(p => p[1])); for (let i = 1; i < N; i++) if (x[s][i][1] < low + .075 * size && x[s][i - 1][1] < low + .075 * size && Math.abs(x[s][i][0]) < .3 * size) v.push((x[s][i - 1][0] - x[s][i][0]) * N / l); } v.sort((a, b) => a - b);
    a.stop(); who.now = ''; if (was) { who.play(was, { once, from: t, fade: 0 }); } return paces[n] = Math.max(.05, v[v.length >> 1] || 0); };
  who.off = () => { meet.before(); alive.before(); blend.before(); };                       // last on, first off
  who.place = () => { fwd.copy(who.lead); top.copy(who.tilt).normalize(); fwd.addScaledVector(top, -fwd.dot(top)).normalize(); side.crossVectors(fwd, top); group.quaternion.setFromRotationMatrix(basis.makeBasis(fwd, top, side)); group.position.copy(who.at); };   // tilt: the way up for him, on a slope or in the air
  who.tick = (dt, { look = null, mood: feel = { warm: .4 }, hit = null, run = false, sway = 1, give = .8, ground = null } = {}) => {
    who.off(); mixer.update(dt); who.t += dt * acts[who.now].timeScale; who.place(); blend.after(dt); group.updateMatrixWorld(true); alive.after(dt, group.quaternion, { look, from: look && head(), sway, give }); group.updateMatrixWorld(true);
    if (hit) { meet.after(who.now, who.t, hit.foe, hit.to || who.lead, !hit.air); who.at.copy(group.position); } else meet.move = ''; plant.tick(dt, !!run, ground); eyes.after(dt, look, bones.Head); mood.tick(dt, feel); };
  // what touches the ground: the ends and sides of both shoes, found once on the standing body, each on the bone that carries it
  const p = mesh.geometry.attributes.position, bi = mesh.geometry.attributes.skinIndex, bw = mesh.geometry.attributes.skinWeight, inv = new THREE.Matrix4(); for (const [q, sgn] of [[plant.legs[0], 'r'], [plant.legs[1], 'l']]) { const best = {}; for (let i = 0; i < p.count; i++) if (p.getY(i) < .014) { let k = 0; for (let c = 1; c < 4; c++) if (bw.getComponent(i, c) > bw.getComponent(i, k)) k = c; const n = bi.getComponent(i, k), o = mesh.skeleton.bones[n]; if (!o.name.endsWith('_' + sgn)) continue;
    for (const [name, v] of [['toe', p.getZ(i)], ['heel', -p.getZ(i)], ['in', p.getX(i)], ['out', -p.getX(i)], ['ball', -Math.abs(p.getZ(i) - .09)], ['arch', -Math.abs(p.getZ(i) - .03)], ['front', -Math.abs(p.getZ(i) - .14)]]) if (!best[name] || v > best[name][0]) best[name] = [v, i, n]; }
    q.soles = Object.values(best).map(([, i, n]) => [mesh.skeleton.bones[n], V().fromBufferAttribute(p, i).applyMatrix4(mesh.bindMatrix).applyMatrix4(inv.copy(mesh.skeleton.boneInverses[n]))]); }
  who.show = v => { group.visible = v; }; who.seen = (cam, far = 115) => { const d = seen.copy(who.at).sub(cam.position), on = d.length() < far && d.dot(cam.getWorldDirection(ahead)) > -5 * size; mesh.visible = on; if (who.ink) who.ink.visible = on; return on; }; return who;
}
// Two who were recorded together. mid: the point between them, yaw: which way the pair is turned
export function hold(a, b, list, mid = V(), yaw = 0) {
  for (const w of [a, b]) w.off(); const own = [a.meet, b.meet], touch = new Touch(a, b, list); a.play(a.now); for (const w of [a, b]) w.acts[w.now].timeScale = 0;
  return { a, b, mid, touch, tick(t, dt, feel = {}) { touch.before(); for (const w of [a, b]) { w.off(); w.acts[w.now].time = Math.min(t, w.long(w.now) - .01); w.mixer.update(1e-5); w.group.position.copy(this.mid); w.group.rotation.set(0, yaw, 0); w.blend.after(dt); w.group.updateMatrixWorld(true); } touch.after(t, dt);
    for (const w of [a, b]) { w.group.updateMatrixWorld(true); w.eyes.after(dt, (w === a ? b : a).head(), w.bones.Head); w.mood.tick(dt, feel[w === a ? 'a' : 'b'] || { warm: .6 }); w.at.setFromMatrixPosition(w.bones.Hip.matrixWorld).setY(this.mid.y); } }, end() { touch.before(); [a.meet, b.meet] = own; } };   /* the touch has its own arm solver: afterwards each gets theirs back, or what bends an arm later is never undone */
}
