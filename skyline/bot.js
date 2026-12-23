// A player that finishes the whole mission with real keys, to prove it can be won and to time it.
// node bot.js [SECONDS_BETWEEN_DASHES=0] [give|keep] [burn] [URL]     serve this folder on port 8124 first. Without a graphics card a run takes one to three minutes
const { chromium } = require('playwright');
const args = process.argv.slice(2), slow = +args.find(a => /^[\d.]+$/.test(a)) || 0, want = args.includes('keep') ? 'keep' : 'give', burns = args.includes('burn'), url = args.find(a => a.startsWith('http')) || 'http://127.0.0.1:8124/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 240, height: 150 } }), K = p.keyboard; let errors = 0, last = '', ready = 0;   // tiny window: without a graphics card, small is fast
  p.on('pageerror', e => { errors++; console.log('ERR', e.message); });
  await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); });
  await p.goto(url); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 40000 });
  await p.click('#go'); await p.waitForTimeout(100); await p.evaluate(() => vesper.comic.skip());
  const began = Date.now(); let q; await K.down('w');
  while (Date.now() - began < 240000) {
    if (await p.evaluate(() => vesper.comic.on)) { await p.waitForTimeout(400); await p.evaluate(() => vesper.comic.skip()); await K.up('w'); await K.down('w'); continue; }
    q = await p.evaluate(sloppy => {                                    // look at the nearest drone, or the lamp once they are gone
      const n = vesper.now, j = n.job; let goal = null, d = 1e9;
      if (j.stage === 'lamp') goal = vesper.job.lamp.toArray(); else for (const f of vesper.job.foes) if (f.hp > 0) { const k = Math.hypot(f.p.x - n.p[0], f.p.y - n.p[1], f.p.z - n.p[2]); if (k < d) { d = k; goal = f.p.toArray(); } }
      if (goal) { const x = goal[0] - n.p[0], y = goal[1] - n.p[1] - 1, z = goal[2] - n.p[2], w = sloppy ? .22 : 0; vesper.aim(Math.atan2(-x, -z) + (Math.random() - .5) * w, -Math.atan2(y, Math.hypot(x, z)) * .8 + (Math.random() - .5) * w); d = Math.hypot(x, y, z); }
      return { stage: j.stage, cages: j.cages, light: j.light, hits: j.hurts, burned: j.burned, choosing: j.choosing, choice: j.choice, d, mode: n.mode, time: n.time };
    }, slow);
    const s = `${q.stage}  cages ${q.cages}  light ${q.light}  hits ${q.hits}  burned ${q.burned}`; if (s !== last) { last = s; console.log(q.time.toFixed(1).padStart(6), s); }
    if (q.choice) break;
    if (q.choosing) { const k = want === 'keep' ? 'Shift' : 'e'; await K.up('w'); await K.down(k); await p.waitForTimeout(2500); await K.up(k); continue; }
    if (burns && q.light > 0 && q.d < 40 && q.stage === 'cages') await K.press('q');
    else if (q.d < 44 && q.stage !== 'lamp' && q.time >= ready) { ready = q.time + slow; await K.press('Shift'); }
    else if (q.mode === 'ground') { await K.up('Space'); await K.down('Space'); }
    await p.waitForTimeout(120);
  }
  console.log(q.choice ? 'FINISHED' : 'NOT FINISHED', JSON.stringify(q), 'errors', errors); await b.close(); process.exit(q.choice && !errors ? 0 : 1);
})().catch(e => { console.log('FAILED', e.message.slice(0, 300)); process.exit(1); });
