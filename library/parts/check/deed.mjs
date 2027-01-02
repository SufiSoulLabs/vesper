// Can the gentle action be won without looking? A thousand tries each of six pairs of hands. node library/parts/check/deed.mjs      It should end with: ok
// Use the same idea on your own game: if blind hands do as well as a person's, nothing is asked of the player.
import fs from 'node:fs'; const { makeDeed } = await import('data:text/javascript,' + encodeURIComponent(fs.readFileSync(new URL('../deed.js', import.meta.url), 'utf8')));
let seed = 1; const R = () => (seed = seed * 16807 % 2147483647) / 2147483647, DT = 1 / 60, LIMIT = 150;
const HANDS = {
  nothing: () => () => ({ x: .9, y: .6, on: false }), holding: () => () => ({ x: 0, y: 1.25, on: true }), hammering: () => { const f = 2 + R() * 5; return t => ({ x: 0, y: 1.25, on: t * f % 1 < .5 }); },
  wandering: () => { let x = 0, y = 1.2, vx = 0, vy = 0, on = false; return () => { vx += (R() - .5) * .2; vy += (R() - .5) * .2; vx *= .98; vy *= .98; x = Math.max(-1, Math.min(1, x + vx * DT * 3)); y = Math.max(.6, Math.min(1.9, y + vy * DT * 3)); if (R() < .02) on = !on; return { x, y, on }; }; },
  // a person sees where it was a fifth of a second ago, aims a little beside it, moves at a human speed, and presses late, by a different amount each time
  person: () => { const late = .15 + R() * .15, off = .03 + R() * .06, past = []; let x = .9, y = .6, gx = 0, gy = 0, next = 0, on = false, turn = 0; return (t, d) => { past.push([d.at.x, d.at.y, d.swell, d.wind]); const q = past[Math.max(0, past.length - 1 - Math.round(late / DT))], b = past[Math.max(0, past.length - 4 - Math.round(late / DT))];
      if ((next -= DT) < 0) { next = .2 + R() * .2; gx = (R() - .5) * 2 * off; gy = (R() - .5) * 2 * off; } const dx = q[0] + gx - x, dy = q[1] + gy - y, l = Math.hypot(dx, dy), most = d.ask === 'come' ? (d.fear > .3 ? .1 : .6) : 1.6, v = Math.min(most, l * 5); if (l > .001) { x += dx / l * v * DT; y += dy / l * v * DT; }
      if (d.ask === 'breathe') on = q[2] > b[2] + 1e-4; else if (d.ask === 'letgo') { if (!on) { on = turn++ > 20; } else if (d.got > .85 && q[3] < .05 && past.length > 60) { on = false; turn = 0; } } else on = false; return { x, y, on }; }; },
  hasty: () => { let x = .9, y = .6; return (t, d) => { x += (d.at.x - x) * .12; y += (d.at.y - y) * .12; return { x, y, on: d.ask === 'letgo' ? t % 1.1 < .8 : d.swell > .5 }; }; },
};
let bad = 0; const say = (k, w) => { if (!k) { bad++; console.log('NOT OK', w); } };
for (const [n, make] of Object.entries(HANDS)) { let won = 0, secs = 0, slips = 0; const stuck = {}, N = 1000;
  for (let i = 0; i < N; i++) { const h = make(), d = makeDeed([{ ask: 'come' }, { ask: 'keep' }, { ask: 'breathe' }, { ask: 'letgo' }]); let t = 0; for (; t < LIMIT && !d.done; t += DT) d.tick(DT, h(t, d)); if (d.done) { won++; secs += t; } else stuck[d.ask] = (stuck[d.ask] || 0) + 1; slips += d.marks.reduce((a, m) => a + m.slips, 0); }
  console.log(n.padEnd(10), `finished ${(won / N * 100).toFixed(1)}%`, won ? `in ${(secs / won).toFixed(0)} s` : '', `slips ${(slips / N).toFixed(1)}`, Object.keys(stuck).length ? 'stuck at ' + JSON.stringify(stuck) : '');
  if (n === 'person') { say(won / N > .97, 'a person cannot finish'); say(slips / N > .3, 'a person never slips: too easy'); say(secs / won < 75, 'a person needs too long'); } else if (n !== 'hasty') say(won / N < .02, `${n} finishes without looking`); }
// and each stage by itself: blind hands may not pass it either
for (const ask of ['come', 'keep', 'breathe', 'letgo']) for (const n of ['nothing', 'holding', 'hammering', 'wandering']) { let won = 0; for (let i = 0; i < 300; i++) { const h = HANDS[n](), d = makeDeed([{ ask, ...(ask === 'come' ? { start: { x: .3, y: 1.55 } } : {}) }]); for (let t = 0; t < 40 && !d.done; t += DT) d.tick(DT, h(t, d)); won += d.done; } if (won) console.log(' ', ask, n, (won / 3).toFixed(0) + '%'); say(won / 300 < .12, `${ask} can be passed by ${n}`); }
console.log(bad ? 'NOT OK' : 'ok'); process.exit(bad ? 1 : 0);
