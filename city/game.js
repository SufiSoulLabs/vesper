// Vesper: run, leap, glide, ride, take light, spend light, and decide who gets it.
const TEX = {}, $ = id => document.getElementById(id), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = (r, dt) => 1 - Math.exp(-r * dt);
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = !matchMedia('(hover:hover) and (pointer:fine)').matches;
const K = 253.5 / 460, KEY = { ArrowLeft: 'L', KeyA: 'L', ArrowRight: 'R', KeyD: 'R', Space: 'J', ArrowUp: 'J', KeyW: 'J', KeyJ: 'B', KeyX: 'B', KeyE: 'D', KeyK: 'D', ArrowDown: 'D' };
const held = {}, hit = {}; let app, W, state = 'load', time = 0, stop = 0, trauma = 0, zoom = 1, zoomTo = 0, cam = { x: 0, y: 0 }, look = 'give', acc = 0;
const P = {}, stats = {}; let roofs, lamps, drones, shots, bits, rails, places, wanderer, layers, boss, rings = [], people = [], slow = 0, trail, beam, sayT = 0, said, bubble;

const image = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(PIXI.Texture.from(i)); i.onerror = () => no(new Error('could not load ' + src)); i.src = src; });

async function boot() {
  app = new PIXI.Application();
  await Promise.all([app.init({ resizeTo: window, antialias: true, resolution: Math.min(devicePixelRatio || 1, 2), autoDensity: true, background: '#171a45', preference: 'webgl' }), document.fonts.load('40px Display'), document.fonts.load('20px Body')]);
  document.body.prepend(app.canvas);
  TEX.glow = canvasTex(128, 128, (x, w) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, '#ffffffff'); g.addColorStop(.25, '#ffffff80'); g.addColorStop(.6, '#ffffff1c'); g.addColorStop(1, '#ffffff00'); x.fillStyle = g; x.fillRect(0, 0, w, w); });
  TEX.cone = canvasTex(128, 128, x => { const g = x.createLinearGradient(0, 0, 0, 128); g.addColorStop(0, '#ffd98add'); g.addColorStop(1, '#ffb04a00'); x.fillStyle = g; x.beginPath(); x.moveTo(54, 0); x.lineTo(74, 0); x.lineTo(126, 128); x.lineTo(2, 128); x.fill(); });
  const names = ['give', 'give_glow', 'keep', 'keep_glow', 'wanderer'], got = await Promise.all(names.map(n => image(n + '.webp'))); names.forEach((n, i) => TEX[n] = got[i]);
  for (const s of ['give', 'keep']) for (const n in MOVES[s].moves) for (const f of MOVES[s].moves[n]) {
    f.t = new PIXI.Texture({ source: TEX[s].source, frame: new PIXI.Rectangle(f.x, f.y, f.w, f.h) }); f.l = new PIXI.Texture({ source: TEX[s + '_glow'].source, frame: new PIXI.Rectangle(f.g % 8 * 128, (f.g >> 3) * 128, 128, 128) });
  }
  scenery(); reset(); app.ticker.add(t => frame(Math.min(t.deltaMS / 1000, .05)));
  $('keys').textContent = touch ? 'Best with sound on.' : 'Arrows or WASD to move, Space to jump and glide, J to blast, E to take light.';
  $('go').textContent = 'START'; $('go').disabled = false; state = 'intro';
}

function scenery() {
  layers = {}; const add = n => app.stage.addChild(layers[n] = new PIXI.Container());
  ['sky', 'far', 'world'].forEach(add);
  const sky = canvasTex(1024, 1024, (x, w, h) => {
    let g = x.createLinearGradient(0, 0, 0, h); [['#12143a', 0], ['#2d2f78', .34], ['#7a4590', .58], ['#e0658a', .76], ['#ffb27a', .94]].forEach(([c, s]) => g.addColorStop(s, c)); x.fillStyle = g; x.fillRect(0, 0, w, h);
  });
  layers.back = new PIXI.Sprite(sky);
  layers.sun = new PIXI.Sprite(canvasTex(700, 700, x => {
    let g = x.createRadialGradient(350, 350, 150, 350, 350, 350); g.addColorStop(0, '#ffb98aaa'); g.addColorStop(1, '#ff8a6a00'); x.fillStyle = g; x.fillRect(0, 0, 700, 700);
    g = x.createLinearGradient(0, 170, 0, 530); g.addColorStop(0, '#fff0c0'); g.addColorStop(1, '#ff8a5a'); x.fillStyle = g; x.beginPath(); x.arc(350, 350, 180, 0, 7); x.fill();
    x.fillStyle = '#e0658a'; for (let i = 0; i < 6; i++) x.fillRect(150, 392 + i * 25, 400, 3 + i * 2.6);       // bars of haze across it
    x.globalCompositeOperation = 'destination-over'; for (let r = 200; r < 340; r += 13) for (let a = 0; a < 6.283; a += 13 / r) { x.fillStyle = `rgba(255,190,150,${.5 * (1 - (r - 190) / 155)})`; x.beginPath(); x.arc(350 + Math.cos(a) * r, 350 + Math.sin(a) * r, 4.6 * (1 - (r - 190) / 165), 0, 7); x.fill(); }
  })); layers.sun.anchor.set(.5);
  layers.sky.addChild(layers.back, layers.sun);
  const tile = (t, h, s) => { const q = new PIXI.TilingSprite({ texture: t, width: 100, height: h }); q.speed = s; q.H = h; layers.far.addChild(q); return q; };
  layers.tiles = [tile(skyline(1536, 620, ['#8a4f94', '#c0628c'], 230, 520, .03, 4, ['#ffc9a0']), 620, .06), tile(skyline(1536, 620, ['#55408c', '#8a4a8c'], 170, 440, .2, 8, ['#ffc78a', '#ffdf9a']), 620, .14), tile(skyline(1536, 620, ['#332f70', '#5a3a80'], 100, 370, .34, 15, ['#ffc05a', '#ffe0a0', '#ff9a6a']), 620, .26)];
  layers.vig = new PIXI.Sprite(canvasTex(256, 256, x => { const g = x.createRadialGradient(128, 120, 80, 128, 128, 182); g.addColorStop(0, '#0d0b1e00'); g.addColorStop(1, '#0d0b1eb0'); x.fillStyle = g; x.fillRect(0, 0, 256, 256); })); app.stage.addChild(layers.vig);
  layers.white = new PIXI.Sprite(PIXI.Texture.WHITE); layers.white.alpha = 0; app.stage.addChild(layers.white);
}

