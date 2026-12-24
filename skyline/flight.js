// The first ten seconds: full power, in the player's hands. Then the street goes dark, and takes his power with it.
// He flies along a drawn line and the player steers inside a tube around it, so nobody can crash, get lost or miss the view.
import * as THREE from 'three';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = (r, dt) => 1 - Math.exp(-r * dt), UP = V(0, 1, 0);

// x, y, z, room to steer, speed.   Out of the sky, down Ninth Street while it still glows, once around the tower, and back to look at the street
export const LINE = [[78, 176, 372, 10, 62], [78, 128, 300, 10, 84], [78, 50, 214, 6, 92], [78, 17, 140, 4.4, 86], [78, 15, 70, 4.2, 80], [78, 20, 8, 4.2, 78], [70, 58, -40, 5, 76], [38, 98, -84, 6, 74], [0, 126, -98, 6, 72], [-40, 144, -84, 6, 70], [-66, 146, -40, 6, 62], [-66, 134, -2, 6, 48], [-44, 122, 16, 3, 24]];
export const G = { steer: 30, mouse: .055, boost: 34, boostTime: .45, hint: 2.6, dark: .4, hang: 3.1, fall: 1.9, rest: 1.25, gap: .062, near: 13 };

export function makeFlight({ P, C, W, job, cam, Sound, touch, calm, fx, held, hit, stick, end }) {
  const curve = new THREE.CatmullRomCurve3(LINE.map(p => V(...p.slice(0, 3))), false, 'centripetal'), LEN = curve.getLength(), n = LINE.length - 1; curve.arcLengthDivisions = 400; curve.updateArcLengths();
  const at = V(), way = V(), side = V(), up = V(), a = V(), b = V(), from = V(), drop = V(), land = V(W.home.x, W.home.h, W.home.z + 9), sparks = W.loose, along = (u, k) => { const t = curve.getUtoTmapping(clamp(u, 0, 1)) * n, i = Math.min(n - 1, t | 0); return mix(LINE[i][k], LINE[i + 1][k], t - i); };
  const F = { on: true, part: 'fly', u: 0, t: 0, x: 0, y: 0, vx: 0, vy: 0, mx: 0, my: 0, boost: 0, cool: 0, chain: 0, steered: 0, power: 1 }; let next = .07, zap = 0, cue = '';
  const frame = u => { curve.getPointAt(clamp(u, 0, 1), at); curve.getTangentAt(clamp(u, 0, 1), way); side.crossVectors(way, UP).normalize(); up.crossVectors(side, way).normalize(); };
  const tell = (k, words, s) => { if (cue === k) return; cue = k; fx.say(words, s); document.getElementById('say').classList.toggle('low', F.part !== 'fly'); };
  const put = q => { if (next > .86) { q.off = 1e9; q.p.set(0, -500, 0); return; } frame(next); const room = along(next, 3) * .7, i = Math.round(next / G.gap); q.p.copy(at).addScaledVector(side, Math.sin(i * 1.9) * room).addScaledVector(up, Math.cos(i * 1.3) * room * .6); q.p.y += 1; q.off = 0; q.u = next; next += G.gap; };
  for (const q of sparks) put(q);
  frame(0); P.p.copy(at); P.old.copy(at); P.show.copy(at); P.v.copy(way).multiplyScalar(70); P.lead.set(way.x, 0, way.z).normalize(); P.mode = 'air'; P.air = 1; P.kick = 1; P.charge = 1; C.yaw = Math.atan2(-way.x, -way.z); C.pitch = .62; C.idle = 0; C.at.copy(at).y += 1.6; job.veil(true); job.lights();
  Sound.play('boom'); Sound.play('blast'); fx.shake(.8); fx.ring(at, way, 13, [1, .88, .55], .7); fx.word('FWOOOM!', at.clone().addScaledVector(way, 9).addScaledVector(side, -3.4).addScaledVector(up, 1), 1.7, '#ff3f7f', .8);

  function boost() { if (F.cool > 0 || F.part !== 'fly') return; F.cool = .7; F.boost = G.boostTime; P.kick = .9; fx.flip(.45); Sound.play('dash'); fx.shake(.16); fx.ring(P.p, way, 7, [.35, .85, 1], .4); fx.word('FWIP!', a.copy(P.p).addScaledVector(side, 2.2).addScaledVector(up, 1.6).clone(), .8, '#26c9f2', .45); }
  function finish(quick) { if (!F.on) return; F.on = false; for (const q of sparks) { q.off = 1e9; q.p.set(0, -500, 0); } for (const k in hit) hit[k] = 0; P.fly = P.dashT = P.flip = P.charge = 0; P.mode = 'ground'; P.p.copy(land); P.old.copy(land); P.show.copy(land); P.v.set(0, 0, 0); job.veil(false); job.night(); fx.hush(); Sound.dim(false); end(quick); }
  const look = to => { const h = Math.hypot(to.x, to.z); return [Math.atan2(-to.x, -to.z), clamp(-Math.atan2(to.y, h), -1.0, 1.15)]; }, turn = ([yaw, pitch], r, dt) => { C.yaw += ((yaw - C.yaw + Math.PI * 3) % (Math.PI * 2) - Math.PI) * ease(r, dt); C.pitch = mix(C.pitch, pitch, ease(r, dt)); C.idle = 0; };

  F.steer = (dx, dy) => { F.mx += dx * G.mouse; F.my -= dy * G.mouse; }; F.finish = finish;
  F.step = dt => {
    if (!F.on) return; F.t += dt; P.old.copy(P.p); F.cool -= dt; if (hit.J || hit.X || hit.E || hit.Q) boost(); hit.J = hit.X = hit.E = hit.Q = 0;
    if (F.part === 'fly') {
      const room = along(F.u, 3), sx = clamp((held.R ? 1 : 0) - (held.L ? 1 : 0) + stick.x, -1, 1), sy = clamp((held.F ? 1 : 0) - (held.B ? 1 : 0) - stick.y, -1, 1); if (sx || sy || Math.abs(F.mx) + Math.abs(F.my) > .5) F.steered += dt;
      const k = Math.min(1, dt * 14), jx = F.mx * k, jy = F.my * k; F.mx -= jx; F.my -= jy; F.vx = mix(F.vx, sx * G.steer, ease(7, dt)); F.vy = mix(F.vy, sy * G.steer * .8, ease(7, dt)); const ox = F.x; F.x = clamp(F.x + F.vx * dt + jx, -room, room); F.y = clamp(F.y + F.vy * dt + jy, -room * .6, room * .8); if (!sx && !sy && F.steered < .05) { F.x = mix(F.x, 0, ease(1, dt)); }
      F.boost -= dt; const v = along(F.u, 4) * (calm ? .8 : 1) + (F.boost > 0 ? G.boost : 0); F.u += v * dt / LEN; frame(F.u); P.p.copy(at).addScaledVector(side, F.x).addScaledVector(up, F.y); P.v.subVectors(P.p, P.old).divideScalar(dt); if (P.v.length() > 160) P.v.setLength(v); P.dashT = F.boost; P.fly = 1; P.lead.set(way.x, 0, way.z).normalize();
      F.bank = clamp((F.x - ox) / dt / 26, -1, 1); C.bank = mix(C.bank || 0, F.bank * .8, ease(6, dt)); { const k = clamp((F.u - .58) / .1, 0, 1) * (1 - clamp((F.u - .86) / .1, 0, 1)), o = look(a.copy(way).addScaledVector(b.set(W.tower.x - P.p.x, 0, W.tower.z - P.p.z).normalize(), k * .75)); o[1] += .20 + k * .12; turn(o, 5, dt); }   /* behind him and a little above, and round the tower it leans in to see it */
      for (const q of sparks) if (q.off <= 0) { if (q.p.distanceToSquared(b.copy(P.p).setY(P.p.y + 1)) < G.near) { fx.ring(q.p, way, 4.5, [1, .68, .28], .4); fx.burst(q.p, 16, 9, [1, .68, .28], .5); Sound.note(++F.chain); P.kick = Math.max(P.kick, .4); put(q); } else if (q.u < F.u - .02) put(q); }
      if (F.u >= 1) { F.part = 'hang'; F.t = 0; document.body.classList.add('spent'); job.dusk(G.dark); Sound.dim(true); from.copy(P.p); drop.copy(P.v).setLength(20); F.sun = V(job.middle.x, 34, job.middle.z); }
      return;
    }
    if (F.part === 'hang') {                                            // over the top, weightless, and the street he was looking at goes out
      const k = F.t / G.hang; F.power = clamp(1 - k * 1.25, 0, 1); drop.multiplyScalar(1 - ease(1.5, dt)); P.p.addScaledVector(drop, dt); P.p.y += (k < .5 ? 2 : -5 * k) * dt; P.v.copy(drop); P.v.y = 0; P.fly = k < .55 ? 1 : 0; P.lead.lerp(a.subVectors(F.sun, P.p).setY(0).normalize(), ease(3, dt)).normalize(); turn(look(a.subVectors(F.sun, P.p)), 2.6, dt); if (k > .16 && !F.said) { F.said = 1; fx.word('VMMMM', F.sun.clone().setY(80), 1.5, '#ff9d3f', 1.1); } tell('dark', 'At 9:14 the lights went out on Ninth Street.', G.hang);
      if (k >= 1) { F.part = 'fall'; F.t = 0; from.copy(P.p); Sound.play('empty'); tell('out', 'So did he.', G.fall - .4); fx.flip(.8); }
      return;
    }
    if (F.part === 'fall') {
      const k = Math.min(1, F.t / G.fall); P.fly = 0; P.p.lerpVectors(from, land, k); P.p.y = from.y - (from.y - land.y) * k * k; P.v.subVectors(P.p, P.old).divideScalar(dt); P.lead.set(land.x - from.x, 0, land.z - from.z).normalize(); turn([Math.atan2(-P.lead.x, -P.lead.z), mix(.75, 1.05, k)], 3, dt);
      if (k >= 1) { F.part = 'down'; F.t = 0; P.p.copy(land); P.v.set(0, 0, 0); P.mode = 'ground'; P.flip = 0; P.land = .16; P.lead.set(-.42, 0, .9).normalize(); Sound.play('land'); Sound.play('hit'); Sound.play('boom'); fx.shake(.9); fx.freeze(.08); fx.word('KRAK!', a.copy(land).setY(land.y + 3.6).addScaledVector(side, 1).clone(), 1.3, '#ff5b3a', .7); fx.ring(land, UP, 16, [1, .68, .28], .7); fx.burst(land, 40, 16, [.9, .55, .5], .7); }
      return;
    }
    P.land = F.t < G.rest * .85 ? .16 : 0; turn([.35, .14], 3.2, dt); if (F.t > G.rest) finish();
  };
  F.tick = dt => {                                                      // once a drawing: light pours out of the windows he passes and into his hand
    if (!F.on) return; if (F.part === 'fly' && F.u > .02 && (zap -= dt) <= 0) { zap = .09; let best = null, d = 26; for (const q of W.solids) if (q.g.lit > 0) { a.set(clamp(P.p.x, q.x0, q.x1), clamp(P.p.y + 3 * Math.random(), q.y0, q.y1), clamp(P.p.z + way.z * 5, q.z0, q.z1)); const l = a.distanceTo(P.p); if (l < d) { d = l; best = a.clone(); } } if (best) { fx.bolt(best, null, { life: .2, w: .09, split: 1 }); for (let i = 0; i < 5; i++) fx.dot(best.x, best.y + (Math.random() - .5) * 8, best.z + (Math.random() - .5) * 8, 0, 4, 0, .7, .9, [1, .68, .28], 1); } }
    if (F.part === 'fly') { if (F.t > .8 && F.t < G.hint + .8) tell('light', 'Vesper flies on borrowed light.', 2.4); else if (F.t > 3.6 && F.steered < .25 && F.u < .75) tell('steer', touch ? 'Drag a thumb to steer. Tap DASH to roll.' : 'Move the mouse to steer. Shift to roll.', 3); }
  };
  return F;
}
