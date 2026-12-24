// Neighbours who remember. Everything that has happened is one flat list of facts; every line says which facts it needs; the line that needs the most wins, and what he did for that very person counts extra.
// Each line is said once, ever. The idea is from Elan Ruskin's talk on Valve's games (GDC 2012). To add a line, add a row: [name, facts it needs, words, who answers and what].
// A fact can be asked for as a value, or as [least, most]. `after` means another line has to have been said first.
export const RULES = [
  // Mrs. Okafor from 4B, and Tobi who follows her everywhere. They live on his own roof
  ['ok-first', { who: 'okafor' }, 'You are the one from the roof. Okafor, 4B. You are too thin.', ['tobi', 'He is not thin. He is fast.']],
  ['ok-lit', { who: 'okafor', lit: true }, 'My window is on. I keep going back in to look at it.', ['tobi', 'She has switched it on and off nine times.']],
  ['ok-dark', { who: 'okafor', dark: true }, 'I cook by candle now. I know who to thank for that.'],
  ['ok-dark-far', { who: 'okafor', dark: true, gives: [1, 99] }, 'You lit their street. Ours you kept. I am only saying what I see.', ['tobi', 'Are you going to give it back?']],
  ['ok-hurt', { who: 'okafor', hurts: [3, 99] }, 'You are bleeding on my tomatoes. Sit down.'],
  ['ok-far', { who: 'okafor', lit: true, gives: [2, 99] }, 'My sister rang from across the river. She has light. She would not stop talking.'],
  ['ok-star', { who: 'okafor', stars: [1, 99] }, 'There is a new star over the tower. I told them it was yours.', ['tobi', 'I saw it first!']],
  ['ok-umbra', { who: 'okafor', umbra: [1, 99] }, 'The other one came by. Same boots as you. No manners.'],
  ['ok-many', { who: 'okafor', lit: true, gives: [5, 99] }, 'Five streets. And you still have not eaten.', ['tobi', 'I am going to be Vesper when I am big.']],
  ['ok-more', { who: 'okafor', lit: true, dark: false, keeps: [1, 99] }, 'You gave us ours back. I hear somebody else is still waiting.'],
  ['ok-art', { who: 'okafor', art: true }, 'I had to go up two floors to see what you did to that roof.', ['tobi', 'She took a picture.']],
  ['to-first', { who: 'tobi' }, 'Is the cape heavy?'],
  ['to-fly', { who: 'tobi', gives: [1, 99], flew: true }, 'You FLEW. I was watching. You actually flew.', ['okafor', 'He has not blinked since.']],
  ['to-dark', { who: 'tobi', dark: true }, 'I told everybody you would come back for our light.'],
  ['to-keeps', { who: 'tobi', keeps: [2, 99] }, 'I was going to dress up as you. I am not sure now.'],
  ['to-trucks', { who: 'tobi', trucks: [1, 9] }, 'You stopped a whole truck! With your hands!'],
  // whoever lives in a building he drank says so. Whoever got their light back says that too
  ['ok-ours', { who: 'okafor', ours: true }, 'The onions were half done. HALF.', ['tobi', 'I held the torch.']], ['ok-paid', { who: 'okafor', back: true }, 'You brought it back. Good. Now you can eat.'], ['to-ours', { who: 'tobi', ours: true }, 'It is all right. You needed it. Did you need it?'],
  ['ours', { ours: true }, 'That was our kitchen you jumped off.'], ['ours2', { ours: true }, 'We are still at the table, if you look in the puddle.'], ['ours3', { ours: true }, 'It is all in the water. It will keep.'], ['ours4', { ours: true, light: [1, 99] }, 'You are carrying one. I can see it from here.'], ['ours5', { ours: true, hurts: [2, 99] }, 'Never mind the light. Are you hurt?'],
  ['back', { back: true }, 'It came back. I did not think it would.'], ['back2', { back: true }, 'Borrowed, then. Not stolen. I will tell the others.'], ['owe-many', { owes: [4, 99] }, 'Four homes on this hill, all in the water. It is pretty. Bring them back.'], ['owe-none', { took: 0, gives: [1, 99] }, 'You climbed. All the way. I watched you not take it.'],
  // people he did something for on an earlier evening
  ['cat', { helped: 'cat' }, 'Biscuit had kittens. That one has your hair.'], ['cat2', { helped: 'cat', after: 'cat' }, 'The small one climbs everything. We call her Vesper.'],
  ['kite', { helped: 'kite' }, 'Now everybody on the stairs has made one.'], ['parcel', { helped: 'parcel' }, 'I saved you two biscuits. It was four. It has been a long week.'],
  ['moths', { helped: 'moths' }, 'Forty-one birds now. One just turned up and stayed.'], ['lend', { helped: 'lend' }, 'It is still burning. We take turns looking after it.'], ['race', { helped: 'race' }, 'My sister says you cheated. Did you cheat?'],
  ['cold-help', { helped: true, dark: true }, 'You were kind to us once. So I do not understand it.'],
  // strangers, by what they have heard and what they can see
  ['lit', { lit: true }, 'We leave the curtains open now. Just to show off.'], ['lit2', { lit: true }, 'I can read again. I had forgotten how the book went.'], ['lit3', { lit: true }, 'My boy asked why the street was ever dark. I had no answer.'],
  ['lit-star', { lit: true, freed: true }, 'They hung that star up there to remind us. Look at it now.'], ['lit-back', { lit: true, returned: true }, 'You came back for us. Most people only mean to.'],
  ['dark', { dark: true }, 'Mind the step. We cannot see it either.'], ['dark2', { dark: true }, 'My father walks down eleven floors by touch.'], ['dark3', { dark: true, cold: true }, 'Do not wave at me.'],
  ['cold', { cold: true }, 'We heard about you. Keep walking.'], ['cold2', { cold: true, keeps: [2, 99] }, 'Meridian takes it with a van. You just take it.'], ['cold3', { cold: true, light: [1, 99] }, 'That is somebody\'s kitchen you are carrying.'],
  ['warm', { gives: [1, 99] }, 'You are him! The one from Ninth Street!'], ['warm2', { gives: [2, 99] }, 'My cousin says you bring it back. All of it. Is that true?'], ['warm3', { gives: [3, 99] }, 'We left the roof door open for you. In case.'], ['warm4', { gives: [3, 99], light: [4, 99] }, 'Is that ours? Is that really ours?'],
  ['star', { stars: [1, 99] }, 'I counted the stars last night. There was one too many.'], ['stars', { stars: [3, 99] }, 'They make a shape now. My daughter says it is a cape.'],
  ['freed', { freed: true }, 'That chain hummed all night. You have no idea how quiet it is.'], ['caged', { gives: [1, 99], freed: false }, 'See the star on the chain? They caged that one too.'],
  ['hurt', { hurts: [2, 99] }, 'You fell past my window. Twice.'], ['burned', { burned: [1, 99] }, 'I saw the flash. Whose light was that?'], ['carry', { light: [3, 99] }, 'You are glowing. Did you know you are glowing?'],
  ['trucks', { trucks: [1, 9] }, 'No Meridian vans today. Funny, that.'], ['umbra', { umbra: [1, 99] }, 'There are two of you. The other one does not say hello.'], ['flew', { flew: true }, 'Nobody told me you could fly. Nobody tells me anything.'],
  ['p-uptown', { place: 'uptown' }, 'The office lights stay on. Nobody is in there. Think about that.'], ['p-slips', { place: 'slips' }, 'The ferry finds us by smell now.'], ['p-garden', { place: 'garden' }, 'The trees do not know it is night any more.'], ['p-stacks', { place: 'stacks' }, 'We make the power here. We do not get any.'], ['p-blackout', { place: 'blackout' }, 'You get used to it. That is the worst part.'],
  ['art', { art: true }, 'Was that you, with the paint? I hang my washing facing it now.'], ['arts', { roofs: [3, 99] }, 'You can tell which roofs are yours. From anywhere.'],
  ['new', {}, 'Did you jump here? From where?'], ['new2', {}, 'Lovely evening. Would be nice to see it.']];
