// A player that finishes the whole mission with real keys, to prove it can be won and to time it.
// node bot.js [SECONDS_BETWEEN_DASHES=0] [give|keep] [burn] [notruck] [at=X,Z district] [URL]     serve this folder on port 8124 first. Without a graphics card a run takes one to three minutes
const { chromium } = require('playwright');
const at = process.argv.find(a => a.startsWith('at='))?.slice(3).split(',').map(Number);
const args = process.argv.slice(2), slow = +args.find(a => /^[\d.]+$/.test(a)) || 0, want = args.includes('keep') ? 'keep' : 'give', burns = args.includes('burn'), url = args.find(a => a.startsWith('http')) || 'http://127.0.0.1:8124/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 240, height: 150 } }), K = p.keyboard; let errors = 0, last = '', ready = 0, roam = 0;   // tiny window: without a graphics card, small is fast
  p.on('pageerror', e => { errors++; console.log('ERR', e.message); });
  await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); });
  if (at) await p.addInitScript(at => { if (!localStorage.getItem('vesper-city')) localStorage.setItem('vesper-city', JSON.stringify({ at, done: {}, told: [] })); }, at);
  await p.goto(url); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 40000 });
  await p.click('#go'); await p.waitForTimeout(100); await p.evaluate(() => vesper.comic.skip());
  const began = Date.now(); let q; await K.down('w');
  while (Date.now() - began < 480000) {
    if (await p.evaluate(() => vesper.comic.on)) { await p.waitForTimeout(400); await p.evaluate(() => vesper.comic.skip()); await K.up('w'); await K.down('w'); continue; }
    if (args.includes('notruck')) await p.evaluate(() => vesper.job.chase.reset());
    q = await p.evaluate(sloppy => {                                    // look at the nearest drone, or the lamp once they are gone
      const n = vesper.now, j = n.job; let goal = null, d = 1e9;
      if (j.stage === 'lamp') goal = vesper.job.lamp.toArray(); else if (j.stage === 'ship' && j.ship.on && !j.ship.hearts) goal = [j.ship.p[0], j.ship.p[1] + 18, j.ship.p[2]]; else for (const f of vesper.job.foes) if (f.hp > 0) { const k = Math.hypot(f.p.x - n.p[0], f.p.y - n.p[1], f.p.z - n.p[2]); if (k < d) { d = k; goal = f.p.toArray(); } }
      if (goal) { const x = goal[0] - n.p[0], y = goal[1] - n.p[1] - 1, z = goal[2] - n.p[2], w = sloppy ? .22 : 0; vesper.aim(Math.atan2(-x, -z) + (Math.random() - .5) * w, -Math.atan2(y, Math.hypot(x, z)) * .8 + (Math.random() - .5) * w); d = Math.hypot(x, y, z); }
      return { stage: j.stage, cages: j.cages, light: j.light, hits: j.hurts, burned: j.burned, choosing: j.choosing, choice: j.choice, d, mode: n.mode, time: n.time, charge: n.charge, up: goal ? goal[1] - n.p[1] : 0, trucks: vesper.job.chase.stopped, umbra: vesper.city.umbra, owed: vesper.city.owed, hearts: j.ship.hearts, out: j.ship.out, rider: j.ship.rider, flying: j.stage === 'ship' && j.ship.on, dash: n.dash };
    }, slow);
    const s = `${q.stage}  cages ${q.cages}  light ${q.light}  hits ${q.hits}  burned ${q.burned}  ${q.flying ? `ship ${q.hearts}, roofs out ${q.out}` : ''}`; if (s !== last) { last = s; console.log(q.time.toFixed(1).padStart(6), s); }
    if (q.choice) break;
    if (q.choosing) { const k = want === 'keep' ? 'Shift' : 'e'; await K.up('w'); await K.down(k); await p.waitForTimeout(2500); await K.up(k); continue; }
    if (q.flying && ((!q.hearts && q.rider && q.mode !== 'air') || (q.up > 34 && q.time > roam && q.mode !== 'air' && q.mode !== 'rail'))) {   // too far below: drink a building and launch at it. Standing on it with the cages gone: drink the ship
      await K.up('w'); await K.down('e'); const t = Date.now(); let c = 0, last = -1; while (Date.now() - t < 14000) { await p.waitForTimeout(150); c = await p.evaluate(() => vesper.now.drain ? vesper.now.charge : -1); if (c >= 1 || c < 0) break; } if (c >= 1) await p.evaluate(() => { const n = vesper.now, s = n.job.ship, f = vesper.job.foes.filter(f => f.heart && f.hp > 0)[0], g = f ? f.p.toArray() : [s.p[0], s.p[1] + 30, s.p[2]], x = g[0] - n.p[0], z = g[2] - n.p[2]; vesper.aim(Math.atan2(-x, -z), -Math.max(0, Math.atan2(g[1] - n.p[1], Math.hypot(x, z)) - .25)); }); await K.up('e'); await K.down('w'); if (c < 0) { roam = q.time + 2.5; await K.press('Space'); } continue; }
    if (burns && q.light > 0 && q.d < 40 && q.stage === 'cages') await K.press('q');
    else if (q.d < 44 && q.stage !== 'lamp' && q.time >= ready) { ready = q.time + slow; await K.press('Shift'); }
    else if (q.mode === 'ground') { await K.up('Space'); await K.down('Space'); }
    await p.waitForTimeout(120);
  }
  console.log(q.choice ? 'FINISHED' : 'NOT FINISHED', JSON.stringify(q), 'errors', errors); await b.close(); process.exit(q.choice && !errors ? 0 : 1);
})().catch(e => { console.log('FAILED', e.message.slice(0, 300)); process.exit(1); });