function reset() {
  W = layers.world; W.removeChildren().forEach(c => c.destroy({ children: true }));
  const put = c => (W.addChild(c), c), layer = () => put(new PIXI.Container());
  const behind = layer(), town = layer(), props = layer(), things = layer(); W.hero = layer(); W.fx = layer(); W.talk = layer(); W.things = things;
  places = { hospital: makeBig('hospital'), homes: makeBig('homes') }; places.hospital.c.position.set(8060, 160); places.homes.c.position.set(8840, 160); behind.addChild(places.hospital.c, places.homes.c);
  roofs = LEVEL.roofs.map((r, i) => { const m = makeBuilding(r, i); town.addChild(m.c); return { ...r, ...m }; });
  rails = LEVEL.rails.map(([x1, y1, x2, y2]) => { const g = G(); for (const [x, y] of [[x1, y1], [x2, y2]]) g.moveTo(x, y - 14).lineTo(x, y + 260).stroke({ width: 13, color: INK, cap: 'round' }).moveTo(x - 24, y).lineTo(x + 24, y).stroke({ width: 9, color: INK }); g.moveTo(x1, y1).lineTo(x2, y2).stroke({ width: 10, color: INK }).moveTo(x1, y1 - 2).lineTo(x2, y2 - 2).stroke({ width: 4, color: 0x5fe0ff }); behind.addChild(g); return { x1, y1, x2, y2, s: (y2 - y1) / (x2 - x1) }; });
  lamps = LEVEL.lamps.map(l => {
    const roof = roofs.find(r => l.x >= r.x && l.x <= r.x + r.w), y = roof.y, o = { ...l, y, roof, full: 1, want: 1 };
    if (l.wanderer) { const s = new PIXI.Sprite(TEX.wanderer); s.anchor.set(.5, .981); s.scale.set(.44); s.position.set(l.x, y); const h = new PIXI.Sprite(TEX.glow); h.anchor.set(.5); h.scale.set(1.9); h.tint = 0xffb04a; h.blendMode = 'add'; h.position.set(l.x + 23, y - 116); things.addChild(h, s); o.lit = h; o.s = s; wanderer = o; }
    else { const m = makeLamp(l.x, y); props.addChild(m.c); o.lit = m.lit; if (l.who) { const p = makePerson(l.who); p.position.set(l.x + 84, y); things.addChild(p); o.p = p; } }
    return o;
  });
  drones = LEVEL.drones.map(([x, y]) => makeDrone(x, y, 2)); boss = null; rings = []; people = []; shots = []; bits = []; trail = []; beam = null; said = {}; look = 'give'; document.body.className = ''; Sound.mood('');
  P.box = new PIXI.Container(); P.img = new PIXI.Sprite(); P.glow = new PIXI.Sprite(); P.glow.blendMode = 'add'; P.box.addChild(P.img, P.glow); P.aura = new PIXI.Sprite(TEX.glow); P.aura.anchor.set(.5); P.aura.blendMode = 'add'; P.aura.scale.set(3); W.hero.addChild(P.aura, W.ribbon = G(), P.box);
  W.beam = G(); W.warn = G(); W.fx.addChild(W.beam, W.warn);
  Object.assign(P, { x: 60, y: 0, vx: 0, vy: 0, dir: 1, air: 0, ground: roofs[0], rail: null, light: 60, coyote: 0, buffer: 0, cool: 0, move: 'idle', t: 0, sq: 0, drain: null, hurt: 0, safe: 0, land: 0, back: { x: 60, y: 0 } });
  Object.assign(stats, { taken: 0, left: lamps.length, downed: 0, falls: 0, lantern: false, start: 0 }); cam.x = P.x + 90; cam.y = -60; zoomTo = 0; stop = trauma = 0;
}

