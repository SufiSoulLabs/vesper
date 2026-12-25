// The city: everything that does not move by itself, drawn in ink and light.
const INK = 0x0d0b1e, RIM = 0xff9a7a;
const rnd = s => () => (s = Math.imul(s ^ s >>> 15, 2246822519) + 0x9e3779b9 | 0, ((s ^ s >>> 13) >>> 0) / 4294967296);
const G = () => new PIXI.Graphics();
const grad = (a, b, c) => new PIXI.FillGradient({ type: 'linear', start: { x: 0, y: 0 }, end: { x: 0, y: 1 }, colorStops: c ? [{ offset: 0, color: a }, { offset: .5, color: b }, { offset: 1, color: c }] : [{ offset: 0, color: a }, { offset: 1, color: b }], textureSpace: 'local' });
const canvasTex = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return PIXI.Texture.from(c); };

const LEVEL = {                       // x, width, roof height; hue; sign; roof furniture
  roofs: [
    { x: -500, w: 1480, y: 0, hue: 0, sign: ['RADIO', 120, 0x5fe0ff], tower: -260 },
    { x: 1130, w: 640, y: -70, hue: 1, sign: ['NOODLES', 330, 0xff5b3a], vents: 1 },
    { x: 2500, w: 720, y: 70, hue: 2, tower: 560, sign: ['HOTEL', 250, 0xff6fae] },
    { x: 3400, w: 560, y: -30, hue: 0, vents: 1, sign: ['24 HOURS', 170, 0x7dffb0] },
    { x: 4500, w: 760, y: 190, hue: 1, tower: 90, sign: ['CINEMA', 400, 0xffc04d] },
    { x: 5420, w: 520, y: 90, hue: 2, sign: ['BOOKS', 16, 0x5fe0ff] },
    { x: 6740, w: 940, y: 200, hue: 0, sign: ['ARCADE', 620, 0xff6fae] },
    { x: 7840, w: 1700, y: 130, hue: 1 },
  ],
  rails: [[1700, -190, 2560, -40], [5880, -30, 6830, 90]],
  lamps: [{ x: 640, who: 'reader', line: 'Hey! I was reading.' }, { x: 1500, who: 'pair', line: 'There goes our date.' }, { x: 2780 }, { x: 3590, who: 'child', line: 'Mum? It’s dark.' }, { x: 4700 }, { x: 5790, wanderer: true, line: 'Take it. You look tired.' }, { x: 6960, who: 'old', line: 'Make it count, then.' }],
  drones: [[2900, -130], [3150, -60], [3850, -190], [4900, 10], [5130, -60], [5080, 60], [6300, -110], [7000, 30], [7250, -30]],
};

const HUES = [[0x3b4690, 0x171a45, 0x2a3270], [0x5a3a86, 0x1f1648, 0x432c6c], [0x2f5a86, 0x12254c, 0x24466c]];
const GLASS = [0xffd98a, 0xffc05a, 0xfff0c0, 0xffa95a];

