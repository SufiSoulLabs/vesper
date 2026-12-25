// One second of everything he carries. A flame of light stands up round him, drawn like the comic: flat tones, a line of ink, no blur. Drops of the lake leave the water and hang.
// It stands behind him, never over his face, and it is only ever there for that second: a flame that is always on is a costume.
import * as THREE from 'three';
import { U } from './look.js';
export function makeSurge(scene) {
  const u = { k: { value: 0 }, age: { value: 0 } }, m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.ConstantAlphaFactor, blendAlpha: .16, blendDstAlpha: THREE.OneMinusSrcAlphaFactor, uniforms: { ...U, ...u },
    vertexShader: 'varying vec2 q; void main(){ q = position.xy * vec2(3.4, 4.6) + vec2(0., 2.4); vec4 v = viewMatrix * vec4(modelMatrix[3].xyz, 1.); v.xy += q; vec4 p = projectionMatrix * v; gl_Position = p; }',
    fragmentShader: `varying vec2 q; uniform float k, age, uTime; float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + 1.), f.x), f.y); }
float fb(vec2 p){ return n(p) * .60 + n(p * 2.1 + 3.7) * .28 + n(p * 4.3 + 9.1) * .12; }
void main(){ if (q.y < 0. || k < .02) discard; float t = floor(uTime * 14.) / 14. * 3.4, y = q.y;   // drawn on twos, as he is
  float x = q.x + (fb(vec2(q.x * .8, y * .9 - t)) - .5) * .5 * smoothstep(0., 1.6, y), top = (1.9 + 1.25 * k) * (1. - .22 * abs(x));
  float wide = (.52 + .50 * k) * (1. - pow(clamp(y / top, 0., 1.), 1.7)) * (.86 + .5 * smoothstep(.0, .5, y)), lick = fb(vec2(x * 2.6 + 4., y * .85 - t * 1.15));
  float tongue = pow(abs(sin(x * 4.6 + fb(vec2(x * 1.7, y * .7 - t * 1.2)) * 5.)), 1.6) * smoothstep(.2, 1.5, y); float f = wide - abs(x) + (lick - .5) * (.60 + .42 * y) + tongue * .20 - .06, w = max(fwidth(f), .004), in_ = smoothstep(-w, w, f); if (in_ < .01) discard;
  float mid = smoothstep(-w, w, f - .10), core = smoothstep(-w, w, f - .24), hole = smoothstep(-w, w, f - .33 + .34 * (lick - .5) - .10 * tongue), line = 1. - smoothstep(.030 - w, .030 + w, f);
  vec3 c = mix(vec3(.86, .30, .20), vec3(.98, .62, .27), mid); c = mix(c, vec3(1., .90, .68), core); c = mix(c, vec3(.24, .055, .12), hole); c = mix(c, vec3(.10, .04, .12), line); gl_FragColor = vec4(c, in_ * min(1., k * 4.) * mix(.95, .62 * smoothstep(3.2, .4, y), hole));   /* hollow: he stands dark inside it, or it would swallow him */ }` }));
  m.frustumCulled = false; m.renderOrder = 11; m.visible = false; scene.add(m);
  const N = 90, g = new THREE.SphereGeometry(.026, 8, 6), d = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, vertexShader: 'varying vec3 n; void main(){ n = normalize(mat3(instanceMatrix) * normal); vec4 o = viewMatrix * instanceMatrix * vec4(0., 0., 0., 1.), p = viewMatrix * instanceMatrix * vec4(position, 1.); p.xyz = o.xyz + (p.xyz - o.xyz) * clamp(-o.z / 4., .12, 1.); gl_Position = projectionMatrix * p; }',
    fragmentShader: 'varying vec3 n; void main(){ float s = n.y * .5 + .5; gl_FragColor = vec4(mix(vec3(.98, .58, .30), vec3(1., .92, .76), step(.45, s)), .62); }' }), N), M = new THREE.Matrix4(), q = new THREE.Quaternion(), P = new THREE.Vector3(), Z = new THREE.Vector3(), seed = Array.from({ length: N }, (_, i) => [i * 2.39996, .9 + 4.6 * Math.sqrt((i + .5) / N), .5 + Math.abs(Math.sin(i * 78.2)) * 1.0, Math.abs(Math.sin(i * 12.9))]);
  d.frustumCulled = false; d.visible = false; scene.add(d);
  // flame: false leaves only the lake, rising
  // since: seconds from the snap (under 0: not yet). size: how much he carries, 0 to 1. long: how long it stays
  return { m, drops: d, tick(at, since, size, long, flame = true) {
    const on = since >= 0 && since < long + .5, k = on ? Math.min(1, since / .10) * (1 + .22 * Math.exp(-since * 7)) * Math.max(0, 1 - Math.max(0, since - long + .25) / .45) * (.62 + .38 * size) : 0; u.k.value = k; m.visible = flame && k > .02; m.position.copy(at);
    const alive = since >= 0 && since < long + 1.1; d.visible = alive; if (alive) { const up = 1 - Math.exp(-since * 3.2), down = Math.max(0, since - long); for (let i = 0; i < N; i++) { const [a, r, s, h] = seed[i], y = up * (.35 + 2.5 * h) * (.6 + .4 * size) + since * .12 - 9 * down * down; P.set(at.x + Math.cos(a + since * .10) * r, at.y + y, at.z + Math.sin(a + since * .10) * r); const z = y <= 0 || i > N * (.45 + .55 * size) ? 0 : s; Z.set(z, z * (1 + .8 * Math.exp(-since * 5) + Math.min(1.5, down * 3)), z); d.setMatrixAt(i, M.compose(P, q, Z)); } d.instanceMatrix.needsUpdate = true; }
    return k; } };
}