function makeDrone(x, y, hp, big) {
  const c = new PIXI.Container(), s = big ? 2.5 : 1, g = G().poly([-46, -8, -20, -27, 22, -27, 48, -6, 26, 19, -26, 19]).fill(0x2a2350).stroke({ width: 6 / s ** .5, color: INK, join: 'round' }).poly([-46, -8, -84, -24, -58, 6]).fill(0x443a7c).stroke({ width: 5 / s ** .5, color: INK, join: 'round' }).poly([48, -6, 86, -24, 60, 8]).fill(0x443a7c).stroke({ width: 5 / s ** .5, color: INK, join: 'round' }).poly([-20, -23, 22, -23, 40, -8, -34, -10]).fill({ color: RIM, alpha: .55 });
  const halo = new PIXI.Sprite(TEX.glow); halo.anchor.set(.5); halo.tint = 0xff2a4a; halo.blendMode = 'add'; halo.scale.set(1.5); const eye = G().circle(0, 0, 11).fill(0xff2a4a).circle(0, 0, 5).fill(0xffe0e0); c.addChild(halo, g, eye); c.scale.set(s); c.position.set(x, y); W.things.addChild(c);
  return { x, y, hx: x, hy: y, hp, max: hp, c, eye, halo, big, t: Math.random() * 6, aim: 0, wait: 1.2 + Math.random(), kick: 0 };
}

// ---------------------------------------------------------------- feedback
const shake = n => { trauma = Math.min(1, trauma + (calm ? 0 : n)); };
function bit(x, y, vx, vy, life, size, tint, g = 0) { if (bits.length > 260) return; const s = new PIXI.Sprite(TEX.glow); s.anchor.set(.5); s.tint = tint; s.blendMode = 'add'; s.position.set(x, y); W.fx.addChild(s); bits.push({ s, x, y, vx, vy, life, max: life, size, g }); }
const burst = (x, y, n, v, tint, g = 500) => { for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, q = v * (.3 + Math.random()); bit(x, y, Math.cos(a) * q, Math.sin(a) * q, .3 + Math.random() * .5, .1 + Math.random() * .16, tint, g); } };
const GOLD = () => look === 'keep' ? 0xb46bff : 0xffb04a, HOT = () => look === 'keep' ? 0xe9c8ff : 0xffe08a;
function say(t, s = 3.2) { $('say').textContent = t; $('say').classList.add('on'); sayT = s; }
const once = (k, t, s) => { if (!said[k]) { said[k] = 1; say(t, s); } };
function talk(x, y, text) {
  if (bubble && !bubble.destroyed) bubble.destroy({ children: true }); const c = bubble = new PIXI.Container(), t = new PIXI.Text({ text, style: { fontFamily: 'Body', fontSize: 25, fill: INK }, resolution: 2 }); t.position.set(-t.width / 2, -t.height - 12);
  c.addChild(G().roundRect(-t.width / 2 - 16, -t.height - 22, t.width + 32, t.height + 20, 9).fill(0xfff4e0).stroke({ width: 5, color: INK }).poly([-9, -4, 11, -4, -4, 14]).fill(0xfff4e0).stroke({ width: 4, color: INK, join: 'round' }), t); c.position.set(x, y); c.life = 3; W.talk.addChild(c);
}

// A ring that runs outward from anything heavy.
function ring(x, y, size, tint) { const s = G(); s.blendMode = 'add'; s.position.set(x, y); W.fx.addChild(s); rings.push({ s, t: 0, size, tint }); }
// People come out of the lit doors, one after another.
function crowd(x) { ['pair', 'old', 'child', 'pair', 'child'].forEach((k, i) => { const p = makePerson(k); p.alpha = 0; p.position.set(x + 50 + i * 88, 130); p.wait = .7 + i * .32; W.things.addChild(p); people.push(p); }); }

