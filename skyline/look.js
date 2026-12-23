// How it looks: sunset, ink lines, flat colour. Colours here are what you see on screen (sRGB), with no conversion.
import * as THREE from 'three';
export const SUN = new THREE.Vector3(-.42, .17, -.89).normalize();
export const U = { uSun: { value: SUN }, uTime: { value: 0 }, uCam: { value: new THREE.Vector3() }, uPulse: { value: 0 } };
export const SKY = `
uniform vec3 uSun; uniform float uTime; uniform vec3 uCam;
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
vec3 sky(vec3 d){
  float s = max(0., dot(normalize(vec3(d.x, 0., d.z)), normalize(vec3(uSun.x, 0., uSun.z)))), h = clamp(d.y, 0., 1.);
  vec3 low = mix(vec3(.47, .26, .55), vec3(1., .60, .47), s * s), mid = mix(vec3(.22, .19, .45), vec3(.52, .28, .56), s * s), top = vec3(.085, .08, .23);
  vec3 c = mix(low, mid, smoothstep(0., .22, h)); return mix(c, top, smoothstep(.12, .62, h)); }
vec3 haze(vec3 c, vec3 w){ vec3 d = w - uCam; float r = length(d); vec3 k = sky(normalize(vec3(d.x, max(d.y, 0.) * .35, d.z))); return mix(c, k * .94, clamp(1. - exp(-pow(r * .0031, 1.35)), 0., .93)); }
`;
export function makeSky() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: U, vertexShader: 'varying vec3 d; void main(){ d = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }',
    fragmentShader: SKY + `varying vec3 d;
void main(){ vec3 n = normalize(d), c = sky(n), sx = normalize(cross(vec3(0., 1., 0.), uSun)), sy = cross(uSun, sx); float f = dot(n, uSun); vec2 q = vec2(dot(n, sx), dot(n, sy)) / max(f, .001); float r = length(q);
  if (f > 0.) { vec2 g = mat2(.7071, -.7071, .7071, .7071) * q * 46.; float dot_ = length(fract(g) - .5), size = .46 * smoothstep(.62, .25, r); float aa = fwidth(g.x);
    c = mix(c, vec3(1., .68, .5), (1. - smoothstep(size - aa, size + aa, dot_)) * .42 * step(.25, r) * (1. - smoothstep(.5, .6, r))); c += vec3(.32, .14, .06) * exp(-r * 4.);
    c = mix(c, mix(vec3(1., .72, .47), vec3(1., .93, .71), smoothstep(-.18, .2, q.y)), 1. - smoothstep(.245, .249, r)); }
  float a = atan(n.z, n.x) * 30.;                                     // the rest of the city, far away
  for (int i = 0; i < 2; i++) { float k = float(i), u = a * (1.5 - k * .5) + k * 7.3, id = floor(u), t = .03 + .10 * hash(vec2(id, k)) * (1.25 - k * .4) + (hash(vec2(id, 9.)) > .75 ? .03 * (1. - abs(fract(u) - .5) * 2.) : 0.);
    if (n.y < t) { c = mix(sky(vec3(n.x, 0., n.z)), vec3(.23, .16, .43), .42 + k * .3); vec2 w = vec2(fract(u) * 5., n.y * 130.); if (hash(floor(w) + id) > .74 && fract(w.x) > .35 && fract(w.y) > .4 && n.y < t - .012) c = mix(c, vec3(1., .82, .5), .62); } }
  float st = step(.9985, hash(floor(n.xz / (n.y + .4) * 160.))) * smoothstep(.3, .6, n.y); c += st * .7; gl_FragColor = vec4(c, 1.); }` });
  const s = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 20), m); s.frustumCulled = false; s.renderOrder = 10; return s;
}
const TOWN_V = `attribute vec3 aSize; attribute vec4 aInfo; varying vec3 vP, vN, vS, vW; varying vec4 vI; void main(){ vP = position * aSize; vN = normal; vS = aSize; vI = aInfo; vec4 w = instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`;
const TOWN_F = SKY + `varying vec3 vP, vN, vS, vW; varying vec4 vI;
vec3 hue(float h){ return h < .25 ? vec3(.25, .29, .58) : h < .5 ? vec3(.40, .25, .55) : h < .75 ? vec3(.20, .37, .56) : vec3(.52, .27, .48); }
void main(){ vec3 N = normalize(vN), base = hue(vI.z), c; float lit = vI.y, on = step(.5, vI.w), H = vS.y;
  float face = step(0., dot(N, uSun)) * smoothstep(.0, .35, dot(N, uSun));
  if (N.y > .5) { vec2 e = vS.xz * .5 - abs(vP.xz); float d = min(e.x, e.y), aa = fwidth(d) * 1.4; c = base * .92 + vec3(.05, .02, .06); vec2 t = fract(vP.xz / 4.); c *= 1. - .10 * step(min(t.x, t.y), .03);
    c = mix(vec3(.98, .66, .50), c, smoothstep(.55 - aa, .55 + aa, d)); c = mix(vec3(.05, .043, .118), c, smoothstep(.55, .55 + aa, abs(d - .8) + .4)); }
  else { float hw = abs(N.x) > .5 ? vS.z * .5 : vS.x * .5, u = abs(N.x) > .5 ? vP.z : vP.x, y = vP.y;
    c = mix(base * .60, base * 1.12 + vec3(.16, .05, .02), face); c *= mix(.62, 1.06, smoothstep(0., H, y));
    float n = max(1., floor((hw * 2. - 1.6) / 3.1)), cw = (hw * 2. - 1.6) / n, fh = 3.7; vec2 q = vec2((u + hw - .8) / cw, (y - 1.2) / fh), id = floor(q), f = fract(q); float rows = floor((H - 3.4) / fh);
    vec2 aa = fwidth(q); float far = clamp(max(aa.x, aa.y) * 1.6 - .25, 0., 1.);
    float inside = step(0., q.x) * step(q.x, n) * step(0., q.y) * step(q.y, rows); vec2 b = abs(f - vec2(.5, .52)) - vec2(.27, .31); float w = (1. - smoothstep(-aa.x, aa.x, b.x)) * (1. - smoothstep(-aa.y, aa.y, b.y)) * inside;
    vec2 b2 = b - .045; float ink = (1. - smoothstep(-aa.x, aa.x, b2.x)) * (1. - smoothstep(-aa.y, aa.y, b2.y)) * inside;
    float r = hash(id + vec2(floor(vI.x * 97. + .5), floor(N.x * 3. + N.z * 7. + 20.5))), glow = step(r, .62) * step((id.y + 1.) * fh, lit + .01);
    vec3 warm = mix(vec3(1., .66, .34), vec3(1., .91, .66), hash(id + 3.7)), dark = vec3(.075, .08, .21) + step(.0, sin((f.x + f.y) * 9.)) * vec3(.03, .035, .08);
    vec3 pane = mix(dark, warm, glow); if (abs(f.x - .5) < .025 || abs(f.y - .58) < .02) pane *= mix(1., .55, 1. - far);
    vec3 near = mix(mix(c, vec3(.05, .043, .118), ink), pane, w), avg = mix(c, mix(vec3(.08, .08, .2), warm, .62 * step(y, lit)), .33 * inside); c = mix(near, avg, far);
    float band = abs(fract(y / (fh * 6.)) - .02) * fh * 6.; c = mix(c, base * 1.25 + .06, (1. - smoothstep(.18, .18 + fwidth(y) * 1.5, band)) * .7);
    float dx = hw - abs(u), dy = H - y, pw = fwidth(dx) * 1.5, ph = fwidth(y) * 1.5; float rim = 1. - smoothstep(.34, .34 + pw, dx); c = mix(c, vec3(1., .62, .46), rim * mix(.12, .85, face)); c = mix(c, vec3(1., .66, .48), (1. - smoothstep(.55, .55 + ph, dy)) * .8);
    c = mix(vec3(.05, .043, .118), c, smoothstep(max(.07, pw * .6), max(.07, pw * .6) + pw, dx)); c = mix(vec3(.05, .043, .118), c, smoothstep(0., ph + .1, abs(dy - .75)));
    if (on > .5) { float k = y - lit; c += vec3(1., .78, .36) * (exp(-abs(k) * .5) * 1.1 + step(k, 0.) * .10); } }
  gl_FragColor = vec4(haze(c, vW), 1.); }`;
