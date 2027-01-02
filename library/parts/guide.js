// Showing the way with no arrow and no map: somebody goes ahead, waits, and comes back for you. A bird, a child, a kite, a light on the water: you draw it.
//   const guide = makeGuide({ goals: [{ id: 'spring', p: V, when: s => s.empty }, { id: 'garden', p: V, when: s => !s.empty }], path: (from, to) => [points], ground: (x, z) => height });
//   every step:   const g = guide.tick(dt, player position, state, turned);     turned: where he looks, a flat direction, or nothing
//     g.at: where the one who goes ahead is    g.goal: where it is going, or null when there is nothing to do    g.lost: 0 to 1, how badly the player needs help: let it call, circle, shine brighter    g.waits: it stands and looks back    g.here: he has arrived
// It leads to a goal, not over a map, so the same guide switches from the spring to the garden when the bucket is full. path is only needed where something stands in the way: any list of points round it.
// It is never further ahead than `ahead` metres, waits as soon as he stops following, and if he walks away it flies round in front of his eyes. A guide out of sight is no guide.
// The world comes first all the same: a tall thing at the goal, light on it, the road worn towards it (lessons/world.md). Test: node library/parts/check/guide.mjs, strangers on three hundred maps who only follow what they see.
import * as THREE from 'three';
const V = () => new THREE.Vector3(), a = V(), b = V(), c = V(), clamp = (v, l = 0, m = 1) => Math.min(m, Math.max(l, v)), flat = (p, q) => Math.hypot(p.x - q.x, p.z - q.z);
export function makeGuide({ goals, path = (from, to) => [to], ground = () => 0, ahead = 11, quick = 13, reach = 2.5, high = 1.8, patience = 5 }) {
  const g = { at: V(), goal: null, lost: 0, waits: false, here: false }, v = V(); let way = [], k = 0, near = 1e9, idle = 0, first = true, front = 0, asked = 0;
  const lay = p => { way = [p.clone(), ...path(p, g.goal.p).map(q => q.clone())]; k = 1; };
  // the point so many metres further along the way than the place on it nearest to him
  const along = (p, m) => { let best = 1e9, at = 1, t0 = 0; for (let i = 1; i < way.length; i++) { a.subVectors(way[i], way[i - 1]).setY(0); const l = a.lengthSq(), t = l ? clamp(b.subVectors(p, way[i - 1]).setY(0).dot(a) / l) : 1, d = flat(b.copy(way[i - 1]).addScaledVector(a, t), p); if (d < best - .01) { best = d; at = i; t0 = t; } } g.off = best;
    c.copy(way[at - 1]).lerp(way[at], t0); for (let i = at; i < way.length; i++) { const l = flat(c, way[i]); if (l >= m) return c.lerp(way[i], m / l); m -= l; c.copy(way[i]); } return c; };
  g.tick = (dt, p, state = {}, turned = null) => {
    const want = goals.filter(o => !o.when || o.when(state)).sort((x, y) => (x.first || 0) - (y.first || 0) || flat(x.p, p) - flat(y.p, p)), keep = g.goal && want.includes(g.goal) ? g.goal : want[0] || null; g.here = false;
    if (keep !== g.goal) { g.goal = keep; near = 1e9; idle = 0; if (keep) lay(p); }
    if (!g.goal) { g.waits = true; g.lost = Math.max(0, g.lost - dt); return g; }
    if (first) { first = false; g.at.copy(along(p, 3)); g.at.y = ground(g.at.x, g.at.z) + high; }
    const far = flat(p, g.goal.p); g.here = far < reach; along(p, ahead); if (g.off > 6 && (asked -= dt) < 0) { lay(p); asked = 1.5; along(p, ahead); }   // he went another way: a new way from where he is
    let left = flat(p, way[way.length - 1]); if (g.off < 6) left = far; if (left < near - .5) { near = left; idle = 0; } else { idle += dt; if (left > near + 8) near = left - 6; } g.lost = clamp((idle - patience) / patience);
    // he has lost it: it comes round in front of his eyes, then sets off again
    if (g.lost > .2 && turned && front <= 0) front = 2.2; if (front > 0) { front -= dt; if (turned) { c.copy(p).addScaledVector(turned, 5); if (front <= 0) { idle = patience * .6; near = Math.max(near, left); } } }
    v.subVectors(c, g.at).setY(0); const l = v.length(), step = Math.min(l, quick * dt * clamp(l / 3, .15)); if (l > .01) g.at.addScaledVector(v, step / l); g.waits = l < .6 && !g.here; const y = ground(g.at.x, g.at.z) + high; g.at.y += (y - g.at.y) * clamp(dt * 6); return g;
  };
  return g;
}
