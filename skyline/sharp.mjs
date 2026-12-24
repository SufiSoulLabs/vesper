// node sharp.mjs: pretend phones, to see what sharp.js does with them. work = seconds to draw one full picture, screen = its fastest pace
import { makeSharp } from './sharp.js';
let bad = 0; const pace = (work, screen, r, cpu = 0) => Math.ceil(Math.max(cpu, work * r * r / 2.25) / screen - 1e-6) * screen || screen;
function phone(name, at, seconds, want, idle = 1 / 60) { const s = makeSharp(1.5); if (idle) s.idle(Array(14).fill(idle)); let t = 0, changes = 0, low = 1.5; const path = []; while (t < seconds) { const o = at(t), g = Math.max(o.screen, pace(o.work, o.screen, s.now, o.cpu)) * (.97 + .06 * Math.random()) + (Math.random() < .01 ? .08 : 0); t += g; if (s.tick(g)) { changes++; low = Math.min(low, s.now); path.push(`${t.toFixed(0)}s:${s.now}`); } }
  const ok = want(s.now, changes, low); if (!ok) bad++; console.log(ok ? 'ok  ' : 'BAD ', name.padEnd(46), `ends ${s.now}, ${changes} changes`, path.slice(0, 8).join(' ')); }
const f = 1 / 60, h = 1 / 30;
phone('strong phone', () => ({ screen: f, work: .008 }), 300, (n, c) => n === 1.5 && c === 0);
phone('strong phone, 120 a second', () => ({ screen: 1 / 120, work: .006 }), 300, (n, c) => n === 1.5 && c === 0, 1 / 120);
phone('saving power from the start', () => ({ screen: h, work: .008 }), 300, (n, c) => n === 1.5 && c === 0, h);
phone('starts saving power after a minute', t => ({ screen: t > 60 ? h : f, work: .008 }), 300, (n, c) => n === 1.5 && c <= 3);
phone('saving power, pace never measured', () => ({ screen: h, work: .008 }), 300, (n, c) => n === 1.5 && c === 0, 0);
phone('weak: 26 ms a picture', () => ({ screen: f, work: .026 }), 300, (n, c) => n <= 1.25 && c <= 9);
phone('weaker: 45 ms a picture', () => ({ screen: f, work: .045 }), 300, (n, c) => n <= 1 && c <= 11);
phone('very weak: 120 ms a picture', () => ({ screen: f, work: .12 }), 120, n => n === .75);
phone('slow for another reason than sharpness', () => ({ screen: f, work: .01, cpu: .03 }), 300, (n, c) => n === 1.5 && c <= 3);
phone('hot for a minute, then cool again', t => ({ screen: f, work: t > 30 && t < 90 ? .026 : .008 }), 400, (n, c) => n === 1.5 && c <= 6);
process.exit(bad ? 1 : 0);
