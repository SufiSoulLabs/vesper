// The tour: the same photographs every time, from places a player can stand, in every kind of district. Judge them with ../.claude/skills/game-floor/references/critic.md
// node tour.js OUT [kind ...]   needs the local server on port 8124
const { chromium } = require('playwright');
const [out, ...only] = process.argv.slice(2), AT = { uptown: [0, 0], slips: [1, 0], garden: [0, 1], blackout: [-1, 0], stacks: [0, -1] };
const SPOTS = [['corner', 19, .1, 19, .8, .02], ['road', 26, .1, 44, 0, .04], ['kerb', 32.5, .1, 60, 1.2, .0], ['above', 26, 30, 60, 0, .5], ['roof', 0, 'roof', 0, .6, .12], ['up', 26, .1, 26, 2.4, -.5]];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1000, height: 600 } }); let errors = 0; p.on('pageerror', e => { errors++; console.log('ERROR', e.message); });
  await p.goto('http://127.0.0.1:8124/index.html'); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 60000 }); await p.click('#go'); await p.evaluate(() => vesper.skip());
  for (let i = 0; i < 30 && await p.evaluate(() => vesper.now.page !== -1 || vesper.now.state !== 'play'); i++) { await p.waitForTimeout(300); await p.keyboard.press('Space'); } await p.waitForFunction(() => vesper.now.page === -1, null, { timeout: 30000 });
  await p.addStyleTag({ content: '#say,#ask,#mark,#lock,#hud,#jobline{display:none!important}' });
  for (const kind of only.length ? only : Object.keys(AT)) {
    await p.evaluate(at => { clearInterval(window.hold); vesper.city.at = at; vesper.rebuild(); }, AT[kind]); const real = await p.evaluate(() => vesper.now.place.kind); if (real !== kind) console.log('NOTE', kind, 'is', real);
    for (const [name, x, y, z, yaw, pitch] of SPOTS) {
      await p.evaluate(([x, y, z, yaw, pitch]) => { clearInterval(window.hold); const roof = Math.max(0, ...vesper.world.solids.filter(s => x > s.x0 && x < s.x1 && z > s.z0 && z < s.z1).map(s => s.y1 ?? s.h ?? 0)); window.hold = setInterval(() => { for (const f of vesper.job.foes) f.hp = 0; vesper.put(x, y === 'roof' ? roof + .1 : y, z); vesper.aim(yaw, pitch); }, 30); }, [x, y, z, yaw, pitch]);
      await p.waitForTimeout(1000); await p.screenshot({ path: `${out}/${kind}-${name}.png` });
    }
  } console.log('tour errors', errors); await b.close();
})();
