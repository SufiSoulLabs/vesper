// The chaos that comes off him. Black and violet, in a few flat tones like everything drawn here, licking upwards from his outline with an ember edge. It stands behind him, never over his face.
// The more he has drawn into himself, the more of it there is, also when he is only standing there.
import * as THREE from 'three';
import { U } from './look.js';
export function makeAura(scene) {
  const u = { k: { value: 0 }, lean: { value: new THREE.Vector2() }, tear: { value: 0 } };
  const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneMinusSrcAlphaFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor, uniforms: { ...U, ...u },
    vertexShader: 'varying vec2 q; uniform float k; void main(){ q = position.xy * vec2(4.4, 4.4); vec4 v = viewMatrix * vec4(modelMatrix[3].xyz, 1.); v.xy += q; vec4 p = projectionMatrix * v, near = projectionMatrix * vec4(v.xy, v.z + 1.6, 1.); gl_Position = vec4(p.xy, near.z / near.w * p.w, p.w); }',   // drawn where he is, but a wall behind him cannot cut it
    fragmentShader: `varying vec2 q; uniform float k, uTime, tear; uniform vec2 lean; float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + 1.), f.x), f.y); } float fb(vec2 p){ return n(p) * .55 + n(p * 2.1 + 3.7) * .29 + n(p * 4.3 + 9.1) * .16; }
void main(){ vec2 p = q; float up = max(0., p.y + 1.); p.x -= lean.x * up * up * .10; float t = uTime * (1.3 + k); p.x += (fb(vec2(p.x * .9, p.y * .8 - t * .9)) - .5) * (.35 + up * .42) * (.6 + k);
  float body = length(vec2(p.x * 1.25, p.y - clamp(p.y, -1.0, .75))), high = max(0., p.y - .6), wide = .10 + k * .98 + tear * .5;
  float tongue = fb(vec2(p.x * 2.3 + 5., p.y * .75 - t * 1.25)), f = tongue * 1.75 + wide - body * (1.05 - .25 * k) + high * (.62 * k - .42) - .86 - smoothstep(2.3, 4.2, length(q)) * 2.2;
  float w = max(fwidth(f), .004), in_ = smoothstep(-w, w, f); if (in_ < .01 || k < .01) discard; float line = 1. - smoothstep(.035 - w, .035 + w, f), mid = smoothstep(.17 - w, .17 + w, f), hot = smoothstep(.70, .74, fb(p * 3.1 - vec2(0., t * 2.))) * (1. - mid);
  vec3 c = mix(vec3(.20, .11, .42), vec3(.045, .022, .085), mid); c = mix(c, vec3(.66, .40, 1.), line); c = mix(c, vec3(1., .46, .30), hot); gl_FragColor = vec4(c, in_ * min(1., k * 5.) * mix(.96, .80, mid)); }` }));
  m.frustumCulled = false; m.renderOrder = 11; m.visible = false; scene.add(m); let now = 0;
  return { m, tick(at, want, dt, side = 0, tear = 0) { now += (want - now) * (1 - Math.exp(-(want > now ? 3.2 : want ? 2.2 : 6) * dt)); u.k.value = now; u.tear.value = tear; u.lean.value.x += (side - u.lean.value.x) * (1 - Math.exp(-4 * dt)); m.position.copy(at); m.position.y += 1.05; m.visible = now > .012; }, get k() { return now; } };
}
