// Drawn lightning: a jagged ribbon in three plates (ink, colour, white), redrawn fourteen times a second, never smooth.
// The idea of growing a strike along its length and splitting off branches comes from Lightning-VFX by Sahil K (MIT). The drawing is ours.
import * as THREE from 'three';
const V = () => new THREE.Vector3(), MAX = 18, SEG = 11, PLATES = 3, PER = (SEG + 1) * 2 * PLATES;

export function makeBolts(scene) {
  const n = MAX * PER, pos = new Float32Array(n * 3), col = new Float32Array(n * 4), ix = [];
  for (let b = 0; b < MAX; b++) for (let k = 0; k < PLATES; k++) for (let i = 0; i < SEG; i++) { const o = b * PER + k * (SEG + 1) * 2 + i * 2; ix.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('ink', new THREE.BufferAttribute(col, 4)); g.setIndex(ix);
  const mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: 'attribute vec4 ink; varying vec4 c; void main(){ c = ink; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }', fragmentShader: 'varying vec4 c; void main(){ gl_FragColor = c; }' })); mesh.frustumCulled = false; mesh.visible = false; scene.add(mesh);
  const all = Array.from({ length: MAX }, () => ({ t: 1, life: 0, a: V(), b: V(), from: null, to: null, w: 1, c: [1, .8, .3], pts: Array.from({ length: SEG + 1 }, V), wob: 1 })), dir = V(), s = V(), u = V(), eye = V(), side = V(), p = V(); let beat = 0;
  const INK = [.05, .04, .12];

  function draw(q) {                                                    // new corners every drawing: big in the middle, pinned at both ends
    if (q.from) q.a.copy(q.from); if (q.to) q.b.copy(q.to); dir.subVectors(q.b, q.a); const l = dir.length() || .01; dir.divideScalar(l); s.set(dir.y, dir.z, dir.x).cross(dir).normalize(); u.crossVectors(dir, s); const j = Math.min(2.2, l * .085) * q.wob;
    for (let i = 0; i <= SEG; i++) { const k = i / SEG, e = Math.sin(Math.min(1, k * 1.15) * Math.PI) * .75 + (i && i < SEG ? .25 : 0), f = i % 2 ? 1 : -1; q.pts[i].lerpVectors(q.a, q.b, k + (i && i < SEG ? (Math.random() - .5) * .07 : 0)).addScaledVector(s, (f * (.35 + Math.random() * .65)) * j * e).addScaledVector(u, (Math.random() - .5) * 1.4 * j * e); }
  }
  function strike(from, to, { life = .3, w = .16, c = [1, .80, .28], live = false, wob = 1, split = 0 } = {}) {
    const q = all.reduce((a, b) => a.life - a.t < b.life - b.t ? a : b); q.t = 0; q.life = life; q.w = w; q.c = c; q.wob = wob; q.from = live ? from : null; q.to = live ? to : null; q.a.copy(from); q.b.copy(to); draw(q);
    for (let i = 0; i < split; i++) { const at = q.pts[2 + Math.floor(Math.random() * (SEG - 4))], len = from.distanceTo(to) * (.18 + Math.random() * .22); p.set(Math.random() - .5, Math.random() - .6, Math.random() - .5).setLength(len).add(at); strike(at.clone(), p.clone(), { life: life * .7, w: w * .55, c, wob: 1.2 }); }
  }
  function tick(dt, cam) {
    beat += dt; const fresh = beat > 1 / 14; if (fresh) beat = 0; let any = false; eye.copy(cam.position);
    for (let b = 0; b < MAX; b++) { const q = all[b]; q.t += dt; const on = q.t < q.life; if (on) { any = true; if (fresh) draw(q); }
      const grow = Math.min(1, q.t / .05), dying = Math.max(0, (q.t / q.life - .45) / .55);
      for (let k = 0; k < PLATES; k++) for (let i = 0; i <= SEG; i++) { const o = b * PER + (k * (SEG + 1) + i) * 2, m = i / SEG;
        if (!on) { pos.fill(0, o * 3, o * 3 + 6); continue; }
        const at = q.pts[Math.min(i, Math.ceil(SEG * grow))], nx = q.pts[Math.min(SEG, i + 1)], pr = q.pts[Math.max(0, i - 1)]; side.subVectors(nx, pr).cross(p.subVectors(eye, at)).normalize(); const far = eye.distanceTo(at), near = Math.max(.12, Math.min(3.2, far / 14)) * Math.min(1, Math.max(0, (far - 1.2) / 2)), w = q.w * near * (1 - dying) * (.45 + .75 * Math.sin(Math.PI * Math.min(1, m * .8 + .18))) * [2.6, 1.45, .55][k] * (i === SEG ? .15 : 1); p.setLength(k * .06 * near).add(at);
        for (const f of [-1, 1]) { const z = o + (f > 0 ? 1 : 0); pos[z * 3] = p.x + side.x * w * f; pos[z * 3 + 1] = p.y + side.y * w * f; pos[z * 3 + 2] = p.z + side.z * w * f; const c = k === 0 ? INK : k === 1 ? q.c : [1, 1, .94]; col.set(c, z * 4); col[z * 4 + 3] = k ? .9 : 0; } } }
    mesh.visible = any; if (any) { g.attributes.position.needsUpdate = true; g.attributes.ink.needsUpdate = true; }
  }
  return { strike, tick, clear: () => { for (const q of all) q.life = 0; } };
}
