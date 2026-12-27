// A face that feels. Expressions fade in and out, and it blinks by itself, at uneven moments. For any mesh with face shapes named blink, warm, sorrow, wry, smile, effort, awe: hero/folk.py and hero/human.py make them for every body (UNITS holds the recipes, add your own there).
//   const mood = new Mood(meshes);   every picture: mood.tick(dt, { warm: .4 });   what is not named fades away by itself. Meant: { sorrow: .8, closed: 1 } keeps the eyes shut
// warm .4 is a good face at rest: a smile all the time is a mask. Sorrow and the crooked smile (wry) come for a moment. One strong feeling at a time.
export class Mood {
  constructor(meshes) { this.m = [].concat(meshes).filter(m => m.morphTargetDictionary); this.now = {}; this.t = 1 + Math.random() * 2; this.lid = 1; }
  tick(dt, want = {}) {
    if ((this.t -= dt) <= 0) { this.t = Math.random() < .18 ? .28 : 1.8 + Math.random() * 3.6; this.lid = 0; } this.lid += dt / .17; const l = this.lid, shut = Math.max(want.closed || 0, l < .35 ? l / .35 : l < .55 ? 1 : Math.max(0, 1 - (l - .55) / .45));   // now and then two in a row
    const k = 1 - Math.exp(-9 * dt), now = this.now; for (const m of this.m) for (const n in m.morphTargetDictionary) now[n] ??= 0;
    for (const n in now) if (n !== 'blink') now[n] += ((want[n] || 0) - now[n]) * k;
    now.blink = Math.max(0, shut * (1 - .3 * (now.warm || 0) - .28 * (now.sorrow || 0)));                       // these two close the lids a little already
    for (const m of this.m) for (const n in m.morphTargetDictionary) m.morphTargetInfluences[m.morphTargetDictionary[n]] = now[n];
  }
}
