// From plain words to a fighter: describe('a patient old boxer who fakes a lot and goes wild when hurt') -> { card, heard }
// A list of words, no internet. heard says what it understood, so a game can show it. Words it does not know change nothing.
// Give it school.styles as the third argument and it knows the whole style book: describe('an old sumo who fakes', 'Bo', school.styles)
const PUNCH = ['cross', 'hook', 'upper'], R = (re, set, say) => ({ re, set, say })
const HURT = /\b(when|once|if|after|while)\b[^,.;]*\b(hurt|losing|loses|behind|weak|tired|wounded|cornered|bleeding|beaten|low)\b|\b(hurt|losing|wounded|cornered)\b/
const LIST = [
  R(/kick ?box\w*|muay thai/, { favourites: ['cross', 'round', 'low'], combos: .7 }, 'kickboxer'), R(/(?<!kick ?)\bbox(er|es|ing)\b/, { favourites: PUNCH, distance: .25, combos: .75 }, 'boxer'), R(/karate|taekwondo|martial art\w*/, { favourites: ['side', 'round', 'straight'], distance: .75, combos: .2 }, 'karate'),
  R(/capoeira|danc\w+/, { favourites: ['wheel', 'crescent', 'sweep'], guard: .1, distance: .7 }, 'moves like a dancer'), R(/brawl\w*|street ?fight\w*|thug/, { favourites: ['hook', 'boot', 'body'], aggression: .85, distance: .1 }, 'brawler'), R(/drunk\w*/, { favourites: ['lash', 'sweep', 'boot'], trick: .8, guard: .15 }, 'drunk'), R(/ninja|assassin/, { favourites: ['spun', 'sweep', 'heel'], trick: .8, counter: .85, weight: -.7 }, 'ninja'),
  R(/aggressive|angry|furious|fierce|relentless|never stops|attacks?\b|hot.?headed|reckless|impatient|wild|brutal|savage/, { aggression: .95, counter: .15 }, 'attacks a lot'), R(/(?<!im)patient\w*|calm|waits?|waiting|quiet|careful|cautious|defensive|shy|gentle|lazy|slow to/, { aggression: .12, counter: .8 }, 'waits'),
  R(/counter\w*|punish\w*|mistakes?|strikes? back/, { counter: 1 }, 'answers mistakes'), R(/keeps? (his |her |their |its )?distance|stays? (far|away|back)|from (far|a distance)|long range|runs? away|coward\w*|afraid|scared/, { distance: 1 }, 'stays far'), R(/gets? close|up close|in (your|the) face|chest to chest|close range|stays? close/, { distance: 0 }, 'comes close'),
  R(/combos?|chains?|flurr\w+|combinations?|many (blows|punches|hits)/, { combos: 1 }, 'blows in chains'), R(/one (blow|punch|hit|kick|strike)|single (blow|punch|hit|kick|strike)s?|one at a time/, { combos: 0 }, 'one blow at a time'), R(/blocks?\b|blocking|shield\w*|guards?\b|sturdy/, { guard: 1 }, 'blocks'), R(/ducks?\b|dodg\w+|slipper\w+|evasive|evades?|nimble|agile/, { guard: 0 }, 'ducks'),
  R(/feints?|fak(es?|ing)|tricks?\b|tricky|sneaky|sly|cunning|cheats?|dirty|clever|deceiv\w+|unpredictable/, { trick: 1 }, 'fakes'), R(/honest|honou?rable|noble|proud|direct|simple/, { trick: 0 }, 'never fakes'),
  R(/huge|giant|massive/, { weight: .9, size: 1 }, 'huge'), R(/heavy|fat|strong|muscular|big|tank/, { weight: .8, size: .4 }, 'heavy'), R(/light|quick|fast|skinny|thin/, { weight: -.9 }, 'light and quick'), R(/\btall|long (arms|legs)/, { size: .9 }, 'tall'), R(/short|small|tiny|little|child\w*/, { size: -.9, weight: -.5 }, 'small'), R(/\bold\b|elderly|veteran|master|grand(ma|pa|mother|father)/, { aggression: .25, counter: .85 }, 'old and wise'), R(/young|teenage\w*|rookie|eager/, { aggression: .8, counter: .25, weight: -.4 }, 'young'),
  R(/kick(s|er|ing)?\b(?! ?box)/, { favourites: ['round', 'side', 'arc'] }, 'kicks'), R(/punch\w*|fists?/, { favourites: PUNCH }, 'punches'), R(/sweep\w*|trips?\b/, { add: 'sweep' }, 'sweeps'), R(/uppercuts?/, { add: 'upper' }, 'uppercuts'), R(/spin\w*/, { add: 'spun' }, 'spins'), R(/back ?fist\w*/, { add: 'lash' }, 'backfists'), R(/jump\w*|flying/, { add: 'kick' }, 'jump kicks'), R(/head ?kicks?/, { add: 'high' }, 'kicks to the head')]
const WILD = /wild|crazy|angry|angrier|furious|rage|berserk|reckless|attacks?|faster|harder|aggressive|desperate|dangerous|explodes?/, QUIET = /quiet|calm\w*|careful|cautious|runs?|hides?|back|defen\w+|scared|panics?|gives? up|slow\w*|patient/
const NOT = /\b(not|never|no|isn'?t|doesn'?t|don'?t|without|hardly|rarely|stops?)\s+(\w+\s+){0,1}$/
export function describe(text, name = 'fighter', styles = {}) {
  const card = { name }, heard = []; let add = [], t = String(text).toLowerCase().replace(/’/g, "'")
  const style = Object.keys(styles).filter(n => new RegExp(`\\b${n}\\b`).test(t)).sort((a, b) => b.length - a.length)[0]   // a style by name first, then what is said about this one
  if (style) { Object.assign(card, styles[style]); heard.push(style); t = t.replace(style, ' ') }
  for (const part of t.split(/[,.;!?\n]| but | and (?=(?:he|she|they|it|when|if|once|goes|gets|then)\b)/)) {
    if (HURT.test(part)) { const w = WILD.exec(part), q = QUIET.exec(part); if (w && !NOT.test(part.slice(0, w.index))) { card.temper = 1; heard.push('wild when badly hurt') } else if (q || w) { card.temper = -1; heard.push('quiet when badly hurt') } continue }
    for (const { re, set, say } of LIST) { const m = re.exec(part); if (!m) continue; const no = NOT.test(part.slice(0, m.index)); if (no && !('trick' in set || 'aggression' in set || 'guard' in set || 'combos' in set || 'distance' in set)) continue
      for (const [k, v] of Object.entries(set)) if (k === 'add') add.push(v); else if (k === 'favourites') { if (!no) card.favourites = v } else card[k] = no ? (k === 'weight' || k === 'size' ? -v : 1 - v) : v
      heard.push(no ? `not: ${say}` : say) } }
  if (add.length) card.favourites = [...new Set([...add, ...(card.favourites ?? ['cross', 'round', 'hook'])])].slice(0, 3)
  return { card, heard: [...new Set(heard)] }
}