// ---------------------------------------------------------------- the hero
function step(dt) {
  const play = state === 'play', go = play && !P.drain && P.hurt <= 0 ? (held.R ? 1 : 0) - (held.L ? 1 : 0) : 0; if (go) P.dir = go;
  P.buffer = hit.J ? .13 : P.buffer - dt; P.coyote = P.ground ? .1 : P.coyote - dt; P.cool -= dt; P.hurt -= dt; P.safe -= dt; P.land -= dt;
  P.glide = false;
  if (P.rail) {
    const r = P.rail; P.vx = mix(P.vx, 640, ease(5, dt)); P.x += P.vx * dt; P.y = r.y1 + (P.x - r.x1) * r.s; P.dir = 1; if (Math.random() < .7) bit(P.x - 14, P.y, -260 - Math.random() * 240, -60 - Math.random() * 200, .3 + Math.random() * .3, .09, Math.random() < .5 ? 0x5fe0ff : HOT(), 900);
    if (play && P.buffer > 0) { P.rail = null; jump(860); } else if (P.x > r.x2) { P.rail = null; P.vy = -260; }
  } else {
    P.vx = mix(P.vx, go * (P.air ? 465 : 430), ease(P.ground ? 30 : 5.5, dt));
    if (P.hurt > 0) P.vx = mix(P.vx, 0, ease(3, dt));
    if (play && !P.drain && P.buffer > 0 && P.coyote > 0) jump(820);
    P.glide = play && held.J && P.vy > 40 && !P.ground && P.air > .18;
    P.vy += (P.vy < 0 && !held.J ? 3600 : 2100) * dt; if (P.glide) { if (P.air > .9) said.glide = 1; P.vy = Math.min(P.vy, mix(P.vy, 125, ease(14, dt))); P.vx = mix(P.vx, (go || P.dir) * 520, ease(3, dt)); if (Math.random() < .4) bit(P.hx, P.hy, -P.dir * 60, 90, .5, .13, GOLD()); }
    P.vy = Math.min(P.vy, 1300); const old = P.y; P.x += P.vx * dt; P.y += P.vy * dt;
    const was = P.ground; P.ground = null;
    if (P.vy >= 0) for (const r of roofs) if (P.x > r.x - 18 && P.x < r.x + r.w + 18 && old <= r.y + 2 && P.y >= r.y) { P.y = r.y; if (!was) landed(P.vy); P.vy = 0; P.ground = r; P.air = 0; if (P.x > r.x + 50 && P.x < r.x + r.w - 50) P.back = { x: P.x, y: r.y }; }
    if (!P.ground) for (const r of roofs) { if (P.y > r.y + 30 && P.y < r.y + 1100) { if (P.x + 26 > r.x && P.x < r.x + 60) { P.x = r.x - 26; P.vx = 0; } else if (P.x - 26 < r.x + r.w && P.x > r.x + r.w - 60) { P.x = r.x + r.w + 26; P.vx = 0; } } }
    if (P.vy > 0 && !P.ground) for (const r of rails) if (P.x > r.x1 && P.x < r.x2 - 30) { const y = r.y1 + (P.x - r.x1) * r.s; if (old <= y + 12 && P.y >= y - 4) { P.rail = r; P.vy = 0; P.air = 0; P.y = y; Sound.play('hit'); burst(P.x, y, 14, 260, 0x5fe0ff); shake(.15); break; } }
    if (!P.ground && !P.rail) P.air += dt;
  }
  P.x = clamp(P.x, -300, 9480); if (boss && boss.hp > 0) P.x = clamp(P.x, 7880, 9460);
  if (P.y > 900) { stats.falls++; Sound.play('hurt'); $('fade').style.opacity = 1; setTimeout(() => $('fade').style.opacity = 0, 200); P.x = P.back.x; P.y = P.back.y - 4; P.vx = P.vy = 0; P.light = Math.max(12, P.light - 8); cam.x = P.x; cam.y = P.y - 60; trail = []; }
  P.light = Math.min(100, P.light + (P.light < 22 ? 9 * dt : 0));
  const near = P.ground && lamps.find(l => l.want && Math.abs(l.x + (l.wanderer ? 0 : 40) - P.x) < 120); P.near = near;
  if (play && near && hit.D && !P.drain) { P.drain = near; P.dt = 0; P.dir = near.x + (near.wanderer ? 0 : 50) >= P.x ? 1 : -1; Sound.play('drain'); said.lamp = 1; }
  if (P.drain) {
    P.dt += dt; P.vx *= .8; const l = P.drain, sx = l.x + (l.wanderer ? 23 : 62), sy = l.y - (l.wanderer ? 116 : 208);
    if (Math.random() < .75) { const q = .34; bit(sx + (Math.random() - .5) * 24, sy, (P.hx - sx) / q + (Math.random() - .5) * 90, (P.hy - sy) / q, q, .2, HOT()); } l.full = 1 - P.dt / .8; P.light = Math.min(100, P.light + 48 * dt / .8);
    if (P.dt > .8) { l.full = l.want = 0; l.roof.want = Math.max(.0, lamps.some(o => o.roof === l.roof && o.want) ? .5 : 0); P.drain = null; stats.taken++; if (l.wanderer) stats.lantern = true; Sound.play('dark'); shake(.35); burst(P.hx, P.hy, 22, 320, HOT()); if (l.line) talk(l.x + (l.wanderer ? 0 : 84), l.y - (l.wanderer ? 178 : 158), l.line); }
  }
  if (play && hit.B && P.cool <= 0 && !P.drain) blast();
}
function jump(v) { P.vy = -v; P.ground = null; P.coyote = P.buffer = 0; P.air = .001; P.sq = -.16; Sound.play('jump'); burst(P.x, P.y, 6, 130, GOLD()); }
function landed(v) { P.sq = clamp(v / 4200, .05, .2); Sound.play('land'); if (v > 900) { P.land = .22; shake(.38); ring(P.x, P.y, 150, GOLD()); } for (let i = 0; i < 6; i++) bit(P.x, P.y - 4, (i % 2 ? 1 : -1) * (80 + Math.random() * 150), -30 - Math.random() * 40, .35, .13, 0x8a7ac0); }
function blast() {
  if (P.light < 9) { P.cool = .3; Sound.play('empty'); once('empty' + (time / 9 | 0), 'Too dark. Take some light.', 1.8); return; }
  said.drone = 1; const force = look === 'keep' ? 2 : 1; P.light -= 9; P.cool = .3; P.shot = .24; P.move = ''; let aim = null, best = 900;
  for (const d of drones) { const dx = d.x - P.x, dy = d.y - (P.y - 95); if (d.hp > 0 && Math.hypot(dx, dy) < best && (dx * P.dir > -40)) { best = Math.hypot(dx, dy); aim = d; } }
  if (aim) P.dir = aim.x >= P.x ? 1 : -1; pose(0); const x = aim ? aim.x : P.hx + P.dir * 760, y = aim ? aim.y : P.hy - 20; beam = { x, y, life: .2, seed: Math.random() * 99 }; Sound.play('blast'); shake(.2); P.vx -= P.dir * 90; burst(P.hx, P.hy, 8, 300, HOT());
  if (aim) wound(aim, force);
}
function wound(d, n) {
  d.hp -= n; d.kick = 1; d.vx = P.dir * 260; burst(d.x, d.y, 10, 380, HOT()); Sound.play('hit'); stop = .045;
  if (d.big && d.hp > 0 && d.hp % 3 === 0) { P.light = Math.min(100, P.light + 26); burst(d.x, d.y, 24, 420, 0xffe08a); }
  if (d.hp <= 0) { stats.downed++; Sound.play('boom'); shake(d.big ? 1 : .55); stop = d.big ? .15 : .08; layers.white.alpha = calm ? 0 : d.big ? .55 : .16; burst(d.x, d.y, d.big ? 90 : 34, d.big ? 800 : 520, 0xff6a5a); burst(d.x, d.y, 20, 300, HOT()); ring(d.x, d.y, d.big ? 900 : 260, 0xff8a6a); if (d.big) ring(d.x, d.y, 560, 0xffe08a); d.c.destroy({ children: true }); drones = drones.filter(o => o !== d); P.light = Math.min(100, P.light + 16); if (d.big) setTimeout(choose, 1500); }
}
function pose(dt) {
  let m = 'idle', f, set = MOVES[look].moves; P.t += dt; P.shot = (P.shot || 0) - dt;
  if (P.hurt > 0) m = 'hurt'; else if (P.shot > 0) m = 'blast'; else if (P.drain || state === 'pick') m = 'drain'; else if (P.rail) m = 'grind'; else if (!P.ground) m = P.glide ? 'glide' : P.vy < 0 ? 'jump' : 'fall'; else if (P.land > 0 && Math.abs(P.vx) < 200) m = 'land'; else if (Math.abs(P.vx) > 60) m = 'run';
  if (m !== P.move) { P.move = m; P.t = 0; } const list = set[m], rate = m === 'run' ? 19 * Math.abs(P.vx) / 430 : m === 'idle' ? 6 : 9, i = Math.floor(P.t * rate) % list.length; f = list[i];
  if (m === 'run' && i !== P.last && i % 6 === 4) Sound.play('step'); P.last = i;
  const S = MOVES[look].size, foot = MOVES[look].foot; P.img.texture = f.t; P.glow.texture = f.l; P.img.scale.set(K); P.img.position.set((f.ox - S / 2) * K, (f.oy - foot) * K); P.glow.scale.set(S / 128 * K); P.glow.position.set(-S / 2 * K, -foot * K); P.glow.alpha = .22 + P.light / 100 * .5;
  P.sq = mix(P.sq, 0, ease(12, dt)); P.box.scale.set(P.dir * (1 + P.sq), 1 - P.sq); P.box.rotation = P.rail ? Math.atan(P.rail.s) : 0; P.box.position.set(P.x, P.y + 4); P.box.alpha = P.safe > 0 && P.hurt <= 0 ? .6 + .3 * Math.sin(time * 30) : 1;
  P.hx = P.x + P.dir * f.hand[0] * K; P.hy = P.y + f.hand[1] * K; P.aura.position.set(P.hx, P.hy); P.aura.tint = GOLD(); P.aura.alpha = .12 + P.light / 100 * .42;
}
function hurt(x) { if (P.safe > 0 || state !== 'play') return; P.safe = 1.3; P.hurt = .3; P.drain = null; P.rail = null; P.vx = x < P.x ? 330 : -330; P.vy = -330; P.light = Math.max(0, P.light - 16); Sound.play('hurt'); shake(.5); stop = .06; burst(P.x, P.y - 80, 16, 340, 0xff2a4a); }

