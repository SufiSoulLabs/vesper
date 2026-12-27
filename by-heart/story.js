// Every line of the game, so they can be read in one go. One sentence says what it is about: somebody who forgets your name can still know your hand.
export const WHO = [null,
  { who: 'child', size: 1, before: 'Her little sister. She kept a place for her under the loom.', after: ['The little sister', 'She let me choose the colours!'], power: 'The thread pulls now. Strike from far away.' },
  { who: 'heavy', size: 1, before: 'The baker. He fed her, the winter she had nothing.', after: ['The baker', 'She paid me in curtains.'], power: 'Your shawl catches the wind. Let go, and stay up.' },
  { who: 'elder', size: 1, before: 'My grandfather. She still lays out his cup.', after: ['My grandfather', 'Tell her the blue was always her best.'] }];
export const FILM = ['My grandmother sewed this valley.', 'Every stitch in it is somebody she loves.', 'Then the moths came, and she began to forget them.', 'This morning she asked me my name.', 'So I took the end of her thread.'];
export const TAKEN = ['I had given all of it away.', 'And who was I?'];
export const CALLS = [['The little sister', 'Hold on!'], ['The baker', 'We have the other end.'], ['My grandfather', 'Pull.']], BACK = 'What you give away, they keep for you.';
export const MOTH = [['The moth', 'I only eat what nobody is holding.'], 'I am holding it.'], FED = ['The moth', 'Then hold it. Hold all of it.'];
export const END = [['My grandmother', 'Have we met?'], 'She did not know my name.', 'She knew my hand.'];
export const HINT = { move: ['{W}{A}{S}{D} follow the red thread', 'Follow the red thread'], press: ['Hold {Space} to sink into the cloth. Let go to fly', 'Hold DOWN to sink into the cloth. Let go to fly'], hit: ['{J} or click to strike. Hold {Space} to slip under a blow', 'STRIKE. Hold DOWN to slip under a blow'], give: ['Hold {E} to give the thread', 'Hold GIVE'], pull: ['Hold {E}', 'Hold GIVE'], hand: ['Hold out your hand. {E}', 'Hold out your hand. GIVE'], skip: ['Any key to skip', 'Tap to skip'] };
