// His clothes may be red only while the darkness has him: node red.cjs PORT [OUT_PREFIX]. Two fights in which he refuses it (E held whenever it calls) and two in which he does not. Counts pictures with red on him and no darkness at work. OUT_PREFIX: a picture of an ordinary blow and of the takeover
const { chromium } = require('playwright'), [,, port, out] = process.argv; (async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: out ? { width: 960, height: 540 } : { width: 240, height: 136 } }); let errs = 0; p.on('pageerror', e => { if (errs++ < 3) console.log('ERR', e.stack.slice(0, 300)); });
  await p.addInitScript(() => { localStorage.clear(); Element.prototype.requestPointerLock = () => Promise.resolve(); let t = 0; const raf = requestAnimationFrame.bind(window), q = []; window.__hold = false; window.requestAnimationFrame = f => window.__hold ? q.push(f) : raf(n => { t = n; f(n); }); window.__s = k => { for (let i = 0; i < k; i++) { t += 1000 / 30; const l = q.splice(0); for (const f of l) f(t); } }; });
  let wrong = 0; const took = {};
  for (const refuse of [1, 0]) {
    await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 60000 }); await p.click('#go'); await p.waitForFunction(() => vesper.now.why > .3); await p.evaluate(() => { vesper.why.finish(); window.__hold = true; window.__r = vesper.gl.render.bind(vesper.gl); vesper.gl.render = () => {}; }); await p.waitForTimeout(300);
    await p.addStyleTag({ content: 'body>*:not(canvas){opacity:0!important}' });
  for (const n of [4, 7]) {
    const run = (n, refuse, stop) => p.evaluate(([n, refuse, stop]) => { const V = vesper, J = V.job, P = V.P, w = V.will, G = V.world.groups.filter(g => J.can(g) && g.h > 45); if (n) { while (J.freed.length < n) { const g = G.shift(); if (!g) break; J.take(g); } J.taken = n; J.beaten = J.read = n - 1; J.foe = null; for (const q of J.all) q.on = false; window.__f = { began: 0, idle: 0, o: { n, refuse, pictures: 0, red: 0, wrong: 0, states: {} } }; }
      const f = window.__f, key = on => dispatchEvent(new KeyboardEvent(on ? 'keydown' : 'keyup', { code: 'KeyE', key: 'e', bubbles: true })); let e = 0;
      for (let i = 0; i < 4000; i++) { __s(1); if (J.foe) { f.began = 1; J.safe = 1; } else if (f.began) return { ...f.o, done: true }; if (!f.began) continue;
        const red = V.U.uLost.value > .08, busy = !!w.state; f.idle = busy ? 0 : f.idle + 1; f.o.pictures++; if (red) f.o.red++; if (busy) f.o.states[w.state] = (f.o.states[w.state] || 0) + 1; if (red && f.idle > 30) f.o.wrong++;   // a second to run out of him again
        if (refuse && (w.state === 'call') !== !!e) key(e = w.state === 'call' ? 1 : 0);
        if (stop === 'blow' && !busy && f.idle > 45 && P.combo && P.moveT > .1 && P.moveT < .2 || stop === 'taken' && w.state === 'loose' && V.U.uLost.value > .7 && P.combo) return f.o;
        if (!P.combo && !e && i % 9 === 0 && !P.move) { const F = J.all.filter(q => q.on && q.state !== 'home' && q.state !== 'rise').sort((a, b) => a.p.distanceTo(P.p) - b.p.distanceTo(P.p))[0]; if (F && F.p.distanceTo(P.p) < 26) V.fx.lunge(F); } }
      if (e) key(0); return f.o; }, [n, refuse, stop]);
    let r; if (out && n === 7) { for (const s of refuse ? ['blow'] : ['taken']) { r = await run(took[n + s + refuse] ? 0 : n, refuse, s); await p.evaluate(() => { vesper.gl.render = window.__r; __s(1); vesper.gl.render = () => {}; }); await p.screenshot({ path: out + s + '.png' }); } if (!r.done) r = await run(0, refuse, ''); } else r = await run(n, refuse, '');
    wrong += r.wrong; console.log(JSON.stringify(r)); } }
  console.log(`red without the darkness: wrong ${wrong}, errors ${errs}`); await b.close(); process.exit(wrong || errs ? 1 : 0); })();
