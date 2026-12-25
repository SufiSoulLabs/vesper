// The only counter there is, and it is in the sky: one star for every building he has given back. They stand in an arch over the city, low ones first, and the stone at the top is missing.
// That place is his. When he gets there, gold runs down both sides of it. `ARCH` in cape-scene.js is the shape, `makeStars` draws it, `lookout` finds a place to see all of it. It is as far away as the sky, so the water shows it too.
import * as THREE from 'three';
import { ARCH, HIS, across as at } from './cape-scene.js';
const ORDER = [0, 9, 1, 8, 2, 7, 3, 6, 4];
// open water with nothing in front of the arch, and the city low under it
export function lookout(H, ray, floor, wires) {
  const p = new THREE.Vector3(), q = new THREE.Vector3(), dirs = ARCH.map(a => at(...a)), low = [-.62, -.45, -.3, -.15, 0, .15, .3, .45, .62].map(a => at(a, .045)); let best = null, top = -1;
  for (let x = -300; x <= 300; x += 15) for (let z = -300; z <= 300; z += 15) { p.set(x, H + 1.2, z); if (floor(x, H + 90, z) > H + .2) continue; let v = 0; for (const d of dirs) if (ray(p, d, 420) > 419) v += 10; else if ((v -= 12) < -20) break; if (v < 60) continue; for (const w of wires) for (let i = 0; i <= 8; i++) { w.at(i / 8, q); if (q.sub(p).length() < 90 && q.normalize().dot(dirs[HIS]) > .55) v -= 6; } for (const d of low) { const l = ray(p, d, 420); v += l < 14 ? -4 : l < 60 ? .5 : l < 330 ? 1.6 : 0; } if (v > top) { top = v; best = p.clone().setY(H); } }
  return best;
}
export function makeStars(scene) {
  const P = [], D = [], I = [], add = (dir, u, v, a, b, id, seed) => { P.push(dir.x, dir.y, dir.z); D.push(u, v, a, b, id, seed); }, up = new THREE.Vector3(0, 1, 0), r = new THREE.Vector3(), t = new THREE.Vector3(), p = new THREE.Vector3(), quad = n => I.push(n, n + 1, n + 2, n + 2, n + 1, n + 3);
  ARCH.forEach(([a, y], k) => { if (k === HIS) return; const c = at(a, y), size = [.062, .052, .070, .056, .061, 0, .067, .055, .063, .057][k]; r.crossVectors(c, up).normalize(); t.crossVectors(r, c); const n = P.length / 3; for (const v of [-1, 1]) for (const u of [-1, 1]) add(p.copy(c).addScaledVector(r, u * size).addScaledVector(t, v * size), u, v, 0, 0, ORDER.indexOf(k), k * 1.7); quad(n); });
  const line = new THREE.CatmullRomCurve3(ARCH.map(([a, y]) => at(a, y))), N = 72;
  for (let i = 0; i <= N; i++) { const k = i / N, c = line.getPoint(k).normalize(); line.getTangent(k, t); r.crossVectors(c, t).normalize(); const n = P.length / 3; for (const v of [-1, 1]) add(p.copy(c).addScaledVector(r, v * .0042), 0, v, Math.abs(k * 9 - HIS) / 5, k * 9, -1, 0); if (i < N) quad(n); }
  const g = new THREE.BufferGeometry(), d = new THREE.InterleavedBuffer(new Float32Array(D), 6); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uvw', new THREE.InterleavedBufferAttribute(d, 4, 0)); g.setAttribute('who', new THREE.InterleavedBufferAttribute(d, 2, 4)); g.setIndex(I);
  const lit = new Array(9).fill(0), born = new Array(9).fill(-9), U = { lit: { value: lit }, t: { value: 0 }, run: { value: 0 } };
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: U, vertexShader: 'attribute vec4 uvw; attribute vec2 who; uniform float lit[9]; varying vec4 u; varying vec3 w; void main(){ u = uvw; float k = 0.; for (int i = 0; i < 9; i++) if (abs(who.x - float(i)) < .5) k = lit[i]; w = vec3(k, who); vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }',
    fragmentShader: `varying vec4 u; varying vec3 w; uniform float t, run; void main(){ float k; vec3 c;
  if (w.y < -.5) { float open = smoothstep(u.z - .04, u.z + .01, run), head = exp(-abs(run - u.z) * 16.) * step(u.z - .04, run) * (1. - smoothstep(1., 1.4, run)), near = abs(fract(u.w + .5) - .5); k = exp(-u.y * u.y * 5.) * open * smoothstep(.05, .16, near) * (.34 + 1.1 * head); c = vec3(1., .76, .38); }   // the seam, broken where a star sits
  else { float d = length(u.xy), a = abs(u.x), b = abs(u.y), tw = .84 + .16 * sin(t * 2.1 + w.z * 3.) * sin(t * 5.3 + w.z); float core = exp(-d * d * 130.) * 1.5, ray = (exp(-b * 46.) * pow(max(0., 1. - a / .72), 3.) + exp(-a * 46.) * pow(max(0., 1. - b), 3.)) * .95 * tw, halo = exp(-d * 6.) * .26 * smoothstep(1., .5, d); k = (core + ray + halo) * w.x; c = mix(vec3(1., .74, .40), vec3(1., .97, .88), min(1., core + ray)); }
  if (k < .004) discard; gl_FragColor = vec4(c, min(1., k)); }` }));
  o.frustumCulled = false; o.renderOrder = 11; scene.add(o); let had = 0;
  return { tick(n, time, key) {                             // n lit so far; key: seconds since he took his place, or under 0
    if (n < had) born.fill(-9); for (let i = had; i < n; i++) born[i] = time; had = n; o.visible = n > 0; U.t.value = time; U.run.value = Math.max(0, key) / 1.5;
    for (let i = 0; i < 9; i++) { const a = time - born[i]; lit[i] = i < n ? (a < .12 ? a / .12 * 2.4 : .80 + 1.6 * Math.exp(-(a - .12) * 1.8)) + (key > 0 ? .5 * Math.exp(-(((key / 1.5 - Math.abs(ORDER[i] - HIS) / 5) / .16) ** 2)) : 0) : 0; } } };
}