export const townMaterial = () => new THREE.ShaderMaterial({ uniforms: U, vertexShader: TOWN_V, fragmentShader: TOWN_F });
export const streetMaterial = pitch => new THREE.ShaderMaterial({ uniforms: { ...U, uPitch: { value: pitch } }, vertexShader: 'varying vec3 w; void main(){ w = (modelMatrix * vec4(position, 1.)).xyz; gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }',
  fragmentShader: SKY + `uniform float uPitch; varying vec3 w; void main(){ vec2 q = abs(fract(w.xz / uPitch) - .5) * uPitch, a = fwidth(w.xz) * 1.5; float road = uPitch * .5 - 6.; vec2 r = smoothstep(road - a, road + a, q); float on = max(r.x, r.y);
  vec3 c = mix(vec3(.29, .25, .47), vec3(.125, .115, .27), on); float curb = max(1. - smoothstep(.2, .2 + a.x, abs(q.x - road)), 1. - smoothstep(.2, .2 + a.y, abs(q.y - road))) * (1. - min(r.x, 1.) * r.y); c = mix(c, vec3(.86, .55, .52), curb * .6 * (1. - r.x * r.y));
  vec2 mid = 1. - smoothstep(vec2(.12), .12 + a, uPitch * .5 - q); c = mix(c, vec3(1., .8, .5), max(mid.x * step(.45, fract(w.z / 7.)) * (1. - r.y), mid.y * step(.45, fract(w.x / 7.)) * (1. - r.x)) * .8);
  gl_FragColor = vec4(haze(c, w), 1.); }` });
