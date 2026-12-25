import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
import {Reflector} from 'three/addons/objects/Reflector.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';

const $ = i => document.getElementById(i), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t); return t * t * (3 - 2 * t) }, calm = matchMedia('(prefers-reduced-motion:reduce)').matches, small = Math.min(innerWidth, innerHeight) < 560;
const V = (x, y, z) => new T.Vector3(x, y, z), C = h => new T.Color(h);
let seed = 7; const rnd = (a = 0, b = 1) => { seed = (seed * 16807) % 2147483647; return a + (b - a) * seed / 2147483647 };

let renderer;
try { renderer = new T.WebGLRenderer({antialias: false, powerPreference: 'high-performance'}) }
catch (e) { $('begin').textContent = 'This device can’t show 3D scenes'; throw e }
document.body.prepend(renderer.domElement);
renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
let ratio = Math.min(devicePixelRatio, small ? 1.5 : 1.75);
const scene = new T.Scene(), cam = new T.PerspectiveCamera(34, 1, .1, 400), clock = {t: 0}; cam.layers.enable(1); // layer 1 is left out of the water's reflection
const HAZE = C('#2f7378'); scene.fog = new T.FogExp2(HAZE, .021);
const U = {time: {value: 0}, haze: {value: HAZE}, moon: {value: V(13, 31, -150)}, who: {value: V(0, 0, 0)}, lamp: {value: V(0, 0, 0)}};
const NOISE = `float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+17.;a*=.5;}return s;}`;

