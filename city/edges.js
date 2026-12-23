// The unhappy paths, with real input: node edges.js URL OUT. Falling, running out of light, a phone held sideways.
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }); let bad = 0;
  const check = (n, ok, d) => { console.log(ok ? 'ok  ' : 'FAIL', n, JSON.stringify(d)); if (!ok) bad++; };
  const open = async o => { const c = await b.newContext(o), p = await c.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => m.type() === 'error' && p.errs.push(m.text())); await p.goto(url); await p.waitForFunction(() => window.vesper, null, { timeout: 20000 }); await p.waitForTimeout(800); return p; };
  const now = p => p.evaluate(() => window.vesper.now);
  const p = await open({ viewport: { width: 960, height: 540 } }); await p.locator('.go:visible').first().click(); await p.waitForTimeout(500);
  const a = await now(p); for (let i = 0; i < 14; i++) { await p.keyboard.press('j'); await p.waitForTimeout(380); } const e = await now(p); check('light runs down when you blast', e.light < 30 && e.state === 'play', [a.light, e.light]);
  await p.waitForTimeout(3500); const r = await now(p); check('you can always recover a little', r.light >= 20, r.light);
  await p.keyboard.down('d'); let fell = false, max = 0; for (let i = 0; i < 150 && !fell; i++) { await p.waitForTimeout(80); const n = await now(p); max = Math.max(max, n.x); if (n.x < max - 60) fell = true; } await p.keyboard.up('d'); await p.waitForTimeout(700); const f = await now(p); check('falling puts you back on the roof', fell && f.y < 900 && f.state === 'play', [max, f.x, f.y]); check('no errors', !p.errs.length, p.errs);
  const q = await open({ viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true }); await q.screenshot({ path: out + '/side_title.png' }); await q.locator('.go:visible').first().tap(); await q.waitForTimeout(700);
  const box = await q.locator('#R').boundingBox(), cd = await q.context().newCDPSession(q), x0 = (await now(q)).x; await cd.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: box.x + 30, y: box.y + 30 }] }); await q.waitForTimeout(1500); await q.screenshot({ path: out + '/side_play.png' }); await cd.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  const x1 = (await now(q)).x; check('sideways phone: touch runs', x1 > x0 + 100, [x0, x1]); check('sideways phone: no errors', !q.errs.length, q.errs); await b.close(); process.exit(bad ? 1 : 0);
})();