function makeBuilding(b, i) {
  const c = new PIXI.Container(), base = G(), lights = G(), R = rnd(i * 77 + 5), H = 1150, [hi, lo, mid] = HUES[b.hue];
  c.position.set(b.x, b.y);
  base.rect(0, 0, b.w, H).fill(grad(hi, lo)).stroke({ width: 7, color: INK });
  base.rect(4, 26, Math.min(70, b.w * .1), H).fill({ color: INK, alpha: .28 });
  base.rect(b.w - 11, 26, 6, H).fill({ color: RIM, alpha: .75 });
  for (let y = 210; y < H; y += 230) base.rect(4, y, b.w - 8, 12).fill(mid).rect(4, y + 12, b.w - 8, 5).fill({ color: INK, alpha: .6 });
  const n = Math.floor((b.w - 90) / 82), gap = (b.w - 60) / n;
  for (let r = 0; r < 9; r++) for (let k = 0; k < n; k++) {
    const x = 44 + k * gap, y = 72 + r * 115, w = 46, h = 66;
    base.rect(x - 5, y - 5, w + 10, h + 10).fill(INK).rect(x, y, w, h).fill(0x1a1d47).poly([x, y + h, x + w * .75, y, x + w, y, x + w * .25, y + h]).fill({ color: 0x3a4690, alpha: .5 }).rect(x - 9, y + h + 5, w + 18, 7).fill(mid).stroke({ width: 3, color: INK });
    if (R() < .62) {
      lights.rect(x, y, w, h).fill(GLASS[R() * 4 | 0]);
      const q = R();
      if (q < .16) lights.circle(x + 23, y + 34, 9).fill(0x4a2338).roundRect(x + 10, y + 43, 26, 24, 9).fill(0x4a2338);                                           // somebody at home
      else if (q < .26) lights.poly([x + 8, y + h, x + 12, y + 44, x + 16, y + 38, x + 19, y + 44, x + 25, y + 44, x + 28, y + 38, x + 31, y + 45, x + 34, y + h]).fill(0x4a2338);   // a cat
      else if (q < .5) lights.rect(x, y, w, 20 + R() * 26).fill({ color: 0xff8a5a, alpha: .75 });                                                             // a blind
      lights.rect(x + w / 2 - 2, y, 4, h).fill(INK).rect(x, y + 27, w, 4).fill(INK);
    }
  }
  if (i % 3 === 0) for (let r = 0; r < 6; r++) { const y = 176 + r * 115, x = b.w * .52, d = r % 2 ? 1 : -1; base.rect(x - 70, y, 150, 6).fill(INK).moveTo(x - 60 * d, y).lineTo(x + 60 * d, y + 115).stroke({ width: 6, color: INK }).moveTo(x - 68, y - 34).lineTo(x + 78, y - 34).stroke({ width: 4, color: INK }); for (let q = -68; q < 80; q += 18) base.moveTo(x + q, y - 34).lineTo(x + q, y).stroke({ width: 3, color: INK }); }
  base.rect(-16, -2, b.w + 32, 30).fill(mid).stroke({ width: 7, color: INK }).rect(-12, 1, b.w + 24, 6).fill({ color: RIM, alpha: .95 });
  const back = G();
  if (b.tower !== undefined) {
    const x = b.tower;
    back.moveTo(x - 46, 0).lineTo(x - 34, -120).moveTo(x + 46, 0).lineTo(x + 34, -120).moveTo(x - 44, -20).lineTo(x + 36, -100).moveTo(x + 44, -20).lineTo(x - 36, -100).stroke({ width: 8, color: INK });
    back.roundRect(x - 62, -232, 124, 118, 6).fill(0x7a3a52).stroke({ width: 7, color: INK }).poly([x - 74, -230, x, -292, x + 74, -230]).fill(0x4a2338).stroke({ width: 7, color: INK, join: 'round' }).rect(x - 60, -200, 120, 7).fill(INK).rect(x - 60, -150, 120, 7).fill(INK).rect(x + 48, -226, 9, 106).fill(RIM);
  }
  if (b.vents) for (const [x, w, h] of [[70, 92, 58], [176, 54, 84]]) { back.rect(x, -h, w, h).fill(0x343b74).stroke({ width: 6, color: INK }).rect(x + w - 10, -h + 4, 6, h - 6).fill(RIM); for (let y = -h + 16; y < -10; y += 12) back.rect(x + 10, y, w - 28, 5).fill(INK); }
  back.moveTo(b.w - 60, 0).lineTo(b.w - 60, -150).moveTo(b.w - 84, -120).lineTo(b.w - 36, -120).moveTo(b.w - 78, -96).lineTo(b.w - 42, -96).stroke({ width: 5, color: INK });
  const neon = new PIXI.Container();
  if (b.sign) {
    const [text, x, col] = b.sign, t = new PIXI.Text({ text, style: { fontFamily: 'Display', fontSize: 92, fill: 0xfffaf0, stroke: { color: col, width: 7, join: 'round' }, letterSpacing: 4 }, resolution: 2 });
    const w = t.width + 44;
    back.rect(x + 24, -110, 9, 110).fill(INK).rect(x + w - 34, -110, 9, 110).fill(INK).rect(x, -236, w, 132).fill(0x15122e).stroke({ width: 7, color: INK });
    const off = new PIXI.Text({ text, style: { fontFamily: 'Display', fontSize: 92, fill: 0x2c2858, letterSpacing: 4 }, resolution: 2 }); off.position.set(x + 24, -226);
    t.position.set(x + 20, -230);
    const halo = new PIXI.Sprite(TEX.glow); halo.anchor.set(.5); halo.position.set(x + w / 2, -170); halo.width = w * 1.9; halo.height = 460; halo.tint = col; halo.alpha = .5; halo.blendMode = 'add';
    const spill = new PIXI.Sprite(TEX.glow); spill.anchor.set(.5); spill.position.set(x + w / 2, 6); spill.width = w * 1.5; spill.height = 50; spill.tint = col; spill.alpha = .9; spill.blendMode = 'add';   // the sign colours the roof
    neon.addChild(halo, G().rect(x + 7, -229, w - 14, 118).stroke({ width: 5, color: col }), t); c.addChild(back, off, neon, base, lights, spill); neon.spill = spill;
  } else c.addChild(back, base, lights);
  return { c, lights, neon, power: 1, want: 1 };
}

