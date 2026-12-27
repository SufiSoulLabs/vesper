// What he does when nobody is watching: node alone.cjs PORT OUT [lamp|seam] [seconds,seconds,...] [far|near|face]. Serve the build first. One strip, OUT/strip.png.
// And it says whether it began by itself, whether his eyes are on his hand, and whether it stops the moment he is needed. It fails if not.
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const [,, port, out, what = 'lamp', list = '1,1.6,2.8,4.1,5.4,6.6,7.6,8.6', how = 'near'] = process.argv, times = list.split(',').map(Number);
(async () => {
  fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 420, height: 480 } }), errs = [], pics = [], bad = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (/THREE.*(rror|valid)/.test(m.text())) errs.push(m.text().slice(0, 900)); });
  await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); }); await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 60000 });
  await p.evaluate(() => { const raf = window.requestAnimationFrame.bind(window); let t = performance.now(); const q = []; window.requestAnimationFrame = f => q.push(f); window.__step = k => { for (; k > 0; k--) { t += 1000 / 60; for (const f of q.splice(0)) f(t); } }; setInterval(() => { if (!window.__own) window.__step(1); }, 16);
    const g = vesper.gl, r = g.render.bind(g); g.render = (a, c) => { if (!window.__dark) r(a, c); }; window.__cam = null; const f = vesper.finish;
    const place = () => { if (!window.__cam || window.__dark) return; const [az, di, up, at, fov = 36] = window.__cam, c = vesper.cam, h = vesper.P.show, w = Math.atan2(vesper.P.lead.z, vesper.P.lead.x) + az; c.position.set(h.x + Math.cos(w) * di, h.y + up, h.z + Math.sin(w) * di); c.up.set(0, 1, 0); c.fov = fov; c.clearViewOffset(); c.updateProjectionMatrix(); c.lookAt(h.x, h.y + at, h.z); c.updateMatrixWorld(); vesper.U.uCam.value.copy(c.position); };
    for (const k of ['mirror', 'draw']) { const d = f[k].bind(f); f[k] = (...a) => { place(); return d(...a); }; } });
  await p.click('#go'); await p.waitForTimeout(400); await p.evaluate(() => { vesper.why && vesper.why.finish(); window.__own = true; });
  const run = k => p.evaluate(k => { window.__dark = true; window.__step(k); }, k), CAM = { near: [.45, 3.2, 1.75, 1.28], face: [.35, 1.7, 1.72, 1.55], far: [.6, 5.6, 1.3, .92], back: null };
  await run(20); await p.evaluate(() => { const h = vesper.world.home; vesper.put(h.x, h.h + .1, h.z + 9); }); await run(60);
  await p.addStyleTag({ content: 'body>*:not(canvas){opacity:0!important}' });
  if (what === 'seam') await p.evaluate(() => { vesper.alone.next = 'seam'; });
  let began = 0; for (let i = 0; i < 200 && !began; i++) { await run(6); if (await p.evaluate(() => vesper.alone.on)) began = i; } if (!began) bad.push('it never began');
  for (const t of times) { for (let i = 0; i < 400 && await p.evaluate(t => vesper.alone.t < t && !!vesper.alone.on, t); i++) await run(1); await p.evaluate(c => { window.__cam = c; window.__dark = false; window.__step(1); window.__cam = null; }, CAM[how]); const f = path.join(out, `${what}-${how}-${t}.png`); await p.screenshot({ path: f }); pics.push(f); }
  await p.evaluate(w => { vesper.alone.reset(); vesper.alone.next = w; }, what); await run(500); const now = await p.evaluate(() => vesper.alone.on), pose = () => p.evaluate(() => [vesper.now.pose, vesper.alone.on, vesper.alone.k]);
  if (now) { await p.evaluate(() => dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW' }))); await run(5); const q = await pose(); if (q[1] || /lamp|seam/.test(q[0])) bad.push('he does not stop for the player: ' + q); await run(25); const e = await pose(); if (e[2] > .05) bad.push('the light stays in his hand while he runs: ' + e[2]); } else bad.push('it did not come a second time');
  if (errs.length) bad.push(...new Set(errs)); execFileSync('python3', [path.join(__dirname, '../../.claude/skills/game-floor/scripts/sheet.py'), path.join(out, 'strip.png'), ...pics], { env: { ...process.env, COLS: 4 } });
  console.log(path.join(out, 'strip.png'), '| began after', (began * .1).toFixed(1), 's |', bad.length ? 'WRONG: ' + bad.join('; ') : 'OK'); await b.close(); process.exit(bad.length ? 1 : 0);
})();
