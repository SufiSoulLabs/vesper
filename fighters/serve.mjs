// The same fighters over the web, for a game in any language: node fighters/serve.mjs [port]
//   GET  /card?name=Old Marrow          a fighter from a name
//   POST /describe  { text, name }      plain words -> { card, heard, missing }
//   POST /card      { aggression: .9 }  checks a card you wrote and fills in the rest
//   POST /bout      { a, b, seed }      a whole bout, blow by blow (a and b: cards or names)
//   POST /choose    { a, b, seed, moves }   replays the bout so far and gives the next move of both. moves: a list of [side 0, side 1], as answered before
import { createServer } from 'http'; import { readFileSync } from 'fs'; import { pathToFileURL } from 'url'; import { open } from './fighter.js'; import { describe } from './words.js'
const S = open(JSON.parse(readFileSync(new URL('model.json', import.meta.url))))
export const server = createServer(async (q, r) => {
  const say = (c, v) => { r.writeHead(c, { 'content-type': 'application/json', 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type' }); r.end(JSON.stringify(v)) }
  try {
    if (q.method === 'OPTIONS') return say(200, {}); const u = new URL(q.url, 'http://x'); let t = ''; for await (const c of q) { t += c; if (t.length > 1e5) return say(413, { error: 'too long' }) }
    if (q.method === 'GET' && u.pathname === '/card') return say(200, S.card(u.searchParams.get('name') ?? 'nobody')); if (q.method !== 'POST') return say(404, { error: 'see the top of serve.mjs' })
    const b = JSON.parse(t || '{}'); if (u.pathname === '/card') return say(200, S.card(b)); if (u.pathname === '/describe') { const d = describe(String(b.text ?? '').slice(0, 1000), b.name, S.styles); return say(200, { ...d, card: S.card(d.card) }) } if (!['/bout', '/choose'].includes(u.pathname)) return say(404, { error: 'see the top of serve.mjs' })
    const B = S.bout(b.a ?? 'a', b.b ?? 'b', b.seed ?? 1), log = []
    if (u.pathname === '/bout') { while (!B.over) for (const e of B.step()) log.push({ t: +B.t.toFixed(1), ...e }); return say(200, { cards: B.fighters.map(f => f.card), winner: B.winner, seconds: +B.t.toFixed(1), log }) }
    for (const m of (b.moves ?? []).slice(0, 500)) B.step({ 0: m[0], 1: m[1] }); say(200, { over: B.over, winner: B.winner, next: B.over ? null : [0, 1].map(i => S.actions[B.choose(i)]), fighters: B.fighters.map(f => ({ hp: f.hp, stamina: f.stam, x: f.x })) })
  } catch (e) { say(400, { error: e.message }) }
})
if (import.meta.url === pathToFileURL(process.argv[1]).href) { const port = +process.argv[2] || 8787; server.listen(port, () => console.log(`http://localhost:${port}`)) }
