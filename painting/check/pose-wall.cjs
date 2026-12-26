// Every pose in one picture, in seconds: his body in plain light, one row for each clip and one column for each angle, with the ground drawn in.
//   node painting/check/pose-wall.cjs BUILT_FOLDER OUT.png rest,fly:.2,punch:.1 [angles, 0 is the front] [close: 1 whole body, 3 a hand] [cell height] [bone to look at]
// For looking at the pose alone. pose-sheet.cjs shows it in the game's own paint, and that one has the last word.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const [,, dir, out, list, turns = '-70,-30,0,40,90,180', close = '1', cell = '230', bone = ''] = process.argv;
const page_ = `<!doctype html><meta charset=utf-8><body style="margin:0"><canvas></canvas><script type=importmap>{"imports":{"three":"./vendor/three.module.min.js"}}</script><script type=module>
import * as T from 'three'; import { GLTFLoader } from './vendor/GLTFLoader.js'; import { HERO } from './hero.js';
window.go = async (items, angles, close, cell, bone) => { const bin = await new Response(new Blob([Uint8Array.from(atob(HERO), c => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), g = await new GLTFLoader().parseAsync(bin, '');
 const W = Math.round(cell * .86), gl = new T.WebGLRenderer({ canvas: document.querySelector('canvas'), antialias: true, preserveDrawingBuffer: true }); gl.setSize(W * angles.length, cell * items.length); gl.setClearColor(0xb9b4cf); gl.setScissorTest(true);
 const s = new T.Scene(), body = new T.Group(); body.add(g.scene); body.rotation.y = -Math.PI / 2; s.add(body); g.scene.traverse(o => { if (o.isSkinnedMesh) { o.frustumCulled = false; const c = !!o.geometry.attributes.color; o.material = new T.MeshLambertMaterial({ vertexColors: c, color: c ? 0xffffff : 0xb87a55, side: 2 }); if (c) o.material.onBeforeCompile = m => { m.fragmentShader = m.fragmentShader.replace('#include <color_fragment>', 'diffuseColor.rgb *= pow(vColor.rgb, vec3(.62));'); }; } });
 const sun = new T.DirectionalLight(0xffffff, 2.6); s.add(sun, new T.HemisphereLight(0xffffff, 0x55506a, 1.5)); const floor = new T.GridHelper(2, 8, 0x55506a, 0x9a94b4); s.add(floor);
 const cam = new T.PerspectiveCamera(24, W / cell, .05, 50), mix = new T.AnimationMixer(g.scene), miss = [];
 items.forEach(([n, t], r) => { mix.stopAllAction(); const clip = g.animations.find(a => a.name === n); if (!clip) { miss.push(n); return; } const a = mix.clipAction(clip); a.play(); mix.setTime(0); a.time = Math.min(t, clip.duration - 1e-3); mix.update(0); s.updateMatrixWorld(true);
  const B = new T.Box3(), v = new T.Vector3(); g.scene.traverse(o => { if (o.isBone) B.expandByPoint(o.getWorldPosition(v)); }); const at = B.getCenter(new T.Vector3()); let one = null; if (bone) g.scene.traverse(o => { if (o.name === bone) one = o; }); if (one) one.getWorldPosition(at);
  angles.forEach((deg, c) => { const q = deg * Math.PI / 180, d = 3.35 / close; cam.position.set(at.x + Math.sin(q) * d, at.y + .10 * d, at.z + Math.cos(q) * d); cam.lookAt(at); sun.position.set(cam.position.x + Math.cos(q) * 2, 3 + at.y, cam.position.z - Math.sin(q) * 2); sun.target.position.copy(at); sun.target.updateMatrixWorld(); gl.setViewport(c * W, (items.length - 1 - r) * cell, W, cell); gl.setScissor(c * W, (items.length - 1 - r) * cell, W, cell); gl.render(s, cam); }); });
 return { miss, w: W * angles.length, h: cell * items.length }; }; window.up = 1;</script>`;
(async () => {
  const srv = http.createServer((q, r) => { const f = q.url.split('?')[0]; if (f === '/') { r.setHeader('content-type', 'text/html'); return r.end(page_); } const p = path.join(dir, path.normalize(f)); if (!fs.existsSync(p)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', 'text/javascript'); fs.createReadStream(p).pipe(r); }).listen(0);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction(() => window.up);
  const items = list.split(',').map(x => { const [n, t = '.6'] = x.split(':'); return [n, +t]; }), r = await p.evaluate(a => window.go(...a), [items, turns.split(',').map(Number), +close, +cell, bone]);
  await p.setViewportSize({ width: r.w, height: r.h }); await p.locator('canvas').screenshot({ path: out }); await b.close(); srv.close(); console.log(out, r.w + 'x' + r.h, r.miss.length ? 'missing ' + r.miss : '');
})();
