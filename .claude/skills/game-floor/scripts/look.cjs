// Photographs any page after any steps.   node look.cjs URL OUT_PREFIX [WIDTHxHEIGHT] [STEPS.json]
// STEPS: a list of { run: 'code in the page', until: 'expression that becomes true', keys: '+KeyW -KeyW', tap: [x, y], wait: ms, shot: true }. Every part is optional. No steps: one picture.
// Prints what `run` returns and every error of the page, and fails if there was one. Needs Playwright with Chromium. Phone sizes (under 500 wide or high) get touch.
const { chromium } = require('playwright'), fs = require('fs'), [, , url, out, size = '1280x720', file] = process.argv;
if (!url || !out) { console.log('node look.cjs URL OUT_PREFIX [WIDTHxHEIGHT] [STEPS.json]'); process.exit(1); }
(async () => {
  const [width, height] = size.split('x').map(Number), phone = Math.min(width, height) < 500, steps = file ? JSON.parse(fs.readFileSync(file, 'utf8')) : [{ wait: 1500, shot: true }]; let bad = 0, n = 0;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  try {
    const p = await (await b.newContext({ viewport: { width, height }, hasTouch: phone, isMobile: phone })).newPage();
    p.on('pageerror', e => { bad++; console.log('ERROR', e.message.slice(0, 400)); }); p.on('console', m => { if (m.type() === 'error') { bad++; console.log('ERROR', m.text().slice(0, 400)); } });
    await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); });   // a captured mouse makes a hidden browser crawl
    await p.goto(url);
    for (const s of steps) {
      if (s.until) await p.waitForFunction(s.until, null, { timeout: s.ms || 60000, polling: 50 });
      if (s.run) { const r = await p.evaluate(s.run); if (r != null) console.log(typeof r === 'string' ? r : JSON.stringify(r)); }
      if (s.keys) for (const k of s.keys.split(' ')) await (k[0] === '-' ? p.keyboard.up(k.slice(1)) : p.keyboard.down(k.replace('+', '')));
      if (s.tap) await (phone ? p.touchscreen.tap(...s.tap) : p.mouse.click(...s.tap));
      if (s.wait) await p.waitForTimeout(s.wait);
      if (s.shot) await p.screenshot({ path: `${out}${n++}.png`, timeout: 60000 });
    }
  } catch (e) { bad++; console.log('STOPPED', e.message.slice(0, 400)); } finally { await b.close(); }
  console.log(`${n} pictures, ${bad} errors`); if (bad) process.exitCode = 1;
})();
