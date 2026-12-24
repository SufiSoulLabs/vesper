// The one rule the game is about: every launch costs somebody. A home he drinks stays dark, tonight and every night after, until he brings it one of the lights he carries. Giving throws him as high as taking.
const HOME = [                                                          // one row for every hand in hands.js: who draws this street
  ['Four people are laughing at one small television.', 'Somebody has just come home from the night shift.', 'Two people are dancing in the kitchen.'], ['Somebody is reading in there.', 'An old man is winning at cards.', 'Somebody is winding a clock.'],
  ['A child in there is not asleep yet.', 'A birthday. Seven candles, and the big light on.', 'Two children are drawing on the wall.'], ['Somebody is learning the trumpet, badly.', 'A record is on, and nobody is sitting down.', 'Somebody is printing posters for Saturday.'],
  ['Somebody is building a boat, on paper.', 'Somebody is mending a radio.', 'Somebody is late with a drawing for Monday.'], ['Somebody is sewing a hem for tomorrow.', 'A blanket is nearly finished in there.', 'A baby in there has finally gone quiet.'], ['Somebody is writing a letter and starting again.', 'Dinner is on the stove in there.', 'Somebody left the hall light on for a son.']];
const V_ = { x: 0, y: 0, z: 0 };
export function makeDebt({ W, P, J, city, place, street, fx, touch }) {
  const mine = () => city.dark[place.key] ||= [], at = g => W.groups.indexOf(g), D = { took: 0, paid: 0 }; let note = 0;
  const keep = () => { if (!mine().length) delete city.dark[place.key]; city.save(); };
  const gap = g => { let d = 1e9; for (const b of g.parts) d = Math.min(d, Math.hypot(Math.max(b.x0 - P.p.x, 0, P.p.x - b.x1), Math.max(b.y0 - P.p.y, 0, P.p.y - b.y1), Math.max(b.z0 - P.p.z, 0, P.p.z - b.z1))); return d; };
  Object.defineProperty(D, 'count', { get: () => (city.dark[place.key] || []).length });
  return Object.assign(D, {
    who: g => g === W.tower ? 'The night cleaners are up here. Eleven of them.' : g === W.home ? 'Your own roof. Mrs. Okafor is cooking down there.' : HOME[g.hand || 0][(at(g) + place.hash(71)) % 3],
    take(g) { if (g.ship || g.owed || at(g) < 0) return; g.owed = true; g.rest = 1e9; mine().push(at(g)); D.took++; keep(); if (!city.told.includes('debt')) { city.told.push('debt'); note = 1.1; } },
    pay(g) { g.owed = false; g.paid = true; g.lit = g.h; g.on = 0; g.rest = 0; W.set(g); city.dark[place.key] = mine().filter(i => i !== at(g)); D.paid++; J.light--; keep(); },
    // the homes from earlier evenings are still dark. The street the evening is about has its own story, so it is never on the list
    reset() { D.took = D.paid = 0; note = 0; for (const g of W.groups) g.owed = g.paid = false; city.dark[place.key] = mine().filter(i => W.groups[i] && !street.includes(W.groups[i])); for (const i of mine()) { const g = W.groups[i]; g.owed = true; g.lit = g.on = 0; g.rest = 1e9; W.set(g); } if (!mine().length) delete city.dark[place.key]; },
    tick(dt) { if (note > 0 && (note -= dt) <= 0) fx.say('That home stays dark until you bring it a light.', 5); },
    // the nearest home he could pay right now, and where to hang the marker
    near(max = 95) { if (J.light < 1) return null; let best = null, d = max; for (const i of city.dark[place.key] || []) { const g = W.groups[i], q = g ? gap(g) : 1e9; if (q < d) { d = q; best = g; } } if (!best) return null; const reach = q => Math.hypot(Math.max(q.x0 - P.p.x, 0, P.p.x - q.x1), Math.max(q.y0 - P.p.y, 0, P.p.y - q.y1), Math.max(q.z0 - P.p.z, 0, P.p.z - q.z1)), b = best.parts.reduce((a, c) => reach(c) < reach(a) ? c : a); V_.x = Math.min(b.x1, Math.max(b.x0, P.p.x)); V_.z = Math.min(b.z1, Math.max(b.z0, P.p.z)); V_.y = Math.min(b.y1, Math.max(4, P.p.y + 3)); return { g: best, d, p: V_, words: d < 4 ? (touch ? 'HOLD LIGHT' : 'HOLD E') : `${Math.round(d)} m` }; }
  });
}