function makeLamp(x, y) {
  const c = new PIXI.Container(); c.position.set(x, y);
  const post = G().moveTo(0, 0).lineTo(0, -196).bezierCurveTo(0, -236, 40, -240, 62, -224).stroke({ width: 9, color: INK, cap: 'round' }).rect(-13, -16, 26, 16).fill(INK).poly([36, -214, 88, -214, 76, -234, 48, -234]).fill(INK);
  const lit = new PIXI.Container(), cone = new PIXI.Sprite(TEX.cone); cone.anchor.set(.5, 0); cone.position.set(62, -210); cone.width = 260; cone.height = 214; cone.alpha = .5; cone.blendMode = 'add';
  const halo = new PIXI.Sprite(TEX.glow); halo.anchor.set(.5); halo.position.set(62, -208); halo.scale.set(1.9); halo.tint = 0xffb04a; halo.blendMode = 'add';
  const floor = new PIXI.Sprite(TEX.glow); floor.anchor.set(.5); floor.position.set(62, 4); floor.width = 300; floor.height = 46; floor.tint = 0xffc870; floor.blendMode = 'add';
  lit.addChild(cone, halo, floor, G().ellipse(62, -211, 21, 9).fill(0xfff8dc)); c.addChild(lit, post);
  return { c, lit };
}

function makePerson(kind) {            // small, quick shapes; the pose does the talking
  const g = G(), S = { width: 5, color: INK, join: 'round', cap: 'round' }, skin = 0xc98a62;
  const one = (x, h, coat, hair, sx = 1) => { g.moveTo(x - 6, 0).lineTo(x - 5, -h * .4).moveTo(x + 7, 0).lineTo(x + 5, -h * .4).stroke({ width: 9, color: INK, cap: 'round' }); g.poly([x - 15, -h * .28, x - 11, -h * .72, x + 11, -h * .72, x + 15, -h * .28]).fill(coat).stroke(S); g.circle(x + 2 * sx, -h * .84, h * .125).fill(skin).stroke(S); g.poly([x - 13 * sx, -h * .8, x - 13 * sx, -h * .95, x - 2 * sx, -h * 1.02, x + 13 * sx, -h * .97, x + 14 * sx, -h * .9, x + 2 * sx, -h * .91, x - 5 * sx, -h * .8]).fill(hair).stroke(S); };
  if (kind === 'reader') { g.rect(-46, -34, 78, 8).fill(0x7a3a52).stroke(S).moveTo(-38, -26).lineTo(-38, 0).moveTo(24, -26).lineTo(24, 0).stroke({ width: 6, color: INK }); g.moveTo(-8, -32).lineTo(20, -30).lineTo(22, -4).stroke({ width: 15, color: INK, cap: 'round', join: 'round' }).moveTo(-8, -32).lineTo(20, -30).lineTo(22, -4).stroke({ width: 7, color: 0x46508c, cap: 'round', join: 'round' }); g.poly([-22, -32, -16, -76, 6, -76, 8, -32]).fill(0x4f8f8b).stroke(S); g.circle(2, -90, 14).fill(skin).stroke(S).poly([-15, -84, -15, -102, -2, -110, 13, -104, 14, -97, 2, -98, -4, -84]).fill(0x3d2440).stroke(S); g.poly([10, -62, 28, -72, 32, -52, 14, -44]).fill(0xfff4e0).stroke(S); }
  if (kind === 'pair') { one(-18, 104, 0xe9b44c, 0x2b1a2c); one(20, 98, 0x9a4a78, 0x8a4a2a, -1); }
  if (kind === 'child') { one(0, 68, 0xff7a4a, 0x2b1a2c); g.moveTo(12, -40).lineTo(34, -120).stroke({ width: 2, color: 0xfff4e0 }).poly([34, -120, 50, -140, 36, -164, 20, -142]).fill(0x5fe0ff).stroke(S); }
  if (kind === 'old') { one(0, 92, 0x4a5a8c, 0xe6e0ee); g.moveTo(15, -48).lineTo(28, 0).stroke({ width: 5, color: INK, cap: 'round' }); }
  return g;
}

