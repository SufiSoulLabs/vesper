// Does the music really follow the game? Drives each state, then measures what comes out of the speakers. It cannot say whether it is beautiful.
// node soundcheck.js [URL]     serve this folder on port 8124 first
const { chromium } = require('playwright'), url = process.argv[2] || 'http://127.0.0.1:8124/';
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] }), p = await b.newPage({ viewport: { width: 320, height: 200 } }); let bad = 0;
  p.on('pageerror', e => { bad++; console.log('ERR', e.message); });
  await p.addInitScript(() => { const c = AudioNode.prototype.connect; AudioNode.prototype.connect = function (d, ...a) { if (d === this.context.destination && !window.ear) { window.ear = this.context.createAnalyser(); ear.fftSize = 8192; c.call(this, ear); } return c.call(this, d, ...a); }; });
  await p.goto(url); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 40000 }); await p.evaluate(() => { vesper.job.tick = () => {}; Sound.start(); });
  await p.waitForFunction(() => Sound.now().score, null, { timeout: 20000 }); await p.waitForTimeout(1500);
  const check = async (name, set, ms, playing, fight) => {
    await p.evaluate(set); await p.waitForTimeout(ms);
    const r = await p.evaluate(async () => { const d = new Float32Array(8192); let s = 0, k = 0, peak = 0; for (let i = 0; i < 14; i++) { ear.getFloatTimeDomainData(d); for (const v of d) { s += v * v; k++; peak = Math.max(peak, Math.abs(v)); } await new Promise(r => setTimeout(r, 90)); } return { db: 10 * Math.log10(s / k), peak, now: Sound.now() }; });
    const ok = r.now.playing === playing && !!r.now.fight === fight && r.db > -40 && r.peak < .98; if (!ok) bad++;
    console.log(ok ? 'ok   ' : 'WRONG', name.padEnd(11), 'loudness', r.db.toFixed(1), 'dB  peak', r.peak.toFixed(2), ' playing', r.now.playing, r.now.fight ? '+ fight' : '');
  };
  await check('city', '0', 1500, 'city', false); await check('fight', 'window.t = setInterval(() => Sound.heat(1), 16)', 5200, 'city', true);
  await check('calm again', 'clearInterval(t); window.t = setInterval(() => Sound.heat(0), 16)', 8500, 'city', false);
  await check('boss', 'Sound.boss(true)', 3500, 'boss', false); await check('airship', "Sound.boss('ship')", 3500, 'ship', false); await check('give', "Sound.boss(false); Sound.mood('give')", 3000, 'give', false); await check('keep', "Sound.mood('keep')", 3000, 'keep', false); await check('home', "Sound.mood('')", 4500, 'city', false);
  await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAILED', e.message.slice(0, 300)); process.exit(1); });