// ---------------------------------------------------------------- Wardens
function wardens(dt) {
  let close = 0; W.warn.clear();
  for (const d of drones) {
    d.t += dt; const dx = P.x - d.x, dy = P.y - 85 - d.y, far = Math.hypot(dx, dy), awake = far < (d.big ? 1500 : 640) && state === 'play'; if (awake) close = 1;
    d.vx = mix(d.vx || 0, 0, ease(5, dt)); d.kick = mix(d.kick, 0, ease(9, dt)); const tx = d.big ? 8650 + Math.sin(d.t * .7) * 480 : d.hx + Math.sin(d.t * .9) * 60, ty = d.hy + Math.sin(d.t * 1.7) * 16; d.x += (tx - d.x) * ease(1.6, dt) + d.vx * dt; d.y += (ty - d.y) * ease(2, dt);
    if (awake) { d.wait -= dt; const warn = d.big ? .9 : .6; if (d.wait < warn && !d.aim) { if (!d.big && drones.some(o => o !== d && o.aim)) d.wait = warn + .3; else { d.aim = 1; d.lock = null; Sound.play('aim'); } } if (d.aim && d.wait < warn * .5 && d.lock === null) d.lock = Math.atan2(dy, dx);   // one attacker at a time; half the warning follows you, then the aim is fixed
      if (d.wait <= 0) { d.aim = 0; d.wait = d.big ? 1.6 : 2.1 + Math.random() * .8; const a = d.lock ?? Math.atan2(dy, dx); for (const o of d.big ? [-.28, 0, .28] : [0]) { const s = new PIXI.Sprite(TEX.glow); s.anchor.set(.5); s.tint = 0xff2a4a; s.blendMode = 'add'; s.scale.set(.75, .3); s.rotation = a + o; const k = G().ellipse(0, 0, 15, 5).fill(0xffd0d0); k.rotation = a + o; W.fx.addChild(s, k); shots.push({ s, k, x: d.x, y: d.y, vx: Math.cos(a + o) * 380, vy: Math.sin(a + o) * 380, life: 2.6 }); } } } else d.aim = 0;
    d.c.position.set(d.x, d.y); d.c.rotation = d.kick * .3 + clamp((tx - d.x) / 900, -.15, .15); const q = (d.big ? 2.5 : 1) * (1 + d.kick * .18); d.c.scale.set(q); d.eye.position.set(clamp(dx / 22, -20, 20), -4 + clamp(dy / 40, -5, 8)); d.halo.position.copyFrom(d.eye.position); d.halo.scale.set(d.aim ? 2.6 : 1.3); d.eye.scale.set(d.aim ? 1.35 : 1);
  }
  shots = shots.filter(b => { b.x += b.vx * dt; b.y += b.vy * dt; b.life -= dt; b.s.position.set(b.x, b.y); b.k.position.set(b.x, b.y); const near = Math.abs(b.x - P.x) < 28 && b.y < P.y - 8 && b.y > P.y - 148; if (near) hurt(b.x); if (near || b.life < 0) { b.s.destroy(); b.k.destroy(); return false; } return true; });
  for (const d of drones) if (d.aim) { const warn = d.big ? .9 : .6, k = clamp(1 - d.wait / warn, 0, 1), a = d.lock ?? Math.atan2(P.y - 85 - d.y, P.x - d.x), len = d.big ? 1000 : 700;
    for (const o of d.big ? [-.28, 0, .28] : [0]) { const c = Math.cos(a + o), s = Math.sin(a + o); W.warn.moveTo(d.x + c * 50, d.y + s * 50).lineTo(d.x + c * len, d.y + s * len).stroke({ width: 3, color: 0xff2a4a, alpha: .3 }).moveTo(d.x + c * 50, d.y + s * 50).lineTo(d.x + c * (50 + (len - 50) * k), d.y + s * (50 + (len - 50) * k)).stroke({ width: d.lock === null ? 4 : 8, color: 0xff5a6a, alpha: .85 }); } }   // the line fills exactly as the shot leaves
  Sound.heat(close);
}