/* ---------- sky ---------- */
const sky = new T.Mesh(new T.SphereGeometry(300, 48, 32), new T.ShaderMaterial({side: T.BackSide, depthWrite: false, fog: false, uniforms: U,
  vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform float time;uniform vec3 moon,haze;varying vec3 d;${NOISE}
  void main(){vec3 v=normalize(d),m=normalize(moon);float y=v.y;
    vec3 c=mix(haze*1.05,vec3(.045,.2,.24),smoothstep(0.,.24,y));c=mix(c,vec3(.012,.055,.085),smoothstep(.16,.75,y));
    c+=vec3(.62,.26,.16)*exp(-pow((y-.005)*13.,2.))*(.35+.3*exp(-pow((v.x-m.x)*2.6,2.)));
    float a=acos(clamp(dot(v,m),-1.,1.));
    vec2 sp=vec2(atan(v.x,-v.z),y)*vec2(150.,170.);vec2 id=floor(sp);float r=h2(id);vec2 o=fract(sp)-.5-(vec2(h2(id+3.),h2(id+9.))-.5)*.7;
    c+=vec3(1.,.93,.82)*step(.955,r)*smoothstep(.09,.0,length(o))*smoothstep(.07,.3,y)*(.55+.45*sin(time*(1.+r*3.)+r*90.))*1.3;
    float cl=fb(vec2(atan(v.x,-v.z)*5.+time*.006,y*17.));float band=smoothstep(.48,.8,cl)*smoothstep(.02,.1,y)*smoothstep(.42,.16,y);
    c=mix(c,vec3(.2,.42,.43)+vec3(.75,.62,.45)*exp(-a*6.),band*.55);
    float R=.088;vec3 mx=normalize(cross(vec3(0,1,0),m)),my=cross(m,mx);vec2 q=vec2(dot(v,mx),dot(v,my))/R;
    if(dot(v,m)>0.){float disc=smoothstep(1.,.975,length(q));float mar=fb(q*1.7+4.);float cr=fb(q*5.+20.);
      vec3 mc=mix(vec3(1.,.9,.7),vec3(.72,.63,.5),smoothstep(.42,.62,mar))*(.86+.28*cr);mc*=1.-.22*dot(q,q);mc=mix(mc,vec3(.6,.52,.42),smoothstep(.5,.64,mar)*.45);c=mix(c,mc*.98,disc*(1.-band*.35));}
    c+=vec3(1.,.82,.58)*(.3*exp(-max(a-.088,0.)*15.)*step(.086,a)+.1*exp(-a*3.6));
    gl_FragColor=vec4(c,1.);}`})); scene.add(sky);

/* ---------- ground ---------- */
const shore = x => -1.15 + .35 * Math.sin(x * .42) + .22 * Math.sin(x * 1.13 + 1);
const path = new T.CatmullRomCurve3([V(-15, 0, .9), V(-10, 0, .35), V(-5, 0, .75), V(0, 0, .3), V(5, 0, .7), V(10, 0, .5), V(12.8, 0, .25), V(13.95, 0, -.8), V(14, 0, -2.4), V(14, 0, -4.1)]);
const LEN = path.getLength(), at = s => path.getPointAt(clamp(s / LEN)), DOCK = LEN - 3.9, lump = (x, z) => .09 * Math.sin(x * .9 + z) + .07 * Math.sin(x * 2.1 - z * 1.7) + .04 * Math.sin(x * 4.3 + z * 3.1);
const PTS = Array.from({length: 90}, (_, i) => path.getPointAt(i / 89 * .86));
const toPath = (x, z) => { let d = 9; for (const p of PTS) d = Math.min(d, Math.hypot(p.x - x, p.z - z)); return d };
const land = (x, z) => { const k = ease((z - shore(x) + .9) / 1.9), pt = ease(toPath(x, z) / 1.1); return mix(-.95, .4, k) + lump(x, z) * (.25 + .75 * pt) * k + Math.max(0, z - 3) * .1 };
const floorAt = p => p.z < -.95 && Math.abs(p.x - 14) < .9 ? .53 : p.z < -.55 && p.x > 13 ? mix(land(p.x, p.z), .53, (-.55 - p.z) / .4) : land(p.x, p.z);
{
  const g = new T.PlaneGeometry(64, 16, 420, 110); g.rotateX(-Math.PI / 2); g.translate(3, 0, 5); const p = g.attributes.position, col = new Float32Array(p.count * 3), c = new T.Color(), c2 = new T.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), h = land(x, z), n = .5 + .5 * Math.sin(x * 3.7 + Math.sin(z * 5) * 2), d = toPath(x, z) + .16 * Math.sin(x * 6 + z * 3);
    p.setY(i, h + (d < .5 ? -.03 : 0) + .012 * Math.sin(x * 23) * Math.sin(z * 19)); c.set('#2c5a48').lerp(c2.set('#1d4340'), n * .7); c.lerp(c2.set('#a08a6c'), 1 - ease((d - .3) / .45)); c.lerp(c2.set('#3d3a33'), 1 - ease((h + .02) / .2)); c.toArray(col, i * 3) }
  g.setAttribute('color', new T.BufferAttribute(col, 3)); g.computeVertexNormals();
  const m = new T.Mesh(g, new T.MeshStandardMaterial({vertexColors: true, roughness: .9})); m.receiveShadow = true; scene.add(m);
}
// far shore and hills
for (const [z, h, col, w, s] of [[-62, 7, '#1d5157', .16, 3], [-92, 15, '#2d6a6e', .085, 8], [-128, 23, '#417f80', .055, 14]]) {
  const N = 260, pos = [], idx = []; for (let i = 0; i <= N; i++) { const x = (i / N - .5) * 330, y = h * (.35 + .32 * Math.sin(x * w + s) + .2 * Math.sin(x * w * 2.3 + s * 2) + .06 * Math.sin(x * w * 7 + s)) + (z === -62 ? Math.max(0, Math.sin(x * 2.1) * Math.sin(x * 3.7 + 1)) * 1.7 : 0); pos.push(x, Math.max(.2, y), z, x, -2, z); if (i < N) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2) } }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
  scene.add(new T.Mesh(g, new T.ShaderMaterial({side: T.DoubleSide, uniforms: {c: {value: C(col)}, haze: U.haze, h: {value: h}}, vertexShader: 'varying float y;void main(){y=position.y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 c,haze;uniform float h;varying float y;void main(){gl_FragColor=vec4(mix(haze*1.12,c,smoothstep(-.5,h*.75,y)*.85),1.);}'})));
}

/* ---------- water ---------- */
const water = new Reflector(new T.PlaneGeometry(340, 170), {textureWidth: small ? 512 : 1024, textureHeight: small ? 512 : 1024, clipBias: .002, shader: {name: 'Lake',
  uniforms: {color: {value: null}, tDiffuse: {value: null}, textureMatrix: {value: null}, time: {value: 0}, moon: {value: U.moon.value}, haze: {value: HAZE}, eye: {value: V(0, 0, 0)}, boat: {value: V(0, 0, 0)}},
  vertexShader: 'uniform mat4 textureMatrix;varying vec4 uvw;varying vec3 w;void main(){uvw=textureMatrix*vec4(position,1.);w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `uniform sampler2D tDiffuse;uniform float time;uniform vec3 moon,haze,eye,boat;varying vec4 uvw;varying vec3 w;${NOISE}
  float H(vec2 p){return ns(p*vec2(.7,1.6)+time*vec2(.12,.2))*.6+ns(p*vec2(2.1,4.3)-time*vec2(.2,.32))*.28+ns(p*vec2(6.,11.)+time*vec2(.5,.3))*.12;}
  void main(){float D=distance(eye,w),f=1./(1.+D*.035);vec2 p=w.xz;float e=.06+D*.004,h=H(p);
    float bd=length((p-boat.xz)*vec2(.55,1.));float rp=sin(bd*9.-time*2.2)*exp(-bd*1.1)*.05;h+=rp;
    vec2 g=vec2(H(p+vec2(e,0.))-h+rp,H(p+vec2(0.,e))-h+rp)/e;vec3 n=normalize(vec3(-g.x*.16,1.,-g.y*.16)),v=normalize(eye-w);
    vec4 q=uvw;q.xy+=vec2(g.x*.035,g.y*.06)*q.w*f;vec3 r=texture2DProj(tDiffuse,q).rgb;
    float fr=.12+.88*pow(1.-max(dot(n,v),0.),3.);vec3 deep=vec3(.008,.055,.066);vec3 c=mix(deep,r*vec3(.86,.97,.97),clamp(fr*.92+.1,0.,1.));
    vec3 l=normalize(moon-w),hv=normalize(l+v);vec3 n2=normalize(vec3(-g.x*.42,1.,-g.y*.42));float sp=pow(max(dot(n2,hv),0.),240.);
    c+=vec3(1.,.83,.58)*sp*(1.3+1.5*step(.72,ns(p*9.+time*.8)));
    float mist=fb(p*.09+vec2(time*.02,0.));c=mix(c,haze*1.08,clamp((1.-exp(-pow(D*.0125,1.7)))+mist*.22*smoothstep(12.,45.,D),0.,1.));
    gl_FragColor=vec4(c,1.);}`}});
water.rotation.x = -Math.PI / 2; water.position.set(0, 0, -78); scene.add(water);

/* ---------- light ---------- */
scene.add(new T.HemisphereLight('#5fa9ac', '#16343a', 1.05));
const moonL = new T.DirectionalLight('#bfe6e2', 2.7); moonL.castShadow = true; moonL.shadow.mapSize.set(small ? 1024 : 2048, small ? 1024 : 2048); Object.assign(moonL.shadow.camera, {left: -9, right: 9, top: 8, bottom: -6, near: 1, far: 40}); moonL.shadow.bias = -.0006; moonL.shadow.normalBias = .03; scene.add(moonL, moonL.target);
const fill = new T.DirectionalLight('#ffb79a', 1.05); scene.add(fill, fill.target);
const lampL = new T.PointLight('#ff9d4d', 9, 9, 1.7), boatL = new T.PointLight('#ffb066', 11, 10, 1.7); scene.add(lampL, boatL);
const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.18, 'rgba(255,255,255,.42)'); g.addColorStop(.5, 'rgba(255,255,255,.1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new T.CanvasTexture(c) })();
const halo = (s, c, o) => { const h = new T.Sprite(new T.SpriteMaterial({map: glowTex, color: c, opacity: o, blending: T.AdditiveBlending, depthWrite: false, fog: false})); h.scale.setScalar(s); scene.add(h); return h };

/* ---------- plants ---------- */
function plants(n, place, {h, w, a, b, bend, near}) {
  const g = new T.PlaneGeometry(1, 1, 1, 4), p = g.attributes.position; g.translate(0, .5, 0); for (let i = 0; i < p.count; i++) p.setX(i, p.getX(i) * (1 - Math.pow(p.getY(i), 1.6)));
  g.setAttribute('normal', new T.Float32BufferAttribute(Array.from({length: p.count}, () => [0, 1, .25]).flat(), 3));
  const m = new T.MeshLambertMaterial({side: T.DoubleSide, color: '#fff'});
  m.onBeforeCompile = s => { s.uniforms.time = U.time; s.uniforms.who = U.who; s.vertexShader = 'uniform float time;uniform vec3 who;varying float hh;\n' + s.vertexShader.replace('#include <project_vertex>', `
      hh=position.y;vec4 mvPosition=instanceMatrix*vec4(transformed,1.);vec2 r=instanceMatrix[3].xz;float k=position.y*position.y,len=length(instanceMatrix[1].xyz);
      float wi=sin(time*1.3+r.x*.55+r.y*.4)*.5+sin(time*2.9+r.x*1.7)*.22+.25;mvPosition.x+=wi*k*len*${bend.toFixed(2)};
      vec2 away=r-who.xz;float dd=length(away);mvPosition.xz+=normalize(away+.001)*k*smoothstep(.85,.1,dd)*.35;
      mvPosition=modelViewMatrix*mvPosition;gl_Position=projectionMatrix*mvPosition;`); s.fragmentShader = 'varying float hh;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb*=.32+.95*hh;') };
  const I = new T.InstancedMesh(g, m, n), o = new T.Object3D(), c = new T.Color(), A = C(a), B = C(b); let k = 0;
  for (let t = 0; t < n * 6 && k < n; t++) { const q = place(); if (!q) continue; o.position.copy(q); o.rotation.set(rnd(-.16, .16), rnd(-1.1, 1.1), rnd(-.2, .2)); o.scale.set(rnd(...w), rnd(...h), 1); o.updateMatrix(); I.setMatrixAt(k, o.matrix); I.setColorAt(k, c.copy(A).lerp(B, rnd())); k++ }
  I.count = k; I.receiveShadow = true; I.frustumCulled = false; if (near) I.layers.set(1); scene.add(I);
}
const G = small ? .5 : 1;
plants(15000 * G | 0, () => { const x = rnd(-22, 25), z = rnd(-1, 6.2), d = toPath(x, z); if (d < rnd(.38, .8) || z < shore(x) + .1 || (z < 0 && Math.abs(x - 14) < .8)) return; return V(x, land(x, z) - .02, z) }, {h: [.14, .46], w: [.025, .055], a: '#3f7d5b', b: '#7fa36a', bend: .35, near: true});
plants(1500 * G | 0, () => { const x = rnd(-22, 25), z = shore(x) + rnd(-.75, .15); if (Math.abs(x - 15) < 2.6 || Math.sin(x * 1.3) + Math.sin(x * .47 + 2) < rnd(-.2, 1.1)) return; return V(x, land(x, z) - .05, z) }, {h: [.8, 1.75], w: [.03, .06], a: '#4a7f68', b: '#a59f66', bend: .2});

/* ---------- mist and fireflies ---------- */
const mists = []; for (let i = 0; i < (small ? 7 : 13); i++) {
  const m = new T.Mesh(new T.PlaneGeometry(1, 1), new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {time: U.time, haze: U.haze, s: {value: i * 7.3}, o: {value: i < 3 ? .16 : .42}}, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `uniform float time,s,o;uniform vec3 haze;varying vec2 u;${NOISE}void main(){float n=fb(vec2(u.x*5.+time*.03+s,u.y*1.6-time*.012+s));float e=smoothstep(0.,.25,u.x)*smoothstep(1.,.75,u.x)*smoothstep(0.,.3,u.y)*smoothstep(1.,.35,u.y);gl_FragColor=vec4(haze*1.35+vec3(.06,.04,.02),smoothstep(.3,.78,n)*e*o);}`}));
  const z = i < 3 ? -2.8 - i : -7 - i * 3.6; m.position.set(rnd(-10, 24), 1 + i * .12, z); m.scale.set(20 + i * 5, 2.6 + i * .5, 1); m.userData.v = rnd(.05, .16); mists.push(m); scene.add(m) }
{ const n = 70, p = [], r = []; for (let i = 0; i < n; i++) { const x = rnd(-18, 22); p.push(x, rnd(.6, 2), rnd(-2, 4)); r.push(rnd(0, 100)) } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('r', new T.Float32BufferAttribute(r, 1));
  const f = new T.Points(g, new T.ShaderMaterial({transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: U, vertexShader: 'attribute float r;uniform float time;varying float a;void main(){vec3 p=position+vec3(sin(time*.4+r)*.9,sin(time*.7+r*2.)*.3,cos(time*.33+r)*.6);a=pow(.5+.5*sin(time*(.8+fract(r))+r*7.),3.);vec4 v=modelViewMatrix*vec4(p,1.);gl_PointSize=62./-v.z;gl_Position=projectionMatrix*v;}', fragmentShader: 'varying float a;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(vec3(1.4,1.15,.5)*(smoothstep(.5,.0,d)*.35+smoothstep(.14,.05,d)),a*smoothstep(.5,.2,d));}'})); f.frustumCulled = false; scene.add(f) }

/* ---------- people and things ---------- */
const S = {s: 5.2, want: null, dir: 1, speed: 0, mode: 'intro', since: 0, talk: 0, seen: {}, arrived: false};
let hero, mixer, clips = {}, now, lantern, flame, boat, wheel, sisters = [], bones = {}, swing = {x: 0, v: 0}, cl = {x: 0, v: 0}, glows = {};
function mesh(g) { g.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; o.frustumCulled = false; const m = o.material; m.metalness = 0; m.side = T.DoubleSide; m.shadowSide = T.FrontSide } }); return g }
const windowLight = new T.MeshBasicMaterial({color: C('#ffb561').multiplyScalar(2.1), fog: false}), fire = new T.MeshBasicMaterial({color: C('#ffcf87').multiplyScalar(2.6), fog: false});
async function load() {
  const res = await fetch('assets.json'); if (!res.ok) throw Error('assets ' + res.status);
  const rd = res.body.getReader(), bits = []; let got = 0; for (;;) { const {done, value} = await rd.read(); if (done) break; bits.push(value); got += value.length; $('begin').textContent = `Lighting the lantern, ${(got / 1e6).toFixed(1)} MB` }
  const data = JSON.parse(await new Blob(bits).text()), L = new GLTFLoader(), out = {};
  for (const k in data) { const b = Uint8Array.from(atob(data[k]), c => c.charCodeAt(0)); out[k] = await L.parseAsync(b.buffer, '') }
  return out;
}
function play(n, fade = .35, once = false) { const a = clips[n]; if (a === now) return; a.reset(); a.setLoop(once ? T.LoopOnce : T.LoopRepeat); a.clampWhenFinished = once; a.fadeIn(fade).play(); now?.fadeOut(fade); now = a }
function build(A) {
  hero = mesh(A.wanderer.scene); hero.scale.setScalar(.72); scene.add(hero); mixer = new T.AnimationMixer(hero);
  for (const c of A.wanderer.animations) { c.tracks = c.tracks.filter(t => !t.name.startsWith('cloak')); clips[c.name] = mixer.clipAction(c) } play('Idle', 0);
  hero.traverse(o => { if (o.isBone) bones[o.name] = o });
  lantern = mesh(A.lantern.scene); lantern.scale.setScalar(.82); scene.add(lantern); flame = new T.Mesh(new T.SphereGeometry(.042, 12, 10), fire); flame.scale.y = 1.9; flame.position.y = -.28; lantern.add(flame);
  boat = new T.Group(); boat.add(mesh(A.boat.scene)); boat.position.set(16.75, .02, -3.7); boat.rotation.y = -.1; scene.add(boat);
  const bl = clone(A.lantern.scene); bl.position.set(.42, 2.12, 0); bl.scale.setScalar(1.15); const bf = flame.clone(); bl.add(bf); boat.add(bl); glows.bl = bl;
  A.jetty.scene.position.set(14, 0, -.55); scene.add(mesh(A.jetty.scene));
  const st = mesh(A.stones.scene); st.position.set(-7.5, -.3, -24); st.rotation.y = .3; st.scale.setScalar(1.05); scene.add(st);
  const ml = mesh(A.mill.scene); ml.position.set(29, .1, -27); ml.rotation.y = -.35; ml.scale.setScalar(1.35); scene.add(ml);
  for (const [x, y] of [[-1.32, 2.5], [1.32, 2.5], [0, 4.1], [1.32, 1.1]]) { const w = new T.Mesh(new T.PlaneGeometry(.62, .72), windowLight); w.position.set(x, y, 1.76); ml.add(w) }
  wheel = mesh(A.wheel.scene); wheel.position.set(3, 1, .6); wheel.rotation.y = 1.45; ml.add(wheel);
  const isle = new T.Mesh(new T.SphereGeometry(1, 30, 12), new T.MeshStandardMaterial({color: '#214b45', roughness: 1})); isle.scale.set(10, 1, 5); isle.position.set(29, -.35, -27); scene.add(isle); const i2 = isle.clone(); i2.scale.set(9, .8, 3.6); i2.position.set(-7, -.4, -24); scene.add(i2);
  const sit = A.wanderer.animations.find(c => c.name === 'Sit_Chair_Idle');
  for (const [k, x, ry] of [['ansa', -.98, -1.25], ['brill', .98, 1.25]]) { const g = mesh(A[k].scene); g.scale.setScalar(.7); g.position.set(x, .04, 0); g.rotation.y = ry; boat.add(g); const m = new T.AnimationMixer(g); m.clipAction(sit).play(); m.setTime(k === 'ansa' ? .3 : 1.6); let head, chest; g.traverse(o => { if (o.name === 'head') head = o; if (o.name === 'chest') chest = o }); sisters.push({g, m, head, chest, turn: 0, to: 0, home: ry}) }
  glows.lamp = halo(1.7, '#ff9d4d', .5); glows.boat = halo(2.6, '#ffae62', .55); glows.mill = halo(9, '#ff9a4a', .28); glows.mill.position.set(28.4, 3.6, -24);
}

/* ---------- picture ---------- */
const rt = new T.WebGLRenderTarget(4, 4, {type: T.HalfFloatType, samples: small ? 2 : 4}), comp = new EffectComposer(renderer, rt); comp.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new T.Vector2(4, 4), .42, .75, .82); comp.addPass(bloom); comp.addPass(new OutputPass());
const grade = new ShaderPass({uniforms: {tDiffuse: {value: null}, time: {value: 0}, k: {value: 0}}, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D tDiffuse;uniform float time,k;varying vec2 u;float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}void main(){vec3 c=texture2D(tDiffuse,u).rgb;vec2 q=u-.5;c*=1.-dot(q,q)*.75;c=mix(c,c*c*(3.-2.*c),.4);c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,1.16);c+=(h(u*917.+fract(time))-.5)*.028;gl_FragColor=vec4(c*k,1.);}'}); comp.addPass(grade);
function size() { cam.aspect = innerWidth / innerHeight; cam.fov = cam.aspect < 1 ? 44 : 34; cam.updateProjectionMatrix(); renderer.setPixelRatio(ratio); renderer.setSize(innerWidth, innerHeight); comp.setPixelRatio(ratio); comp.setSize(innerWidth, innerHeight) }
addEventListener('resize', size); size();

/* ---------- sound ---------- */
let ac, out, rev, noise, wash, muted = false, bar = 0;
function wake() {
  if (ac) { ac.resume(); return } try {
    ac = new (window.AudioContext || window.webkitAudioContext)(); out = ac.createGain(); out.gain.value = muted ? 0 : .55; const lim = ac.createDynamicsCompressor(); lim.threshold.value = -14; out.connect(lim).connect(ac.destination);
    const n = ac.sampleRate * 3 | 0, ir = ac.createBuffer(2, n, ac.sampleRate); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 3 } rev = ac.createConvolver(); rev.buffer = ir; const wet = ac.createGain(); wet.gain.value = .35; rev.connect(wet).connect(out);
    noise = ac.createBuffer(1, ac.sampleRate * 4, ac.sampleRate); const d = noise.getChannelData(0); let b = 0; for (let i = 0; i < d.length; i++) { b = (b + .03 * (Math.random() * 2 - 1)) / 1.03; d[i] = b * 3 * Math.min(1, i / 4000, (d.length - i) / 4000) }
    const w = ac.createBufferSource(), f = ac.createBiquadFilter(), lfo = ac.createOscillator(), lg = ac.createGain(); w.buffer = noise; w.loop = true; f.frequency.value = 700; wash = ac.createGain(); wash.gain.value = .09; lfo.frequency.value = .13; lg.gain.value = .035; lfo.connect(lg).connect(wash.gain); w.connect(f).connect(wash).connect(out); w.start(); lfo.start(); music(); setInterval(music, 6000);
  } catch (e) { ac = null }
}
function tone(h, t, len, v, type = 'sine', atk = .35) { const o = ac.createOscillator(), e = ac.createGain(); o.type = type; o.frequency.value = h; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(v, t + len * atk); e.gain.linearRampToValueAtTime(0, t + len); o.connect(e); e.connect(out); e.connect(rev); o.start(t); o.stop(t + len) }
const CH = [[146.83, 220, 349.23], [174.61, 261.63, 440], [196, 293.66, 349.23], [130.81, 261.63, 392]];
function music() { if (!ac || document.hidden) return; const t = ac.currentTime + .05, c = CH[bar++ % 4]; c.forEach(h => tone(h, t, 7.5, .04, 'triangle')); for (let i = 0; i < 3; i++) if (Math.random() < .6) tone(c[Math.random() * 3 | 0] * 2, t + 1 + i * 1.5 + Math.random() * .4, 2.6, .035, 'sine', .01); if (S.s > DOCK) tone(c[1] * 1.5, t + 2, 5, .018, 'triangle') }
function foot(wood) { if (!ac) return; const n = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(), t = ac.currentTime; n.buffer = noise; f.type = wood ? 'bandpass' : 'lowpass'; f.frequency.value = wood ? 240 : 620 + Math.random() * 300; f.Q.value = wood ? 3 : .7; g.gain.setValueAtTime(wood ? .7 : .2, t); g.gain.exponentialRampToValueAtTime(.001, t + (wood ? .16 : .1)); n.connect(f).connect(g).connect(out); g.connect(rev); n.start(t, Math.random() * 3, .2) }
$('mute').onclick = () => { muted = !muted; if (out) out.gain.value = muted ? 0 : .55; $('mute').textContent = muted ? 'Sound off' : 'Sound on' };

/* ---------- playing ---------- */
const TALK = [['ansa', 'Ansa: “She painted our boat red while I slept. Thirty years it was blue.”'], ['brill', 'Brill: “She counts the coins after my crossings. Every time. Twice.”'], [null, 'Neither of them turns round.']];
let line = ''; const say = t => { if (t === line) return; line = t; const e = $('say'); e.style.opacity = 0; setTimeout(() => { e.textContent = line; e.style.opacity = 1 }, line ? 260 : 0) };
let shown = ''; function acts(list) { const k = list.map(a => a[0]).join('|'); if (k === shown) return; shown = k; $('act').replaceChildren(...list.map(([t, f, q]) => { const b = document.createElement('button'); b.textContent = t; if (q) b.className = 'q'; b.onclick = f; return b })) }
const go = m => { S.mode = m; S.since = clock.t };
function menu() {
  if (S.mode === 'intro') return acts([]);
  if (S.mode === 'sit' || S.mode === 'down') return acts([['Stand up', () => { if (S.mode === 'sit') { go('up'); play('Sit_Floor_StandUp', .3, true); S.busy = clips.Sit_Floor_StandUp.getClip().duration; say('') } }]]);
  if (S.mode !== 'walk') return acts([]);
  const near = S.s > LEN - .8; const L = [];
  if (near) L.push([S.talk ? 'Keep listening' : 'Listen to them', () => { const [who, t] = TALK[Math.min(S.talk, 2)]; S.talk++; say(t); sisters.forEach((q, i) => q.to = who === (i ? 'brill' : 'ansa') ? (i ? -.8 : .8) : 0); if (S.talk > 2) S.talk = 3 }]);
  else L.push(S.want != null ? ['Stop', () => S.want = null, 1] : ['Walk to the ferry', () => { S.want = LEN }]);
  if (S.want == null) { L.push(['Sit a while', () => { go('down'); play('Sit_Floor_Down', .3, true); S.busy = clips.Sit_Floor_Down.getClip().duration; say(near ? 'You put the lantern down. After a while, the lake does most of the talking.' : 'You put the lantern down. Nobody needs you anywhere.') }, 1]); if (near) L.push(['Walk back', () => { S.want = 5.2; say('') }, 1]) }
  acts(L);
}
const keys = {}; let hold = 0;
addEventListener('keydown', e => { if (/^(Arrow(Left|Right)|Key[AD])$/.test(e.code) && !e.metaKey && !e.ctrlKey) { keys[e.code] = 1; e.preventDefault() } }); addEventListener('keyup', e => delete keys[e.code]); addEventListener('blur', () => { for (const k in keys) delete keys[k]; hold = 0 });
renderer.domElement.addEventListener('pointerdown', e => { const p = hero ? hero.position.clone().project(cam) : {x: 0}; hold = (e.clientX / innerWidth * 2 - 1) < p.x ? -1 : 1 }); for (const x of ['pointerup', 'pointercancel']) addEventListener(x, () => hold = 0);
$('begin').onclick = () => { wake(); $('intro').style.opacity = 0; setTimeout(() => $('intro').hidden = true, 900); $('mute').hidden = false; go('walk'); say('Hold the arrow keys, or press where you want to go.') };

const eye = V(0, 0, 0), look = V(0, 0, 0), tmp = V(0, 0, 0), hand = V(0, 0, 0), low = V(0, 0, 0), qa = new T.Quaternion(), rest = V(0, 0, 0); let yaw = Math.PI / 2, stepAt = 0, first = true;
function update(dt) {
  const t = clock.t; U.time.value = t; grade.uniforms.time.value = t; grade.uniforms.k.value = ease(t / 2.2);
  // walking
  let k = (keys.ArrowRight || keys.KeyD ? 1 : 0) - (keys.ArrowLeft || keys.KeyA ? 1 : 0) || hold; if (S.mode !== 'walk') k = 0; if (k) { S.want = null; if (line.startsWith('Hold')) say('') }
  if (!k && S.want != null && S.mode === 'walk') { const d = S.want - S.s; if (Math.abs(d) < .05) S.want = null; else k = Math.sign(d) }
  if ((S.s >= LEN - .01 && k > 0) || (S.s <= 2 && k < 0)) k = 0;
  S.speed = mix(S.speed, k * 1.32, 1 - Math.exp(-dt * 7)); if (Math.abs(S.speed) < .02) S.speed = 0; if (k) S.dir = k;
  S.s = clamp(S.s + S.speed * dt, 2, LEN); const p = at(S.s), q = at(clamp(S.s + .15 * S.dir, 0, LEN)), dock = S.s > DOCK + 1.2;
  if (S.mode === 'walk') { const w = Math.abs(S.speed) > .25; if (w) { play('Walking_A', .25); clips.Walking_A.timeScale = Math.abs(S.speed) * 1.02 } else play('Idle', .35);
    if (w && (stepAt += Math.abs(S.speed) * dt) > .56) { stepAt = 0; foot(dock) } }
  if (S.mode === 'down' && t - S.since > S.busy - .1) { go('sit'); play('Sit_Floor_Idle', .3) } if (S.mode === 'up' && t - S.since > S.busy - .15) { go('walk'); play('Idle', .3) }
  if (S.s > LEN - .8 && !S.arrived) { S.arrived = true; say('Two sisters, one boat, back to back.') } if (S.s < DOCK - 2 && S.arrived) { S.arrived = false; S.talk = 0; sisters.forEach(q => q.to = 0) }
  menu();
  let aim = Math.atan2(q.x - p.x, q.z - p.z); const still = !k && !S.speed; if (still) aim = S.s > LEN - .8 ? 1.25 : S.mode === 'walk' ? aim : .5; if (S.mode === 'sit' || S.mode === 'down') aim = S.s > LEN - .8 ? .75 : .35;
  yaw += Math.atan2(Math.sin(aim - yaw), Math.cos(aim - yaw)) * (1 - Math.exp(-dt * 5)); p.y = floorAt(p); hero.position.copy(p); hero.rotation.y = yaw; U.who.value.copy(p); mixer.update(dt);
  // cloak and lantern swing on springs
  const pull = clamp(Math.abs(S.speed) * .3 + Math.sin(t * 1.7) * .035 + .03, 0, .6), sat = S.mode === 'sit' || S.mode === 'down' ? .5 : 0;
  cl.v += ((pull + sat - cl.x) * 60 - cl.v * 7) * dt; cl.x += cl.v * dt;
  for (const n of ['cloak1', 'cloak2']) { const b = bones[n]; if (!b) continue; b.quaternion.copy(b.userData.bind); b.rotateX((n === 'cloak1' ? .8 : .45) * cl.x) }
  hero.updateMatrixWorld(true); (bones.handslotl || bones['handslot.l'] || bones.handl).getWorldPosition(hand);
  const down = S.mode === 'sit' || (S.mode === 'down' && t - S.since > .55) || (S.mode === 'up' && t - S.since < .8); rest.set(Math.sin(yaw + .75) * .62, 0, Math.cos(yaw + .75) * .62).add(p); rest.y = floorAt(rest) + .36;
  swing.v += (-S.speed * .25 + Math.sin(t * 4.7) * Math.abs(S.speed) * .22 - swing.x * 9 - swing.v * 1.6) * dt * 4; swing.x += swing.v * dt; if (first) low.copy(hand); low.lerp(down ? rest : hand, down || S.mode === 'up' ? 1 - Math.exp(-dt * 9) : 1); lantern.position.copy(low); lantern.rotation.set(0, yaw, down ? 0 : clamp(swing.x, -.4, .4));
  const fl = 1 + .07 * Math.sin(t * 11) + .05 * Math.sin(t * 17.3); lampL.position.copy(low).y -= .2; lampL.position.x += Math.sin(yaw) * .22; lampL.position.z += Math.cos(yaw) * .22 + .12; lampL.intensity = 7.5 * fl; glows.lamp.position.copy(low); glows.lamp.position.y -= .23; glows.lamp.scale.setScalar(1.6 * fl); flame.scale.set(1, 1.9 * fl, 1); U.lamp.value.copy(lampL.position);
  // boat, sisters, mill
  boat.position.y = .02 + Math.sin(t * .9) * .025; boat.rotation.z = Math.sin(t * .7) * .018; boat.rotation.x = Math.sin(t * .85 + 1) * .03; glows.bl.rotation.z = Math.sin(t * 1.1) * .08; boat.updateMatrixWorld(true); glows.bl.getWorldPosition(tmp); tmp.y -= .3; glows.boat.position.copy(tmp); boatL.position.copy(tmp).z += .35; boatL.intensity = 9 * (1 + .05 * Math.sin(t * 9 + 2));
  for (const s of sisters) { s.m.update(dt); s.turn = mix(s.turn, s.to, 1 - Math.exp(-dt * 2.4)); s.head?.rotateY(s.turn * .75); s.head?.rotateX(s.to ? 0 : .12); s.chest?.rotateY(s.turn * .25) }
  for (const m of mists) { m.position.x += m.userData.v * dt; if (m.position.x > 34) m.position.x = -20 }
  moonL.position.set(p.x - 4, 11, p.z - 13); moonL.target.position.set(p.x, .6, p.z); fill.position.set(p.x + 4, 4, p.z + 9); fill.target.position.copy(p);
  // camera
  const tall = cam.aspect < 1, d = ease((S.s - DOCK + 1) / 4.6), sitk = S.mode === 'sit' || S.mode === 'down' ? 1 : 0, wide = S.mode === 'intro' ? 1 : 0;
  const ex = mix(p.x + (tall ? .35 : wide ? 2.7 : 1.1), tall ? 16 : 15.15, d), ey = mix(tall ? 1.95 : 1.55, tall ? 2.2 : 1.75, d) + wide * .35 - sitk * .25, ez = mix(tall ? 8.4 : 6.6, tall ? 10.6 : 3.9, d) + wide * 1.7 - sitk * (tall ? 1 : .7);
  tmp.set(ex, ey, ez); if (first) eye.copy(tmp); eye.lerp(tmp, 1 - Math.exp(-dt * 1.5)); tmp.set(mix(p.x + (tall ? 0 : wide ? 2.5 : .75), tall ? 15.95 : 15.45, d), mix(tall ? 1.75 : 1.5, tall ? 1.6 : 1.35, d) + wide * .35 - sitk * .1, mix(-1.4, -3.9, d)); if (first) look.copy(tmp); look.lerp(tmp, 1 - Math.exp(-dt * 1.8));
  cam.position.copy(eye); if (!calm) { cam.position.x += Math.sin(t * .31) * .045; cam.position.y += Math.sin(t * .43) * .03 } cam.lookAt(look); sky.position.copy(cam.position);
  const w = water.material.uniforms; w.time.value = t; w.eye.value.copy(cam.position); w.boat.value.copy(boat.position); first = false;
}
// lower the resolution a step at a time if the device is struggling
let slow = 0, fast = 0, prev = 0; function frame(t) { const raw = (t - prev) / 1000 || .016; prev = t; if (!window.HOLD) { const dt = Math.min(raw, .05); clock.t += dt; update(dt); comp.render(); if (!document.hidden && raw < .5) { slow = raw > .03 ? slow + 1 : Math.max(0, slow - 1); if (slow > 45 && ratio > .7) { slow = 0; ratio *= .82; size() } } } requestAnimationFrame(frame) }
load().then(A => { build(A); for (const n of ['cloak1', 'cloak2']) if (bones[n]) bones[n].userData.bind = bones[n].quaternion.clone(); $('begin').disabled = false; $('begin').textContent = 'Pick up the lantern'; requestAnimationFrame(frame);
  window.LAKE = {S, step(n, dt = .033) { for (let i = 0; i < n; i++) { clock.t += dt; update(dt) } comp.render() }, info: () => renderer.info.render, LEN, DOCK} })
  .catch(e => { console.error(e); $('begin').textContent = 'The scene didn’t load. Refresh to try again.' });
