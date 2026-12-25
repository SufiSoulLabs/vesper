// Pretend phones, from fast to very slow: node sharp-check.mjs. Each needs a fixed time for a picture plus some for every pixel, and grows hot after three minutes
import { makeSharp } from './sharp.js';
const phones = [['fast, 60 a second', 60, 2, 4], ['fast, 120 a second', 120, 2, 4], ['middling', 60, 4, 10], ['older', 60, 5, 20], ['slow', 60, 7, 34], ['very slow', 60, 12, 60], ['saves power', 30, 3, 9]];
let bad = 0; for (const [name, hz, fixed, pixel] of phones) { const s = makeSharp(1.5, { start: 1, cool: true }), b = 1000 / hz; s.idle(Array(14).fill(b / 1000)); let t = 0, past = 0, sizes = 0, late = 0, n = 0, rnd = 7; const gaps = [];
  while (t < 300000) { t += b; if (!s.due(t)) continue; const gap = (t - past) / 1000; past = t; if (s.tick(gap)) sizes++; if (t > 60000) { gaps.push(gap); } rnd = rnd * 16807 % 2147483647; const cost = (fixed + pixel * s.now ** 2) * (.9 + .2 * rnd / 2147483647) * (t > 180000 ? 1.3 : 1); t += Math.floor(cost / b) * b; }
  const m = [...gaps].sort((x, y) => x - y)[gaps.length >> 1], off = gaps.filter((g, i) => i && Math.abs(g - gaps[i - 1]) > .004).length / gaps.length; if (off > .08) bad++; console.log(name.padEnd(20), `${(1 / m).toFixed(0)} a second, sharpness ${s.now}, ${sizes} changes, uneven pictures ${(off * 100).toFixed(1)}%`); }
console.log(bad ? 'NOT EVEN: ' + bad : 'all even'); process.exit(bad ? 1 : 0);