// ---------------------------------------------------------------- the choice
function choose() { state = 'pick'; for (const k in held) held[k] = 0; for (const b of shots) { b.s.destroy(); b.k.destroy(); } shots = []; P.dir = 1; P.light = 100; $('pick').hidden = false; $('pad').hidden = $('hud').hidden = true; $('say').classList.remove('on'); $('pick').querySelector('button').focus({ preventScroll: true }); }
function decide(c) {
  if (state !== 'pick') return; $('pick').hidden = true; state = 'after'; stats.choice = c; layers.white.alpha = calm ? .15 : .7; shake(.8);
  if (c === 'keep') { look = 'keep'; document.body.className = 'keep'; Sound.mood('keep'); Sound.play('keep'); roofs.forEach(r => r.want = 0); lamps.forEach(l => l.want = 0); burst(P.hx, P.hy, 90, 700, 0xb46bff); }
  else { Sound.mood('give'); Sound.play('give'); places[c].want = 1; crowd(places[c].c.x); P.light = 0; const t = places[c].c; for (let i = 0; i < 70; i++) { const q = .5 + Math.random() * .7; bit(P.hx, P.hy, (t.x + Math.random() * 480 - P.hx) / q, (t.y - 60 - Math.random() * 380 - P.hy) / q, q, .3, 0xffd75e); } }
  setTimeout(finish, 3400);
}
function finish() {
  state = 'end'; const s = stats, c = s.choice, li = t => { const e = document.createElement('li'); e.textContent = t; $('el').append(e); }; $('el').textContent = '';
  $('et').textContent = { hospital: 'The hospital lights come on.', homes: 'Forty kitchens light up.', keep: 'The city goes quiet.' }[c];
  $('ep').textContent = { hospital: 'Somebody finishes an operation. On the dark street, they are still waiting for you.', homes: 'Children wave from the windows. The hospital counts its candles.', keep: 'You have never been this strong. Nobody comes to the window.' }[c];
  li(s.taken ? `You took ${s.taken} of ${lamps.length} lights to get here.` : 'You got here without taking a single light.');
  li(s.lantern ? 'You accepted the small traveller’s only lantern.' : 'You left the small traveller their lantern.'); li(`You brought down ${s.downed} Warden${s.downed === 1 ? '' : 's'}.`); $('end').hidden = false; $('again').focus({ preventScroll: true });
}

