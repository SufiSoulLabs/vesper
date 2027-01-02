// Something to do that is not a fight, and that grows: every stage asks the hands for another thing, and none can be won by holding, hammering or doing nothing.
//   const deed = makeDeed([{ ask: 'come' }, { ask: 'keep' }, { ask: 'breathe' }, { ask: 'letgo' }], (what, d) => sound and picture);
//   every step of the rules:   const d = deed.tick(dt, { x, y, on });      the hand, in metres (or any one unit), and whether the finger, button or key is down
//     d.ask, d.i: what is asked, and which stage    d.got: 0 to 1, how far    d.well: 0 to 1, how right the hand is at this moment: let the world answer it, all the time (light, sound, a face)
//     d.at: where the thing is    d.fear: 0 to 1, at 1 it draws back    d.swell: the breath, 0 to 1    d.wind: 0 calm, 1 a gust    d.done, d.marks: [{ ask, secs, slips }] for an ending that shows how it was done
// It is only rules. You draw them, and you say what they mean. Taming a bird: come slowly, keep your hand under it, breathe with it, let go when the wind rests. The same four are a pot (reach into the fire, keep it on the wheel, the bellows, set it down), a boat (come alongside, hold the course, row, throw the rope) or a wound.
//   come: reach it, but gently. Faster than `gentle` and it takes fright. keep: stay with something that wanders. breathe: press while it swells, let go while it sinks, and it grows slower and calmer. letgo: hold on through the gusts, go where the wind pulls, and open the hand in a lull
// Say one stage once, or twice with a twist (another path, wind over it). Not eight times: The Flying Post asked four things eight times each, and its own maker found it empty by the third.
// Example: check/deed.html. Test: node library/parts/check/deed.mjs, blind hands against a person's.
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const PATH = t => ({ x: Math.sin(t * .55) * .42 + Math.sin(t * 1.27 + 1) * .16, y: 1.25 + Math.sin(t * .8 + 2) * .2 });
export const ASKS = {
  come: { near: .14, gentle: .75, stay: .8, start: { x: 0, y: 1.25 } }, keep: { need: 7, near: .17, path: PATH }, breathe: { need: 5, slow: [1.5, 2.6], near: 9 }, letgo: { hold: 2, gust: 2.6, lull: 1.3, near: .3 },
};
export function makeDeed(list, on = () => {}) {
  const stages = list.map(s => ({ ...ASKS[s.ask], ...s })), d = { i: 0, ask: stages[0].ask, got: 0, well: 0, fear: 0, swell: 0, wind: 0, at: { x: 0, y: 0 }, done: false, marks: [], t: 0 };
  let s, was = null, stay = 0, held = 0, phase = 0, right = 0, all = 0, half = 0, good = 0, down = false, speed = 0;
  const begin = () => { s = stages[d.i]; d.ask = s.ask; d.t = d.got = d.fear = d.well = d.swell = d.wind = stay = held = phase = right = all = half = good = 0; down = false; d.marks.push({ ask: s.ask, secs: 0, slips: 0 }); spot(); on('ask', d); };
  const spot = () => { const p = s.path ? s.path(d.t) : s.start || { x: 0, y: 1.25 }; d.at.x = p.x; d.at.y = p.y; };
  const slip = () => { d.marks[d.i].slips++; on('slip', d); }, won = () => { d.got = 1; on('won', d); if (d.i + 1 < stages.length) { d.i++; begin(); } else { d.done = true; on('done', d); } };
  const ask = {
    come(dt, h, far) {                                                  // d.at stays, and the hand comes to it
      const quick = speed / s.gentle; d.fear = clamp(d.fear + dt * (quick > 1 && far < 1.1 ? (quick - 1) * 3.2 : -.35)); d.well = clamp(1 - quick * .8) * clamp(1.4 - far);
      if (d.fear >= 1) { d.fear = .35; stay = -1.2; slip(); }           // it shies away, and the hand has to rest before it trusts again
      stay = far < s.near && speed < s.gentle * .5 ? stay + dt : Math.min(stay + dt, 0); d.got = clamp((1 - far) * .7 + clamp(stay / s.stay) * .3); if (stay >= s.stay) won(); },
    keep(dt, h, far) { spot(); d.well = clamp(1.5 - far / s.near); const was = d.got; d.got = clamp(d.got + dt * (far < s.near ? 1 / s.need : -.6 / s.need)); if (d.got < was && !down) { down = true; slip(); } if (far < s.near) down = false; if (d.got >= 1) won(); },
    breathe(dt, h) {                                                    // half a breath counts when the hand went with it for most of it, both ways
      const long = s.slow[0] + (s.slow[1] - s.slow[0]) * clamp(good / s.need); phase += dt / long; d.swell = .5 - .5 * Math.cos(phase * Math.PI); const up = Math.floor(phase) % 2 === 0, ok = !!h.on === up; right += ok ? dt : 0; all += dt; d.well += ((ok ? 1 : 0) - d.well) * clamp(dt * 7);
      if (Math.floor(phase) !== half) { const fine = right / all > .68; half = Math.floor(phase); right = all = 0; if (fine) good += .5; else { if (good) slip(); good = Math.max(0, good - 1); } d.got = clamp(good / s.need); if (good >= s.need) won(); } },
    letgo(dt, h, far) {
      const turn = s.gust + s.lull, k = (d.t % turn) / turn, edge = s.gust / turn; d.wind = k < edge ? Math.sin(Math.PI * k / edge) ** .5 : 0; spot(); d.at.x += Math.sin(d.t * 2.1) * .3 * d.wind; if (h.on) held = far < s.near ? held + dt : Math.max(0, held - dt * 2);   /* the wind pulls, and the hand goes with it */  d.got = clamp(held / s.hold) * .9; d.well = h.on ? 1 - d.wind * .5 : 0;
      if (!h.on && down) { if (held >= s.hold && d.wind < .35) won(); else { slip(); } held = 0; } down = !!h.on; },
  };
  begin();
  d.tick = (dt, h) => { if (d.done) return d; d.t += dt; d.marks[d.i].secs += dt; if (was) speed += (Math.hypot(h.x - was.x, h.y - was.y) / dt - speed) * clamp(dt * 12); was = { x: h.x, y: h.y }; ask[s.ask](dt, h, Math.hypot(h.x - d.at.x, h.y - d.at.y)); return d; };
  return d;
}
