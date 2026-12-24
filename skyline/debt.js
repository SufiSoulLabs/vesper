// The one rule the game is about: every launch borrows somebody's evening. The home goes to candles, and the water at its door keeps the light safe, tonight and every night after, until he brings one back. Giving throws him as high as taking.
import { U } from './look.js';
const HOME = ['Somebody is reading in there.', 'Dinner is on the stove in there.', 'A birthday. Seven candles, and the big light on.', 'A child in there is not asleep yet.', 'Somebody is on the phone to their mother.', 'Two people are dancing in the kitchen.', 'Somebody has just come home from the night shift.', 'An old man is winning at cards.', 'Somebody left the hall light on for a son.', 'A baby in there has finally gone quiet.', 'Somebody is learning the trumpet, badly.', 'Four people are laughing at one small television.', 'Somebody is sewing a hem for tomorrow.', 'Somebody is writing a letter and starting again.'];
const V_ = { x: 0, y: 0, z: 0 };
export function makeDebt({ W, P, J, city, place, street, fx, touch }) {
  const mine_ = () => city.dark[place.key] || [], mine = () => city.dark[place.key] ||= [], at = g => W.groups.indexOf(g), D = { took: 0, paid: 0 }, N = U.uKept.value.length; let note = 0, pools = [];
  const keep = () => { if (!mine().length) delete city.dark[place.key]; city.save(); };
  const gap = g => { let d = 1e9; for (const b of g.parts) d = Math.min(d, Math.hypot(Math.max(b.x0 - P.p.x, 0, P.p.x - b.x1), Math.max(b.y0 - P.p.y, 0, P.p.y - b.y1), Math.max(b.z0 - P.p.z, 0, P.p.z - b.z1))); return d; };
  Object.defineProperty(D, 'count', { get: () => (city.dark[place.key] || []).length });
  return Object.assign(D, {
    who: g => g === W.tower ? 'The night cleaners are up here. Eleven of them.' : g === W.home ? 'Your own roof. Mrs. Okafor is cooking down there.' : HOME[(at(g) * 5 + place.hash(71)) % HOME.length],
    take(g) { if (g.ship || g.owed || at(g) < 0) return; g.owed = true; g.rest = 1e9; mine().push(at(g)); g.pool = 0; D.took++; keep(); if (!city.told.includes('debt')) { city.told.push('debt'); note = 1.1; } },
    pay(g) { g.owed = false; g.paid = true; g.lit = g.h; g.on = 0; g.rest = 0; W.set(g); city.dark[place.key] = mine().filter(i => i !== at(g)); D.paid++; J.light--; keep(); },
    // the homes from earlier evenings are still dark. The street the evening is about has its own story, so it is never on the list
    reset() { pools = []; U.uKeptN.value = 0; D.took = D.paid = 0; note = 0; for (const g of W.groups) g.owed = g.paid = false; city.dark[place.key] = mine().filter(i => W.groups[i] && !street.includes(W.groups[i])); for (const i of mine()) { const g = W.groups[i]; g.owed = true; g.pool = 1; g.lit = g.on = 0; g.rest = 1e9; W.set(g); } if (!mine().length) delete city.dark[place.key]; },
    tick(dt) { if (note > 0 && (note -= dt) <= 0) fx.say('The water keeps their light safe until you bring one back.', 5);
      // the nearest few homes the water is keeping: where each stands, how tall, and how far the rain has gathered at its door
      for (const i of mine_()) { const g = W.groups[i]; if (g && g.owed) { g.pool = Math.min(1, g.pool + dt / 3); if (!pools.includes(g)) pools.push(g); } } pools = pools.filter(g => g.owed || (g.pool -= dt / 4) > 0); const r = g => Math.hypot(g.x - P.p.x, g.z - P.p.z); pools.sort((a, b) => r(a) - r(b));
      U.uKeptN.value = Math.min(N, pools.length); for (let i = 0; i < U.uKeptN.value; i++) { const g = pools[i], b = g.parts.reduce((a, c) => c.y0 < a.y0 || c.y0 === a.y0 && (c.x1 - c.x0) * (c.z1 - c.z0) > (a.x1 - a.x0) * (a.z1 - a.z0) ? c : a); U.uKept.value[i].set(b.x0, b.z0, b.x1, b.z1); U.uKeptH.value[i].set(b.y1, g.pool, b.seed || i); } },
    // the nearest home he could pay right now, and where to hang the marker
    near(max = 95) { if (J.light < 1) return null; let best = null, d = max; for (const i of city.dark[place.key] || []) { const g = W.groups[i], q = g ? gap(g) : 1e9; if (q < d) { d = q; best = g; } } if (!best) return null; const reach = q => Math.hypot(Math.max(q.x0 - P.p.x, 0, P.p.x - q.x1), Math.max(q.y0 - P.p.y, 0, P.p.y - q.y1), Math.max(q.z0 - P.p.z, 0, P.p.z - q.z1)), b = best.parts.reduce((a, c) => reach(c) < reach(a) ? c : a); V_.x = Math.min(b.x1, Math.max(b.x0, P.p.x)); V_.z = Math.min(b.z1, Math.max(b.z0, P.p.z)); V_.y = Math.min(b.y1, Math.max(4, P.p.y + 3)); return { g: best, d, p: V_, words: d < 4 ? (touch ? 'HOLD LIGHT' : 'HOLD E') : `${Math.round(d)} m` }; }
  });
}