function makeBig(kind) {               // the two places at the end: dark until you decide
  const c = new PIXI.Container(), g = G(), l = G(), R = rnd(kind === 'hospital' ? 3 : 9);
  const block = (x, w, h, a, b, roof, skip = 0) => {
    g.rect(x, -h, w, h).fill(grad(a, b)).stroke({ width: 7, color: INK }).rect(x + w - 11, -h + 4, 6, h).fill({ color: RIM, alpha: .7 }); if (roof) g.poly([x - 14, -h, x + w / 2, -h - 74, x + w + 14, -h]).fill(0x5c2a48).stroke({ width: 7, color: INK, join: 'round' });
    for (let y = -h + 30 + skip * 74; y < -50; y += 74) for (let q = x + 24; q < x + w - 40; q += 56) { if (kind === 'hospital' && w === 430 && q > 90 && q < 306) continue; g.rect(q, y, 32, 44).fill(0x14163a).stroke({ width: 5, color: INK }); l.rect(q + 2, y + 2, 28, 40).fill(GLASS[R() * 4 | 0]); if (R() < .3) l.circle(q + 16, y + 24, 7).fill(0x4a2338).roundRect(q + 6, y + 31, 20, 11, 5).fill(0x4a2338); }
  };
  if (kind === 'hospital') { block(0, 430, 420, 0x46589c, 0x1c2358); block(130, 170, 520, 0x5468ac, 0x26306a, 0, 2); g.rect(166, -496, 98, 98).fill(0x15122e).stroke({ width: 6, color: INK }); g.rect(203, -484, 24, 74).fill(0x33305e).rect(178, -459, 74, 24).fill(0x33305e); l.rect(203, -484, 24, 74).fill(0xff5b6a).rect(178, -459, 74, 24).fill(0xff5b6a); }
  else { block(0, 170, 300, 0x7a3f74, 0x2d1a4c, 1); block(184, 150, 380, 0x4b4590, 0x1e1b4a, 1); block(348, 180, 270, 0x86506c, 0x331f4a, 1); }
  l.alpha = 0; const halo = new PIXI.Sprite(TEX.glow); halo.anchor.set(.5); halo.position.set(240, -250); halo.width = 1100; halo.height = 1000; halo.tint = 0xffa04a; halo.blendMode = 'add'; halo.alpha = 0;
  c.addChild(halo, g, l); return { c, l, halo };
}

function skyline(w, h, colour, lo, hi, lit, seed, windows) {
  return canvasTex(w, h, x => {
    const R = rnd(seed); let X = 0;
    while (X < w) {
      let bw = 60 + R() * 110; if (w - X - bw < 60) bw = w - X;
      const top = h - lo - R() * (hi - lo), g = x.createLinearGradient(0, top, 0, h); g.addColorStop(0, colour[0]); g.addColorStop(1, colour[1]); x.fillStyle = g; x.fillRect(X, top, bw + 1, h);
      const k = R(); if (k < .3) { x.beginPath(); x.moveTo(X + bw * .2, top + 1); x.lineTo(X + bw * .5, top - 46); x.lineTo(X + bw * .8, top + 1); x.fill(); } else if (k < .6) x.fillRect(X + bw * .45, top - 60, 5, 62); else if (k < .75) { x.fillRect(X + bw * .2, top - 26, bw * .5, 28); }
      x.fillStyle = '#ff9a7a'; x.globalAlpha = .5; x.fillRect(X + bw - 3, top, 3, h); x.globalAlpha = 1;
      for (let a = X + 12; a < X + bw - 16; a += 21) for (let b = top + 16; b < h; b += 30) if (R() < lit) { x.fillStyle = windows[R() * windows.length | 0]; x.fillRect(a, b, 9, 14); }
      X += bw;
    }
    x.clearRect(0, h - 5, w, 5);
  });
}