export const propMaterial = () => new THREE.ShaderMaterial({ uniforms: U, vertexColors: true, vertexShader: 'varying vec3 c, n, w; void main(){ c = color; vec4 p = vec4(position, 1.); vec3 m = normal;\n#ifdef USE_INSTANCING\n p = instanceMatrix * p; m = mat3(instanceMatrix) * m;\n#endif\n w = p.xyz; n = normalize(m); gl_Position = projectionMatrix * viewMatrix * p; }',
  fragmentShader: SKY + `varying vec3 c, n, w; void main(){ vec3 k = mix(c, c * vec3(.42, .36, .72), .55); float s = dot(normalize(n), uSun), v = 1. - abs(dot(normalize(n), normalize(uCam - w))); k = s > .05 ? k * 1.15 + vec3(.12, .04, 0.) : k * vec3(.58, .52, .82); if (s > -.2 && v > .7) k = mix(k, vec3(1., .66, .48), .7); gl_FragColor = vec4(haze(k, w), 1.); }` });
export function heroMaterial(kind, map) {                             // kind: body, face or ink
  return new THREE.ShaderMaterial({ uniforms: { ...U, map: { value: map || null } }, vertexColors: kind === 'body', side: kind === 'ink' ? THREE.BackSide : THREE.DoubleSide, defines: { [kind.toUpperCase()]: 1 },
    vertexShader: `#include <common>\n#include <skinning_pars_vertex>\nattribute float cloth; varying float vCloth; varying vec4 vC; varying vec3 vN, vW; varying vec2 vT; uniform vec3 uCam;
void main(){ vT = uv; vCloth = cloth;\n#ifdef BODY\n vC = color;\n#endif\n#include <skinbase_vertex>\n#include <beginnormal_vertex>\n#include <skinnormal_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>
 vN = normalize(mat3(modelMatrix) * objectNormal); vec4 w = modelMatrix * vec4(transformed, 1.);\n#ifdef INK\n w.xyz += vN * clamp(length(w.xyz - uCam) * .0024, .008, .09);\n#endif\n vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w;\n#ifdef INK\n if (cloth > .5) gl_Position = vec4(0., 0., 9., 1.);\n#endif\n }`,
    fragmentShader: `varying float vCloth; uniform vec3 uSun, uCam; uniform float uPulse; uniform sampler2D map; varying vec4 vC; varying vec3 vN, vW; varying vec2 vT; void main(){\n#ifdef INK\n gl_FragColor = vec4(.05, .043, .118, 1.);\n#else
 if (!gl_FrontFacing && vCloth < .5) discard; vec3 c; float a = 1.;\n#ifdef FACE\n c = texture2D(map, vT).rgb;\n#else\n c = pow(max(vC.rgb, 0.), vec3(1. / 2.2)); a = vC.a;\n#endif
 vec3 N = normalize(vN) * (gl_FrontFacing ? 1. : -1.), V = normalize(uCam - vW); float s = dot(N, normalize(uSun + vec3(0., .55, 0.) + V * .55)), v = 1. - max(0., dot(N, V)); if (a > .5) { c = mix(c, vec3(.34, .36, .72), .10); c = s > .18 ? c * 1.2 : c * vec3(.74, .66, .92); if (v > .52 && dot(N, uSun) > -.25) c = mix(c, vec3(1., .66, .48), .9); } c += vec3(1., .62, .2) * uPulse * (.12 + .7 * v * v); if (a <= .5) c = mix(c * 1.05, vec3(1., .97, .84), clamp((1. - v) * .55 + uPulse * .8, 0., 1.)); gl_FragColor = vec4(c, 1.);\n#endif\n}` });
}
