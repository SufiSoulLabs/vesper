// Do fighter.js and ring.py agree? python fighters/check.py model.npz T.json && node fighters/check.mjs T.json
import { readFileSync } from 'fs'; import { open, TRAITS } from './fighter.js'
const d = JSON.parse(readFileSync(process.argv[2])), S = open(JSON.parse(readFileSync(new URL('model.json', import.meta.url)))); let steps = 0, worst = { look: 0, hp: 0, x: 0 }, blows = 0, grabs = 0
d.card.forEach((two, n) => { const c = two.map((r, j) => ({ edge: d.edge[n][j], ...Object.fromEntries(TRAITS.map((t, i) => [t, Math.min(1, Math.max(i > 5 ? -1 : 0, r[i]))])), favourites: d.names.filter((_, i) => r[9 + i]) })), B = S.bout(...c, 1, d.x[n][1] - d.x[n][0])
  for (const r of d.rows) { for (const i of [0, 1]) B.look(i).forEach((v, k) => { worst.look = Math.max(worst.look, Math.abs(v - r.o[n][i][k])) })
    const ev = B.step({ 0: r.a[n][0], 1: r.a[n][1] }); blows += ev.filter(e => e.what === 'hit').length; grabs += ev.filter(e => e.what === 'hold' || e.what === 'throw').length; steps++; for (const i of [0, 1]) { worst.hp = Math.max(worst.hp, Math.abs(B.fighters[i].hp - r.hp[n][i])); worst.x = Math.max(worst.x, Math.abs(B.fighters[i].x - r.x[n][i])) } if (r.done[n]) break } })
const ok = Object.values(worst).every(v => v < .02); console.log(ok ? 'same' : 'DIFFERENT', steps, 'steps', blows, 'hits', grabs, 'throws and holds, biggest difference', worst); process.exit(ok ? 0 : 1)
