// Enemies who come together and strike in turns, and a boss who fights in rounds. Only the rules: who does what, when. No look, no sound, no Three.js; you draw whoever stands at f.at.
//   const pack = makePack({ floor: (x, z) => height, seen: f => is it in the picture, on: (f, what) => play its move and its sound, blow: (f, harm) => hurt the hero. Return true if he slipped it });
//   pack.add(f, x, z, { hp: 3, moves: ['swat', 'hook'] });     f is anything with at, v and lead (vectors with x, y, z). pack.home(x, z, radius): they never leave this circle
//   The names it writes on f are its own (here, st, clock, kind, hp, rest...). person.js already uses alive and t: do not write those
//   every step:   pack.tick(dt, { at: hero.at, reeling: false })      a blow of his that lands: pack.hit(f, damage, { x, z }, hard)      whom he strikes: pack.pick(at, far, the last one)
// To draw: f.here, f.st, f.heat (0 to 1, the warning fills up), f.fly (0 to 1, a boss in the air), f.gone (1 to 0 as it arrives, 0 to 1 as it dies), f.move, f.clock (seconds in this state)
// pack.hit answers: hurt, firm (it goes on), up, fell, missed.   on(f, what): come, wait, warn, swing (contact .125 s later, as in meet.js), up, dive, land, reel, fall, gone
// What it promises, checked by library/parts/check/foes.mjs: never more than `most` strike at once, every blow is announced, nobody starts from outside the picture, whoever slips a blow finds the other open, and a boss cannot be held still by hitting faster.
// firm: this far into its warning it has made up its mind. A light blow still hurts it but no longer stops it, a hard one does. Without this, hammering one button is safe
const KIND = { hp: 3, moves: ['strike'], harm: .2, warn: .95, reach: 2.1, room: 5, rest: [1.1, 2.2], open: 1.5, firm: .55, far: 13, rounds: null };
// a boss: rounds: { blows: 5, calls: [.67, .33], call: (f, how many times before) => add others, height: 4.6, aim: 1.1 }. After so many blows it is out of reach, waits until nobody else stands, and dives. Slip that, and it lies open
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = (k, dt) => 1 - Math.exp(-k * dt);
export function makePack({ floor = () => 0, seen = () => true, on = () => {}, blow = () => {}, most = 1, patience = Infinity, random = Math.random } = {}) {   // patience: after so long a wait it comes unseen as well. Only with warn.js, which points at it
  const all = [], rnd = (a, b) => a + random() * (b - a), home = { x: 0, z: 0, r: Infinity }, go = (f, st, what = st) => { f.st = st; f.clock = 0; on(f, what); }, slow = (f, k) => { f.v.x *= k; f.v.z *= k; }, up = f => f.st !== 'gone' && f.here;
  const land = (f, harm) => { if (blow(f, harm) && up(f)) { f.st = 'open'; f.clock = 0; f.rest = f.kind.open; on(f, 'reel'); return true; } };
  function turn(f, x, z, k) { const a = Math.atan2(f.lead.z, f.lead.x), d = Math.atan2(z, x) - a, r = a + Math.atan2(Math.sin(d), Math.cos(d)) * k; f.lead.x = Math.cos(r); f.lead.z = Math.sin(r); f.lead.y = 0; }
  function think(f, dt, me) {
    const k = f.kind, R = k.rounds; let x = me.at.x - f.at.x, z = me.at.z - f.at.z; const d = Math.hypot(x, z) || 1; x /= d; z /= d; f.clock += dt; f.rest -= dt; let heat = false;
    if (f.st === 'gone') { slow(f, 1 - 5 * dt); f.gone = clamp(f.clock * 1.3 - .25); if (f.gone >= 1) { f.here = false; on(f, 'gone'); } }
    else if (f.st === 'come') { f.gone = clamp(1.1 - f.clock / 1.2); if (f.clock > 1.3) go(f, 'wait'); }
    else if (f.st === 'hurt' || f.st === 'open') { slow(f, 1 - 5 * dt); if (f.rest <= 0) { f.rest = R ? .35 : rnd(.5, 1); go(f, 'wait'); } }
    else if (f.st === 'wait') {                                       // walks round him at a distance until it is its turn
      f.idle += dt; const e = ease(4, dt), near = clamp(d - k.room, -2.5, 5) * 1.3; f.v.x += (-z * f.side * 1.5 + x * near - f.v.x) * e; f.v.z += (x * f.side * 1.5 + z * near - f.v.z) * e; turn(f, x, z, ease(8, dt));
      if (f.rest <= 0 && d < k.far && !me.reeling && all.filter(o => o.here && ['warn', 'blow', 'dive'].includes(o.st)).length < pack.most && (seen(f) || f.idle > patience)) { let i; do i = Math.floor(random() * k.moves.length); while (k.moves.length > 1 && i === f.last); f.last = i; f.move = k.moves[i]; f.idle = 0; go(f, 'warn'); } }
    else if (f.st === 'warn') { heat = true; f.heat = clamp(f.clock / k.warn); slow(f, 1 - 5 * dt); if (f.clock < k.warn - .25) turn(f, x, z, ease(10, dt)); if (f.clock > k.warn - .16) { const s = clamp(d - 1.1, 0, 5.5) / .22; f.v.x = f.lead.x * s; f.v.z = f.lead.z * s; } if (f.clock > k.warn) { f.did = false; go(f, 'blow', 'swing'); } }   // it stops turning a quarter of a second before, so stepping aside works too
    else if (f.st === 'blow') { slow(f, 1 - 9 * dt); if (!f.did && f.clock >= .125) { f.did = true; if (d < k.reach && Math.abs(me.at.y - f.at.y) < 1.3 && land(f, k.harm)) return; } if (f.clock > .8) { f.rest = rnd(...k.rest); f.side *= -1; go(f, 'wait'); } }
    else if (f.st === 'up') { heat = true; f.fly += (1 - f.fly) * ease(3, dt); slow(f, 1 - 3 * dt); turn(f, x, z, ease(8, dt)); if (f.clock > 1.6 && all.some(o => o !== f && up(o))) f.clock = 1.6; f.heat = clamp((f.clock - 1.6) / (R.aim ?? 1.1)); if (f.clock > 1.6 + (R.aim ?? 1.1)) { f.to = { x: me.at.x, z: me.at.z }; go(f, 'dive'); } }
    else if (f.st === 'dive') { heat = true; f.fly += (0 - f.fly) * ease(10 * Math.min(1, f.clock * 5), dt); { const go = 4.5 * Math.min(1, f.clock * 5); f.v.x = (f.to.x - f.at.x) * go; f.v.z = (f.to.z - f.at.z) * go; } if (f.clock > .45) { on(f, 'land'); f.st = 'blow'; f.clock = .13; f.did = true; if (d < 3.4 && Math.abs(me.at.y - f.at.y) < 2.6) land(f, k.harm * 1.1); } }
    if (!heat) f.heat *= 1 - Math.min(1, 6 * dt); if (f.st !== 'up' && f.st !== 'dive') f.fly += (0 - f.fly) * ease(7, dt);
    f.at.x += f.v.x * dt; f.at.z += f.v.z * dt; const hx = f.at.x - home.x, hz = f.at.z - home.z, r = Math.hypot(hx, hz); if (r > home.r) { f.at.x = home.x + hx / r * home.r; f.at.z = home.z + hz / r * home.r; } f.at.y = floor(f.at.x, f.at.z) + f.fly * (R?.height ?? 4.6);
  }
  const pack = { all, most, get left() { return all.filter(up).length; }, get busy() { return all.some(f => f.here); }, clear() { for (const f of all) f.here = false; all.length = 0; }, home(x, z, r) { home.x = x; home.z = z; home.r = r; },
    add(f, x, z, kind = {}, me = null) { const k = { ...KIND, ...kind }; Object.assign(f, { kind: k, here: true, hp: k.hp, full: k.hp, rest: rnd(.6, 1.6), clock: 0, idle: 0, took: 0, calls: 0, side: random() < .5 ? 1 : -1, fly: 0, heat: 0, gone: 1, last: -1, move: k.moves[0] }); if (!all.includes(f)) all.push(f); f.at.x = x; f.at.z = z; f.at.y = floor(x, z); f.v.x = f.v.y = f.v.z = 0; if (me) turn(f, me.x - x, me.z - z, 1); go(f, 'come'); return f; },
    pick(p, far = 6, last = null) { let best = null, l = far; for (const f of all) if (up(f) && f.fly < .3 && f.st !== 'dive') { const d = Math.hypot(f.at.x - p.x, f.at.y - p.y, f.at.z - p.z) - (f === last ? 1.5 : 0); if (d < l) { l = d; best = f; } } return best; },
    hit(f, damage = 1, way = { x: 0, z: 0 }, hard = false) {
      if (!up(f) || f.fly > .5 || f.st === 'dive') return 'missed'; f.hp -= damage; if (f.hp > 0 && !hard && (f.st === 'warn' && f.heat > f.kind.firm || f.st === 'blow' && !f.did)) return 'firm'; const s = hard ? 9 : 3.4, R = f.kind.rounds; f.v.x = way.x * s; f.v.z = way.z * s; if (way.x || way.z) { f.lead.x = -way.x; f.lead.z = -way.z; } f.heat = 0;
      if (f.hp <= 0) { go(f, 'gone', 'fall'); return 'fell'; }
      if (R) { const calls = (R.calls || [])[f.calls] >= f.hp / f.full; if (++f.took >= (R.blows ?? 5) || calls) { f.took = 0; go(f, 'up'); if (calls) R.call?.(f, f.calls++); return 'up'; } }
      f.st = 'hurt'; f.clock = 0; f.gone = 0; f.rest = hard ? .8 : .42; on(f, 'reel'); return 'hurt'; },
    rest(s = 3) { for (const f of all) if (up(f)) { if (f.st === 'warn' || f.st === 'blow') go(f, 'wait'); f.rest = Math.max(f.rest, s); } },   // he was beaten, or somebody is talking: they stand back
    tick(dt, me) { for (const f of [...all]) if (f.here) think(f, dt, me); for (let i = all.length; i--;) if (!all[i].here) all.splice(i, 1); } };
  return pack;
}
