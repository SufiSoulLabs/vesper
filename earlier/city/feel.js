// Measures the numbers that make it feel right, with real keys, against starting values from released games: node feel.js URL OUT
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await (await b.newContext({ viewport: { width: 960, height: 540 } })).newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(url); await p.waitForFunction(() => window.vesper); await p.waitForTimeout(800); await p.locator('.go:visible').first().click(); await p.waitForTimeout(400);
  const track = (key, ms) => p.evaluate(ms => new Promise(r => { const o = [], t = performance.now(), f = () => { const n = window.vesper.now; o.push([performance.now() - t, n.x, n.y, n.foes.length]); performance.now() - t < ms ? requestAnimationFrame(f) : r(o); }; f(); }), ms);
  await p.keyboard.down('d'); const run = await track('d', 700); await p.keyboard.up('d'); const top = (run.at(-1)[1] - run[run.length >> 1][1]) / (run.at(-1)[0] - run[run.length >> 1][0]) * 1000; await p.waitForTimeout(400);
  await p.keyboard.down('Space'); const j = await track('Space', 800); await p.keyboard.up('Space'); const y0 = j[0][2], hi = Math.min(...j.map(q => q[2])), apex = j.find(q => q[2] === hi)[0];
  console.log(`top speed ${top | 0}/s, jump ${y0 - hi} high, about ${(apex / 1000).toFixed(2)} s to the top (guide: 0.36), frames sampled ${run.length}, errors ${errs.length}`); await b.close();
})();
