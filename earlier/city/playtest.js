// Plays the whole level with real keys: node playtest.js URL OUT take|leave hospital|homes|keep [phone|side]
const { chromium } = require('playwright');
(async () => {
  const [url, out, style, choice, phone] = process.argv.slice(2), tag = `${style}_${choice}`;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), c = await b.newContext({ viewport: phone === 'side' ? { width: 844, height: 390 } : phone ? { width: 390, height: 800 } : { width: 960, height: 540 }, hasTouch: !!phone, isMobile: !!phone }), p = await c.newPage(), errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('requestfailed', r => errs.push('failed ' + r.url()));
  await p.goto(url); await p.waitForFunction(() => !document.getElementById('go').disabled); await p.click('#go');
  const down = {}, set = async (k, v) => { if (!!down[k] === v) return; down[k] = v; await (v ? p.keyboard.down(k) : p.keyboard.up(k)); }, now = () => p.evaluate(() => window.vesper.now), shot = async n => { try { await p.screenshot({ path: `${out}/${tag}_${n}.png` }); } catch (e) { errs.push('shot ' + n); } };
  const roofs = [[-500, 980], [1130, 1770], [2500, 3220], [3400, 3960], [4500, 5260], [5420, 5940], [6740, 7680], [7840, 9540]], marks = [[700, 'lamp'], [1900, 'rail'], [2760, 'fight'], [4200, 'glide'], [5560, 'small'], [7000, 'arcade'], [8100, 'last']]; let jumpAt = 0, fire = 0, t0 = Date.now(), n, seen = new Set(), falls = 0, stuck = 0;
  while (Date.now() - t0 < 105000) {
    n = await now(); if (n.state !== 'play') break; if (n.falls > falls) { falls = n.falls; console.log(tag, 'fell near', n.x); }
    for (const [x, m] of marks) if (n.x > x && !seen.has(m)) { seen.add(m); await shot(m); }
    const boss = n.boss > 0, foe = n.foes.find(f => Math.abs(f[0] - n.x) < 620), edge = roofs.find(r => n.x >= r[0] && n.x <= r[1]), T = Date.now();
    if (style === 'take' && n.near && !boss) { await set('ArrowRight', false); await p.keyboard.press('KeyE'); await p.waitForTimeout(1300); if (!seen.has('took')) { seen.add('took'); await shot('took'); } continue; }
    if (boss) { await set('ArrowRight', n.x < 8300 || (T / 1500 | 0) % 2 === 0); await set('ArrowLeft', n.x > 8900 || (T / 1500 | 0) % 2 === 1); if (n.boss < 7 && !seen.has('boss')) { seen.add('boss'); await shot('boss'); } }
    else { await set('ArrowLeft', false); await set('ArrowRight', !(foe && foe[0] - n.x < 420 && n.light > 12 && foe[0] > n.x - 40 && !n.rail)); }
    if (foe && n.light > 10 && T > fire) { fire = T + 420; await p.keyboard.press('KeyJ'); }
    const leap = edge && edge[1] - n.x < (edge[1] === 1770 ? 175 : 95) && !n.rail && !boss; if (leap && T > jumpAt) { jumpAt = T + 900; await set('Space', false); await set('ArrowRight', true); await set('Space', true); }
    if (boss && T > jumpAt) { jumpAt = T + 1300; await set('Space', false); await set('Space', true); }
    if (T > jumpAt - 100 && edge) await set('Space', false); if (!edge && !n.rail && n.move !== 'grind') await set('Space', true); await p.waitForTimeout(16);
  }
  for (const k in down) await set(k, false); n = await now(); console.log(tag, 'reached', n.state, 'x', n.x, 'in', (Date.now() - t0) / 1000 | 0, 's');
  if (n.state === 'pick') { await shot('pick'); await p.click(`[data-c=${choice}]`); await p.waitForTimeout(2300); await shot('after'); await p.waitForSelector('#end:not([hidden])', { timeout: 15000 }); await shot('end'); console.log(tag, (await p.innerText('#end')).replace(/\n+/g, ' | ')); await p.click('#again'); await p.waitForTimeout(400); n = await now(); console.log(tag, 'again', n.state, n.x, n.taken, n.look, n.light); }
  console.log(tag, 'errors', JSON.stringify(errs)); await b.close();
})();
