// Story told as a comic page: each panel is a live shot of the real city, drawn twelve times a second, that freezes when the next one opens.
// Shot choices follow the storyboarding rules in creative-skills by Ishaan Kalra (MIT): one camera idea, one beat and one purpose for every panel.
import * as THREE from 'three';
import { U } from './look.js';
const $ = id => document.getElementById(id), V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

export function makeComic({ gl, cam, W, P, job, ray, draw, pace = 1 }) {
  let words = {};
  const eye = V(), look = V(), side = V(); let page = null, shots = [], at = -1, t = 0, wait = 0, since = 0, after = null;
  // ---- the shots. k runs from 0 to 1 while a panel is alive
  const face = (dist, low, turn = 0, up = 1.53) => k => { side.copy(P.lead).applyAxisAngle(V(0, 1, 0), turn); eye.copy(P.p).addScaledVector(side, dist - k * .10); eye.y += low; look.copy(P.p); look.y += up; return 34; };
  let spot = null; const scout = () => {                                // try the sky around the block and keep the place that sees most of its walls
    const marks = job.street.flatMap(g => g.parts.flatMap(b => [[b.x0, b.z], [b.x1, b.z], [b.x, b.z0], [b.x, b.z1]].map(([x, z]) => V(x, b.y0 + (b.y1 - b.y0) * .65, z)))), l = job.middle, d = V(); let best = -1;
    for (const h of [62, 80, 100]) for (let i = 0; i < 20; i++) { const a = i * Math.PI / 10, p = V(l.x + Math.sin(a) * 88, h, l.z + Math.cos(a) * 88); let n = 0; for (const m of marks) { d.subVectors(m, p); const r = d.length(); if (ray(p, d.divideScalar(r), r) >= r - 1.2) n++; } n -= h * .03; if (n > best) { best = n; spot = p; } } };
  const street = k => { if (!spot) scout(); const l = job.middle; eye.copy(spot).lerp(l, k * .08); look.set(l.x, 20, l.z); return 38; };
  const drone = (i, dist, low, up = -.5, off = .22) => k => { const f = i === 9 ? job.foes.find(f => f.boss) : job.foes[i], n = side.copy(f.face).setY(0).normalize(); eye.copy(f.p).addScaledVector(n, dist - k * dist * .16); eye.y += low; eye.x += n.z * dist * off; eye.z -= n.x * dist * off; look.copy(f.p); look.y += up; return 38; };
  const lamp = k => { eye.copy(job.lamp).add(V(6.5 - k, 5.2, 8.5 - k)); look.copy(job.lamp).y += 7.6; return 40; };
  const from = V(), rise = k => { from.subVectors(job.ship.c, P.p).setY(0).normalize(); side.set(from.z, 0, -from.x); eye.copy(P.p).addScaledVector(from, -3.4).addScaledVector(side, 1.5 - k * .5); eye.y += .55; look.copy(P.p).lerp(job.ship.c, .06); look.y += 1.9; return 62; };
  const ship = (x, y, z, up = 6, fov = 48) => k => { eye.copy(job.ship.c).add(side.set(x - k * x * .12, y, z - k * z * .12)); look.copy(job.ship.c).y += up; return fov; };
  const umbra = (dist, low, turn, up, fov = 36) => k => { const r = job.rival; side.copy(r.face).applyAxisAngle(V(0, 1, 0), turn); eye.copy(r.p).addScaledVector(side, dist - k * dist * .10); eye.y += low; look.copy(r.p); look.y += up; return fov; };
  const mark = k => { const t = W.tower, h = Math.max(...t.parts.map(b => b.y1)); eye.set(t.x - 96 + k * 16, h * .72 + 14, t.z + 118 - k * 10); look.set(t.x, h * .52, t.z); return 52; };
  const pages = () => ({
    next: [[mark, `${job.place.name}.`, 2.8], [street, words.line, 3.2], [face(1.5, 1.35, -.2), `${job.place.street} was dark too.`, 2.1]],
    back: [[mark, `${job.place.name}, again.`, 2.2], [street, words.line, 2.8]],
    ship: [[rise, 'Then the sky moved.', 2.3], [ship(-74, 14, -62), 'The Lamplighter. It puts out whole streets.', 3.2]],
    umbra: [[umbra(7.5, .5, .55, 1.5, 40), job.city.umbra ? 'He was back.' : 'Somebody else was out tonight.', 2.4], [umbra(1.9, 1.5, -.16, 1.72), job.city.umbra ? 'Umbra.' : 'Umbra. He keeps every light he takes.', 2.6], [face(1.35, 1.42, .14), job.city.owed ? 'Vesper wanted the others back too.' : 'Vesper had not known there were two of them.', 2.4]],
    down: [[ship(-86, 10, -70, 4, 56), 'So he put it out.', 3.6]],
    open: [[drone(1, 7, -.8), 'Meridian Power put the light in cages.', 2.2], [face(1.35, 1.42, -.12), 'Vesper would like it back.', 2.2]],
    star: [[k => { side.copy(U.uSun.value).setY(0).normalize(); eye.copy(P.p).addScaledVector(side, -4.4 + k * .7); eye.x += side.z * 1.7; eye.z -= side.x * 1.7; eye.y += .75; look.copy(P.p).addScaledVector(side, 9); look.y += 2.1; return 54; }, words.star, 4.2]],
    boss: [[drone(9, 13, 2.2, -.4, .06), 'Meridian noticed.', 1.7], [drone(9, 21, -9, -1), 'They sent the Collector.', 2.3]],
    give: [[lamp, 'One by one,', 2.2], [street, 'the windows remembered.', 4.2], [face(3.1, 1.7, .12, .95), job.owes.count ? (job.owes.count === 1 ? 'The water kept one light for him. He knew which one.' : `${job.owes.count} lights were still in the water. He knew each one.`) : job.place.thanks, 3.4]],
    keep: [[face(1.05, 1.60, .05), 'It was so warm.', 2.6], [street, `${job.place.street} was not.`, 2.9], [face(3.5, 1.7, .2, .9), 'He told himself he would come back.', 3]]
  });
  function next() {
    if (++at >= shots.length) return end(); t = 0; wait = 0; const el = shots[at].el; el.classList.add('on'); const c = el.firstChild, r = Math.min(devicePixelRatio, 1.5); c.width = Math.max(2, el.clientWidth * r); c.height = Math.max(2, el.clientHeight * r); Sound.play('page');
  }
  function end() { if (!page) return; page = null; $('page').hidden = true; $('page').textContent = ''; cam.up.set(0, 1, 0); const f = after; after = null; f && f(); }
  const hurry = () => { if (!page) return; at < shots.length - 1 ? next() : end(); };
  addEventListener('keydown', e => { if (!page) return; e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat && (at > 0 || t > .3)) e.code === 'Escape' ? end() : hurry(); }, true);
  $('page').addEventListener('pointerdown', e => { e.preventDefault(); if (at > 0 || t > .3) hurry(); });
  return {
    turn(w, j) { W = w; job = j; spot = null; }, tell(line) { words.line = line; }, starred(line) { words.star = line; },
    get on() { return !!page; }, get at() { return at; }, skip: end,
    show(name, done) { const old = after; page = name; after = done; at = -1; const el = $('page'); el.className = { umbra: 'open', ship: 'boss', down: 'boss one', star: 'boss one', open: 'boss two', next: 'open', back: 'boss' }[name] || name; el.textContent = ''; shots = pages()[name].map(([shot, words, len], i) => { const d = document.createElement('div'), c = document.createElement('canvas'), p = document.createElement('p'); d.className = 'cell c' + i; p.textContent = words; d.append(c, p); el.append(d); return { shot, len: len * pace, el: d }; }); const h = document.createElement('small'); h.textContent = matchMedia('(pointer: coarse)').matches ? 'Tap to turn' : 'Any key to turn'; el.append(h); el.hidden = false; next(); old && old(); },
    frame(dt) {                                                         // twelve drawings a second, so a page costs less than the game does
      t += dt; wait -= dt; since += dt; const s = shots[at]; if (t > s.len) { next(); if (!page) return; } if (wait > 0) return; wait = 1 / 12; const q = shots[at], fov = q.shot(Math.min(1, t / q.len)); cam.clearViewOffset(); cam.position.copy(eye); cam.up.set(at % 2 ? .10 : -.07, 1, 0).normalize(); cam.lookAt(look);
      const c = q.el.firstChild, a = c.width / c.height; cam.fov = a < cam.aspect ? fov : 2 * Math.atan(Math.tan(fov * Math.PI / 360) * a / cam.aspect) * 180 / Math.PI; if (a < .9) cam.fov *= 1.25; cam.updateProjectionMatrix(); draw(Math.min(.3, since)); since = 0;
      const w = gl.domElement.width, h = gl.domElement.height, sw = Math.min(w, h * a), sh = sw / a; c.getContext('2d').drawImage(gl.domElement, (w - sw) / 2, (h - sh) / 2, sw, sh, 0, 0, c.width, c.height);
    }
  };
}
