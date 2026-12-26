// A fighter with its own style, for any game. Runs in the page or in Node, no internet and no packages.
//   const school = await load('model.json')            or  open(JSON) if you already have it
//   const card   = school.card('Old Marrow')            the same name always gives the same fighter; or write one: { aggression: .9, favourites: ['axe'] }
//   const bout   = school.bout(cardA, cardB, seed)      two fighters and the rules
//   bout.step()  or  bout.step({ 0: 'cross' })           every 0.1 s; give side 0 or 1 a move and a person plays it. Returns what happened
// The rules are those of ring.py. check.mjs proves it.
const DT = .1, WALL = 3, FREE = 0, WIND = 1, REST = 2, STUN = 3, GUARD = 4, UNDER = 5, DOWN = 6, HOLD = 7, HELD = 8, HITS = 6
export const PHASES = ['free', 'windup', 'recover', 'hurt', 'block', 'duck', 'down', 'holding', 'held'], BASIC = ['wait', 'in', 'out', 'block', 'duck', 'pull']
export const TRAITS = ['aggression', 'distance', 'combos', 'counter', 'guard', 'trick', 'temper', 'weight', 'size']
const clamp = (v, a, b) => Math.min(b, Math.max(a, v))
export function random(seed) { let a = 2166136261; for (const c of String(seed)) a = Math.imul(a ^ c.charCodeAt(0), 16777619); return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } }
export async function load(url) { const r = await fetch(url); if (!r.ok) throw new Error(`model: ${r.status}`); return open(await r.json()) }
export function open(model) {
  const names = Object.keys(model.moves), moves = names.map(n => { const m = model.moves[n], leg = m.limb.startsWith('foot'); return { ...m, name: n, tell: .12 + m.windup, grab: m.limb === 'grab', dmg: m.dmg ?? 2 + .7 * m.speed * (leg ? 1 : .8), cost: m.cost ?? 5 + 1.5 * m.speed, down: m.down ?? 0, hold: m.hold ?? 0, floor: n === 'pin', low: m.height < 1, high: m.height >= 1.45 } })
  const kinds = moves.map(m => [m.reach, m.height / 1.8, m.speed / 10, m.tell * 2, +m.low, +m.high, +m.grab]), none = [0, 0, 0, 0, 0, 0, 0], ACTS = [...BASIC, ...names]
  const net = model.layers.map(l => { const bin = Uint8Array.from(atob(l.data), c => c.charCodeAt(0)), q = new Int16Array(bin.buffer); return { a: l.in, b: l.out, w: Float32Array.from(q, v => v * l.scale), bias: l.bias } })
  function think(x) { net.forEach((l, k) => { const y = Float64Array.from(l.bias); for (let i = 0; i < l.a; i++) { const v = x[i]; if (v) for (let j = 0, o = i * l.b; j < l.b; j++) y[j] += v * l.w[o + j] } if (k < net.length - 1) for (let j = 0; j < l.b; j++) y[j] = Math.tanh(y[j]); x = y }); return x }
  function card(from = {}) {
    if (typeof from !== 'object') { const r = random(from), c = {}; for (const t of TRAITS) { const v = r(); c[t] = t === 'temper' || t === 'weight' || t === 'size' ? v * 2 - 1 : clamp(.5 + (v - .5) * 1.15 + (v - .5) ** 3, 0, 1) } const left = [...names]; c.favourites = [0, 0, 0].map(() => left.splice(Math.floor(r() * left.length), 1)[0]); return card({ name: String(from), ...c }) }
    const c = { name: from.name ?? 'fighter' }; for (const t of TRAITS) { const low = TRAITS.indexOf(t) > 5 ? -1 : 0, v = from[t] ?? (low ? 0 : .5); if (typeof v !== 'number' || !(v >= low && v <= 1)) throw new Error(`${t} must be a number from ${low} to 1`); c[t] = v }
    c.favourites = [...new Set(from.favourites ?? ['cross', 'round', 'hook'])]; if (c.favourites.length < 1 || c.favourites.length > 3) throw new Error('one to three favourites'); for (const f of c.favourites) if (!names.includes(f)) throw new Error(`no blow called ${f}. There are: ${names.join(', ')}`); for (const [k, low, high] of [['level', -5, 5], ['slip', 0, .4]]) { const v = from[k] ?? 0; if (typeof v !== 'number' || !(v >= low && v <= high)) throw new Error(`${k} must be a number from ${low} to ${high}`); c[k] = v }
    if (from.edge != null && !(from.edge >= .1 && from.edge <= 8)) throw new Error('edge must be a number from 0.1 to 8'); if (from.edge != null) c.edge = from.edge; return c
  }
  // How strong its blows must be for the odds to come out as asked (odds.py): without this some characters win only by being who they are
  const even = c => { const o = model.odds; if (!o) return 1; let v = [...row(c), c.slip / o.slip]; o.net.forEach(({ w, b }, l) => { v = b.map((y, j) => { const s = v.reduce((t, x, i) => t + x * w[i][j], y); return l < o.net.length - 1 ? Math.tanh(s) : s }) }); return clamp(Math.exp((c.level - v[0]) / o.k), .15, 6) }
  const row = c => [...TRAITS.map(t => c[t]), ...names.map(n => +c.favourites.includes(n))]
  const body = c => ({ quick: 1 - .15 * c.weight - .05 * c.size, power: 1 + .11 * c.weight, tough: 1 + .06 * c.weight, size: 1 + .1 * c.size })
  const wants = (c, hp) => { const h = hp < 40 ? c.temper : 0; return [(.15 + .85 * c.aggression) * (1 + .8 * h), .6 + 1.2 * c.distance - .4 * h, .75 * c.combos, .1 + .7 * c.counter, c.guard, .4 * c.trick, .7] }
  const hot = (i, n = 9) => Array.from({ length: n }, (_, k) => +(k === i)), seen = f => [...hot(f.phase), ...(f.phase === WIND ? kinds[f.move] : none)]
  function bout(a, b, seed = 1, gap = 1.8) {
    // Good days and bad days, as people have: the better one does not win every time. Not for a card that sets its own edge
    const r = random(seed), own = [a, b].map(c => c?.edge != null), l = random(`day ${seed}`), day = () => Math.exp((model.odds?.day ?? 0) * Math.sqrt(-2 * Math.log(1 - l())) * Math.cos(2 * Math.PI * l())), F = [a, b].map((c, i) => { c = card(c); return { card: c, row: row(c), body: body(c), x: (i ? 1 : -1) * gap / 2, phase: FREE, timer: 0, move: 0, hp: 100, stam: 100, since: 2, danger: 2, bluff: 2, grip: 0, sly: false, ans: false, edge: own[i] ? c.edge : even(c) * day(), ema: [.5, 1.2, .35, .4, .5, .2, .5] } }); for (const f of F) f.late = [seen(f), seen(f)]
    const B = { fighters: F, t: 0, over: false, winner: null,
      look(i) { const f = F[i], o = F[1 - i], g = F[1].x - F[0].x, room = [F[0].x + WALL, WALL - F[1].x]; return [...seen(f), ...o.late[0], f.hp / 100, f.stam / 100, o.hp / 100, o.stam / 100, room[i] / 3, room[1 - i] / 3, g, f.timer * 2, clamp(f.since, 0, 2), ...f.ema, ...wants(f.card, f.hp), ...o.ema, ...f.row, clamp(f.danger, 0, 2)] },
      can(i) { const f = F[i], free = f.phase === FREE; return [true, free, free || (f.phase === HELD && f.stam >= 2), free, free, f.phase === WIND && f.timer > DT * 1.5, ...moves.map(m => free && f.stam >= m.cost && (!m.floor || F[1 - i].phase === DOWN))] },
      choose(i) { const l = think(B.look(i)), ok = B.can(i); let top = -Infinity; ok.forEach((k, j) => { if (k) top = Math.max(top, l[j]) }); const p = ok.map((k, j) => k ? Math.exp(l[j] - top) : 0); let u = r() * p.reduce((s, v) => s + v, 0); for (let j = 0; j < p.length; j++) if (p[j] && (u -= p[j]) <= 0) return j; return 0 },
      step(by = {}) {
        if (B.over) return []; const ev = [], act = [0, 1].map(i => { if (by[i] == null) { const go = B.choose(i); return F[i].card.slip && r() < F[i].card.slip ? 0 : go } const k = typeof by[i] === 'number' ? by[i] : ACTS.indexOf(by[i]); if (!(k in ACTS)) throw new Error(`no move called ${by[i]}`); return B.can(i)[k] ? k : 0 }), was = F.map(f => f.phase), N = [], pry = [0, 1].map(i => was[i] === HELD && act[i] === 2 && F[i].stam >= 2)
        F.forEach((f, i) => {
          const a = act[i], q = f.body.quick, n = N[i] = { from: f.phase, land: false }; n.hit = a >= HITS; n.pull = a === PULLED; n.squeeze = f.phase === HOLD ? f.grip * DT : 0; f.took = (f.took ?? 0) + n.squeeze; if (pry[0] || pry[1]) f.timer -= .1; if (pry[i]) f.stam -= 2; n.blk = a === 3; n.dck = a === 4
          if (n.hit) { f.sly = f.bluff < .75; f.ans = was[1 - i] === REST || f.danger < .55; f.move = a - HITS; f.phase = WIND; f.timer = moves[f.move].tell / q; f.stam -= moves[f.move].cost; ev.push({ who: i, what: 'start', move: names[f.move], lands: f.timer }) }
          else if (n.pull) { f.stam += .7 * moves[f.move].cost; f.phase = REST; f.timer = .15; ev.push({ who: i, what: 'feint', move: names[f.move] }) } else if (n.blk) { f.phase = GUARD; f.timer = .3; ev.push({ who: i, what: 'block' }) } else if (n.dck) { f.phase = UNDER; f.timer = .35; f.stam -= 3; ev.push({ who: i, what: 'duck' }) }
          else if (f.phase === FREE && (a === 1 || a === 2)) f.x += (i ? -1 : 1) * (a === 1 ? 1.6 : -1.3) * q * DT
          n.go = f.phase !== FREE ? 0 : a === 1 ? 1 : a === 2 ? -1 : 0; f.timer -= DT; if (f.timer <= 1e-4 && f.phase !== FREE) { if (f.phase === WIND) { n.land = true; f.phase = REST; f.timer = moves[f.move].recover / q } else { if (f.phase === HOLD) ev.push({ who: i, what: 'release', move: names[f.move], damage: +f.took.toFixed(1) }); f.phase = FREE; f.timer = 0 } }
        })
        const g = F[1].x - F[0].x, ph = F.map(f => f.phase)
        F.forEach((f, i) => { const n = N[i], o = F[1 - i], m = moves[f.move], far = m.reach * f.body.size, op = ph[1 - i], near = n.land && g <= far + .28 && (m.grab || g >= .5 * far) && (op === DOWN) === m.floor; n.stopped = near && op === GUARD && !m.low && !m.grab && !f.sly; n.under = near && op === UNDER && m.high && !f.sly; n.clean = near && !n.stopped && !n.under; n.d = m.dmg * f.edge * f.body.power / o.body.tough * (op === REST ? 1.4 : 1) * (f.sly ? 1.3 : 1) * (f.ans ? 1.3 : 1) * (.6 + .4 * clamp(f.stam / 50, 0, 1)) * (op === UNDER && !m.high ? 1.25 : 1) })
        // a grab goes through a block; a blow that lands at the same moment breaks it, and two grabs break each other
        { const c = N.map(n => n.clean); F.forEach((f, i) => { if (moves[f.move].grab && c[1 - i]) N[i].clean = false }) }
        F.forEach((f, i) => { const n = N[i], m = moves[f.move], op = ph[1 - i]; n.holds = n.clean && m.hold > 0; n.throws = n.clean && m.down > 0; n.dealt = (n.holds ? 0 : n.clean ? n.d : n.stopped ? .15 * n.d : 0) + n.squeeze
          if (n.land) { if (!n.clean) f.timer += .1; ev.push(n.holds ? { who: i, what: 'hold', move: m.name, lasts: m.hold } : { who: i, what: n.throws && m.grab ? 'throw' : n.clean ? 'hit' : n.stopped ? 'blocked' : n.under ? 'ducked' : 'miss', move: m.name, damage: +n.dealt.toFixed(1), counter: n.clean && op === REST, ...(n.throws ? { down: m.down } : {}) }) } })
        F.forEach((f, i) => { const o = N[1 - i], om = moves[F[1 - i].move], n = N[i], m = moves[f.move]; let push = 0; if (o.throws) { f.phase = DOWN; f.timer = om.down; push = .3 } else if (o.holds) { f.phase = HELD; f.timer = om.hold; push = (.5 - g) / 2 } else if (n.holds) { f.phase = HOLD; f.timer = m.hold; f.grip = n.d / m.hold; f.took = 0; push = (.5 - g) / 2 } else if (o.clean) { f.phase = STUN; f.timer = .25 + .015 * o.d; push = names[F[1 - i].move] === 'boot' ? .6 : .12 + .01 * o.d } else if (o.stopped) push = .1; f.x = clamp(f.x - (i ? -1 : 1) * push, -WALL, WALL) })
        const lack = .45 - (F[1].x - F[0].x); if (lack > 0) { const mid = clamp((F[0].x + F[1].x) / 2, -WALL + .225, WALL - .225); F[0].x = mid - .225; F[1].x = mid + .225 }
        const now = F[1].x - F[0].x
        F.forEach((f, i) => { const n = N[i], o = N[1 - i], e = f.ema, mix = (k, on, v, r) => { if (on) e[k] = e[k] * (1 - r) + v * r }
          f.stam = clamp(f.stam - (o.stopped ? 4 + .8 * o.d : 0) + (f.phase === FREE ? 9 : 4) * DT, 0, 100); f.hp = Math.max(0, f.hp - o.dealt); if (f.phase === FREE) f.timer = 0
          if (F.every(q => q.phase < DOWN) && was.every(q => q < DOWN)) { e[0] = e[0] * (1 - DT / 4) + n.hit / 4; e[1] = e[1] * (1 - DT / 3) + now * DT / 3 } mix(2, n.hit, +(f.since < .35), .15); mix(3, n.hit, +(was[1 - i] === REST || f.danger < .55), .15); mix(4, n.blk || n.dck, +n.blk, .2); mix(5, n.land || n.pull, +n.pull, .15); mix(6, n.hit, f.row[9 + f.move], .15)
          f.since = f.phase === WIND || f.phase === REST || f.phase === HOLD || n.from === WIND ? 0 : f.since + DT; f.danger = o.land ? 0 : f.danger + DT; f.bluff = n.pull ? 0 : f.bluff + DT; f.go = n.go; f.act = act[i]; f.late = [f.late[1], seen(f)] })
        B.t += DT; if (F[0].hp <= 0 || F[1].hp <= 0 || B.t > 45) { B.over = true; B.winner = F[0].hp === F[1].hp ? null : +(F[1].hp > F[0].hp); ev.push({ what: 'over', winner: B.winner }) } return ev
      } }
    return B
  }
  const style = n => { const k = String(n).toLowerCase(), S = model.styles ?? {}, f = S[k] ? k : Object.keys(S).find(x => S[x].aka?.includes(k)); if (!f) throw new Error(`no style called ${n}`); return card({ ...S[f], name: f }) }
  return { styles: model.styles ?? {}, style, moves: names, actions: ACTS, card, bout, wants }
}
const PULLED = 5