const IDLE = { okafor: ['Eat something.', 'Go on. I will keep a plate warm.'], tobi: ['Do the thing! With the lightning!', 'Hi, Vesper.'], cold: ['...'], other: ['Evening.', 'Mind how you go.', 'There he is.'] };

const holds = (want, is) => Array.isArray(want) ? is >= want[0] && is <= want[1] : want === true ? !!is : want === false ? !is : is === want;
export function pick(facts, told, rnd = Math.random) {                    // the best line nobody has said yet
  const said = id => told.includes('n:' + id), named = facts.who !== 'other'; let best = [], most = -1; const first = named && { okafor: 'ok-first', tobi: 'to-first' }[facts.who];   // people give their names before their opinions
  for (const r of RULES) { if (first && !said(first) && r[0] !== first) continue; if (facts.cold && !named && !('cold' in r[1] || r[1].dark)) continue; if (said(r[0])) continue; const need = Object.keys(r[1]), n = need.length + (r[1].helped ? 2 : 0); if (n < most || !need.every(k => k === 'after' ? said(r[1][k]) : holds(r[1][k], facts[k]))) continue; if (!need.includes('who') && named) continue; if (n > most) { most = n; best = []; } best.push(r); }
  if (best.length) { const r = best[Math.floor(rnd() * best.length)]; return { id: r[0], words: r[2], then: r[3] }; }
  const l = IDLE[facts.cold ? 'cold' : facts.who] || IDLE.other; return { id: '', words: l[Math.floor(rnd() * l.length)] };
}
