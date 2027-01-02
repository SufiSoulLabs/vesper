// Plays a game with real keys and touches, takes pictures and fails on any error.   node library/parts/play.cjs PLAN.cjs OUT_FOLDER [scene ...]
// The plan: module.exports = { url, ready: 'expression that is true when it can be played', scenes: { walk: async t => { ... } }, phone: ['walk'], upright: ['walk'] }   phone: held sideways. upright: the way most people hold it
// JOBS=2 before it: fewer browsers at once, for a small machine
// In a scene: t.page, t.keys, t.see('expression'), t.until('expression', ms), t.shot('name'), t.must(true or false, 'what should be so')
// Wait for something to be true in the game, never for seconds: a machine without a graphics card runs many times slower.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'); const [, , file, out, ...only] = process.argv, plan = require(path.resolve(file)); fs.mkdirSync(out, { recursive: true });
const jobs = Object.keys(plan.scenes).filter(n => !only.length || only.includes(n)).flatMap(n => [[n, ''], ...['phone', 'upright'].filter(k => plan[k]?.includes(n)).map(k => [n, k])]); let bad = 0;
async function run(n, phone) {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] }), name = phone ? `${n}-${phone}` : n, faults = []; let i = 0;
  try {
    const x = await b.newContext(phone ? { viewport: phone === 'upright' ? { width: 390, height: 780 } : { width: 780, height: 360 }, hasTouch: true, isMobile: true } : { viewport: { width: 720, height: 430 } }), page = await x.newPage();
    page.on('pageerror', e => faults.push(e.message)); page.on('console', m => { if (m.type() === 'error') faults.push(m.text().slice(0, 400)); }); await page.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); });   // capturing the mouse makes a hidden browser crawl
    const until = async (e, ms = 20000) => page.waitForFunction(e, null, { timeout: ms, polling: 30 }).then(() => true, () => { faults.push(`never happened: ${e}`); return false; });
    const t = { page, phone: !!phone, keys: page.keyboard, see: e => page.evaluate(e), until, must: (v, w) => { if (!v) faults.push(`not so: ${w}`); }, shot: w => page.screenshot({ path: path.join(out, `${name}-${++i}-${w}.png`) }) };
    await page.goto(plan.url); if (await until(plan.ready, 60000)) await plan.scenes[n](t);
  } catch (e) { faults.push(e.message.split('\n')[0]); } finally { await b.close(); }
  if (faults.length) bad++; console.log(faults.length ? 'FAILED' : 'ok', name, faults.join(' | '));
}
(async () => { const work = async () => { while (jobs.length) await run(...jobs.shift()); }; await Promise.all(Array.from({ length: +(process.env.JOBS || 3) }, work)); process.exit(bad ? 1 : 0); })();   // four at once is the very most a machine without a graphics card can take