// ---------------------------------------------------------------- every frame
function frame(dt) {
  time += dt; let g = dt; if (stop > 0) { stop -= dt; g = 0; }
  acc += g; while (acc >= 1 / 120) { if (state !== 'intro' && state !== 'load') step(1 / 120); for (const k in hit) delete hit[k]; acc -= 1 / 120; }
  if (g) { pose(g); wardens(g); } if (state === 'play') guide();
  for (const l of lamps) { l.full = l === P.drain ? l.full : mix(l.full, l.want, ease(5, dt)); l.lit.alpha = l.full * (.93 + .07 * Math.sin(time * 9 + l.x)); if (l.p) l.p.tint = l.want ? 0xffffff : 0x7a78a8; }
  for (const r of roofs) { r.power = mix(r.power, r.want, ease(2.6, dt)); const fl = Math.abs(r.power - r.want) > .06 ? (Math.random() < .5 ? .35 : 1) : 1; r.lights.alpha = r.power * (calm ? 1 : fl); r.neon.alpha = r.lights.alpha; if (r.neon.spill) r.neon.spill.alpha = r.lights.alpha * .9; }
  for (const k in places) { const p = places[k]; p.v = mix(p.v || 0, p.want || 0, ease(1.6, dt)); p.l.alpha = p.v; p.halo.alpha = p.v * .5; }
  bits = bits.filter(b => { b.life -= g; b.vy += b.g * g; b.x += b.vx * g; b.y += b.vy * g; const k = b.life / b.max; b.s.position.set(b.x, b.y); b.s.scale.set(b.size * (.4 + k)); b.s.alpha = Math.min(1, k * 1.7); if (b.life <= 0) { b.s.destroy(); return false; } return true; });
  if (!calm && bits.length < 60 && Math.random() < .12) bit(cam.x + (Math.random() - .5) * 1400, cam.y + 300, 20 + Math.random() * 30, -30 - Math.random() * 50, 4, .05, 0xffc890);
  if (bubble && !bubble.destroyed) { bubble.life -= dt; bubble.alpha = clamp(bubble.life * 3, 0, 1); if (bubble.life < 0) { bubble.destroy({ children: true }); bubble = null; } }
  rings = rings.filter(r => { r.t += g / .5; const k = 1 - (1 - r.t) ** 3; r.s.clear(); if (r.t >= 1) { r.s.destroy(); return false; } r.s.ellipse(0, 0, r.size * k, r.size * k * (r.size === 150 ? .22 : 1)).stroke({ width: 26 * (1 - r.t) + 1, color: r.tint, alpha: 1 - r.t }); return true; });
  for (const p of people) if ((p.wait -= dt) < 0) { p.alpha = Math.min(1, p.alpha + dt * 2.5); p.y = 130 - (calm ? 0 : Math.abs(Math.sin(time * 5 + p.x)) * 7); }
  slow = mix(slow, dt, .02); if (state === 'play' && slow > .03 && app.renderer.resolution > 1 && time > 6) { app.renderer.resolution = 1; app.renderer.resize(innerWidth, innerHeight); }      // a tired phone gets fewer pixels, not fewer frames
  ribbon(g); zap(g); layers.white.alpha = mix(layers.white.alpha, 0, ease(9, dt)); if (sayT > 0 && (sayT -= dt) <= 0) $('say').classList.remove('on');
  const w = app.screen.width, h = app.screen.height, tall = h > w, end = state === 'pick' || state === 'after' || state === 'end', base = tall ? w / 540 : h / 640, z = end ? Math.min(w / 1420, h / 900) : boss && boss.hp > 0 ? base * .8 : base; zoom = zoomTo ? mix(zoom, z, ease(2.4, dt)) : z; zoomTo = 1;
  const tx = end ? 8700 : P.x + P.dir * (tall ? 70 : 150) + P.vx * .12, ty = end ? -30 : P.y - (tall ? 40 : 105); cam.x = mix(cam.x, tx, ease(P.rail ? 7 : 4.2, dt)); cam.y = mix(cam.y, ty, ease(P.ground || P.rail ? 5 : 2.6, dt)); if (P.y - cam.y > 260) cam.y = P.y - 260;
  trauma = Math.max(0, trauma - 1.5 * dt); const q = trauma * trauma, sx = 14 * q * Math.sin(time * 51), sy = 10 * q * Math.sin(time * 69), my = tall ? .52 : .56;
  W.scale.set(zoom); W.rotation = .01 * q * Math.sin(time * 33); W.position.set(w / 2 - cam.x * zoom + sx, h * my - cam.y * zoom + sy);
  layers.back.width = w; layers.back.height = h; layers.sun.scale.set(Math.max(w, h) / 1050); layers.sun.position.set(w * .7 - cam.x * .008, h * (tall ? .33 : .42) - cam.y * .03);
  layers.tiles.forEach((t, i) => { const s = Math.max(.62, h / 900) * (.8 + i * .14); t.tileScale.set(s); t.width = w; t.height = t.H * s; t.tilePosition.x = -cam.x * t.speed; t.position.set(0, h * (tall ? .74 : .92) - t.H * s + i * h * .055 - cam.y * t.speed * .5); });
  if (!layers.floor) { layers.floor = new PIXI.Sprite(PIXI.Texture.WHITE); layers.floor.tint = 0x5a3a80; layers.far.addChild(layers.floor); } const last = layers.tiles[2]; layers.floor.position.set(0, last.y + last.height - 9); layers.floor.width = w; layers.floor.height = h;
  layers.vig.width = layers.white.width = w; layers.vig.height = layers.white.height = h;
  $('fill').style.transform = `scaleX(${P.light / 100})`; $('hud').classList.toggle('low', P.light < ($('hud').classList.contains('low') ? 26 : 18)); $('bar').setAttribute('aria-valuenow', Math.round(P.light)); $('D').hidden = !(P.near && state === 'play' && !P.drain);
}
function ribbon(dt) {
  if (dt) { trail.unshift({ x: P.hx, y: P.hy }); if (trail.length > 20) trail.pop(); } const g = W.ribbon; g.clear(); if (trail.length < 3) return; const v = Math.min(1, Math.hypot(P.vx, P.vy) / 430);
  for (const [w, c, a] of [[17, GOLD(), .32], [6, HOT(), .8]]) for (let i = 1; i < trail.length; i++) { const k = 1 - i / trail.length; if (Math.hypot(trail[i].x - trail[i - 1].x, trail[i].y - trail[i - 1].y) < 160) g.moveTo(trail[i - 1].x, trail[i - 1].y).lineTo(trail[i].x, trail[i].y).stroke({ width: w * k, color: c, alpha: a * k * v * (.3 + P.light / 140), cap: 'round' }); }
}
function zap(dt) {
  const g = W.beam; g.clear(); if (!beam) return; beam.life -= dt; if (beam.life <= 0) { beam = null; return; } const k = beam.life / .2, dx = beam.x - P.hx, dy = beam.y - P.hy, L = Math.hypot(dx, dy) || 1, n = Math.max(4, L / 34 | 0), nx = -dy / L, ny = dx / L;
  const line = (w, c, j, a) => { g.moveTo(P.hx, P.hy); for (let i = 1; i <= n; i++) { const o = i === n ? 0 : (Math.random() - .5) * j; g.lineTo(P.hx + dx * i / n + nx * o, P.hy + dy * i / n + ny * o); } g.stroke({ width: w, color: c, alpha: a, cap: 'round', join: 'round' }); };
  line(40 * k, GOLD(), 8, .45); line(20 * k, GOLD(), 14, .9); line(9 * k, 0xffffff, 8, 1); for (let i = 0; i < 3; i++) line(3, HOT(), 78, .9 * k);
}
function guide() {
  if (P.x < 500) once('go', touch ? 'Run right.' : 'Run right. You have a city to cross.'); if (P.x > 500 && P.x < 800) once('lamp', touch ? 'Lamps are fuel. TAKE LIGHT, or don’t.' : 'Lamps are fuel. Press E to take one, or don’t.', 4);
  if (P.x > 1500 && P.x < 1760) once('rail', 'Jump onto the cable.'); if (P.x > 2620) once('drone', touch ? 'Wardens. BLAST them.' : 'Wardens. Press J to blast.', 3); if (P.x > 3720) once('glide', 'Long drop. Hold jump to glide.', 4); if (P.x > 5520) once('small', 'Someone small is up here.', 2.6);
  if (P.x > 8120 && !boss) { boss = makeDrone(8900, -420, 9, true); boss.hy = -190; drones.push(boss); say('The Head Warden', 2.6); Sound.play('boom'); shake(.5); }
}

