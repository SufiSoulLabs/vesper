// His faces, close, as the game paints them: node faces.cjs PORT OUT [plain,warm,wry,...]. One sheet, OUT/faces.png. A face is any mix, as warm+blink*.4, and @left, @right, @up or @down turns his eyes: sorrow@down.
// It fails when a face changes nothing, or when his eyes do not move.
const seen = {}, { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const [,, port, out, list = 'plain,warm,wry,sorrow,smile,effort,awe,sorrow@down,plain@left,plain@right,warm@down,wry@right'] = process.argv;
(async () => {
  fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 420, height: 480 } }), errs = [], pics = [], bad = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (/THREE.*(rror|valid)/.test(m.text())) errs.push(m.text().slice(0, 900)); });
  await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); }); await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 60000 });
  await p.evaluate(() => { const raf = window.requestAnimationFrame.bind(window); let t = performance.now(); const q = []; window.requestAnimationFrame = f => q.push(f); window.__step = k => { for (; k > 0; k--) { t += 1000 / 60; for (const f of q.splice(0)) f(t); } }; setInterval(() => { if (!window.__own) window.__step(1); }, 16);
    const g = vesper.gl, r = g.render.bind(g); g.render = (a, c) => { if (!window.__dark) r(a, c); }; window.__cam = null; const f = vesper.finish;
    const place = () => { if (!window.__cam || window.__dark) return; const [az, di, up, at, fov = 36] = window.__cam, c = vesper.cam, h = vesper.P.show, w = Math.atan2(vesper.P.lead.z, vesper.P.lead.x) + az; c.position.set(h.x + Math.cos(w) * di, h.y + up, h.z + Math.sin(w) * di); c.up.set(0, 1, 0); c.fov = fov; c.clearViewOffset(); c.updateProjectionMatrix(); c.lookAt(h.x, h.y + at, h.z); c.updateMatrixWorld(); vesper.U.uCam.value.copy(c.position); };
    for (const k of ['mirror', 'draw']) { const d = f[k].bind(f); f[k] = (...a) => { place(); if (window.__face) { window.__face(); const V = vesper, e = V.eyes; e.now.copy(e.front); e.after(1, window.__eyes, V.bones.Head); V.hero().updateMatrixWorld(true); } return d(...a); }; } });
  await p.click('#go'); await p.waitForTimeout(400); await p.evaluate(() => { vesper.why && vesper.why.finish(); window.__own = true; });
  const run = k => p.evaluate(k => { window.__dark = true; window.__step(k); }, k);
  await run(20); await p.evaluate(() => { const h = vesper.world.home; vesper.put(h.x, h.h + .1, h.z + 9); }); await run(60);
  await p.addStyleTag({ content: 'body>*:not(canvas){opacity:0!important}' });
  for (const name of list.split(',')) {
    const [mix, to] = name.split('@'), want = {}; for (const m of mix.split('+')) { const [k, much = 1] = m.split('*'); if (k !== 'plain') want[k] = +much; }
    const moved = await p.evaluate(([want, to]) => { const V = vesper, f = V.faces[0]; window.__own = true; window.__face = () => { for (const k in f.morphTargetDictionary) f.morphTargetInfluences[f.morphTargetDictionary[k]] = want[k] || 0; }; V.alone.reset(); window.__dark = false;
      const h = V.bones.Head.getWorldPosition(V.P.show.clone()), l = V.P.lead, side = { x: -l.z, z: l.x }, k = { left: [-1, 0], right: [1, 0], up: [0, 1], down: [0, -1] }[to] || [0, 0];
      window.__eyes = h.clone().addScaledVector(l, 2).add({ x: side.x * k[0] * 1.6, y: k[1] * 1.4 + .05, z: side.z * k[0] * 1.6 }); window.__cam = [.22, 1.15, 1.72, 1.66, 34]; window.__step(1); const e = V.bones.L_Eye.quaternion.toArray().map(x => +x.toFixed(3)); window.__cam = null; return [Object.keys(want).filter(k => !(k in f.morphTargetDictionary)), e]; }, [want, to]);
    if (moved[0].length) bad.push('no such face: ' + moved[0]); seen[to || 'ahead'] = moved[1].join(); const f = path.join(out, name.replace(/[^a-z0-9@.]/g, '_') + '.png'); await p.screenshot({ path: f }); pics.push(f); }
  if (new Set(Object.values(seen)).size < Object.keys(seen).length) bad.push('his eyes do not move ' + JSON.stringify(seen));
  if (new Set(pics.map(f => fs.readFileSync(f).toString('base64'))).size < pics.length) bad.push('two faces are the same picture');
  if (errs.length) bad.push(...new Set(errs)); execFileSync('python3', [path.join(__dirname, '../../.claude/skills/game-floor/scripts/sheet.py'), path.join(out, 'faces.png'), ...pics], { env: { ...process.env, COLS: 4 } });
  console.log(path.join(out, 'faces.png'), bad.length ? 'WRONG: ' + bad.join('; ') : 'OK'); await b.close(); process.exit(bad.length ? 1 : 0);
})();