// ---------------------------------------------------------------- hands on
const press = k => { if (!held[k]) hit[k] = 1; held[k] = 1; }, lift = k => { held[k] = 0; };
addEventListener('keydown', e => { const k = KEY[e.code]; if (state === 'play' && k) { e.preventDefault(); if (!e.repeat) press(k); } }); addEventListener('keyup', e => { const k = KEY[e.code]; if (k) lift(k); }); addEventListener('blur', () => { for (const k in held) held[k] = 0; });
for (const k of ['L', 'R', 'J', 'B', 'D']) { const b = $(k); b.addEventListener('pointerdown', e => { e.preventDefault(); b.setPointerCapture(e.pointerId); b.classList.add('on'); press(k); }); for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(n, () => { b.classList.remove('on'); lift(k); }); }
addEventListener('contextmenu', e => e.preventDefault());
function begin() { Sound.start(); $('intro').hidden = $('end').hidden = true; $('hud').hidden = $('mute').hidden = $('pad').hidden = false; document.activeElement.blur(); state = 'play'; }
$('go').onclick = begin; $('again').onclick = () => { reset(); begin(); }; $('mute').onclick = e => { e.currentTarget.textContent = Sound.toggle() ? 'Sound on' : 'Sound off'; e.currentTarget.blur(); };
$('pick').onclick = e => { const b = e.target.closest('[data-c]'); if (b) decide(b.dataset.c); };
window.vesper = { get now() { return { state, x: Math.round(P.x), y: Math.round(P.y), light: Math.round(P.light), move: P.move, rail: !!P.rail, near: !!P.near, foes: drones.map(d => [Math.round(d.x), Math.round(d.y), d.hp]), boss: boss && boss.hp, sound: Sound.state(), look, ...stats }; } };
boot().catch(e => { $('go').textContent = 'COULD NOT LOAD'; $('keys').textContent = e.message; console.error(e); });
