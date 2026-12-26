// Two fighters as shadows on lit paper. The bodies come from recorded people (poses.json); steps, sway and the sash are worked out here.
const S = [['upperarm', 'lowerarm', .058, .043], ['lowerarm', 'hand', .045, .034], ['thigh', 'calf', .092, .062], ['calf', 'foot', .064, .04], ['foot', 'ball', .045, .034]]
const ease = k => k * k * (3 - 2 * k), clamp = (v, a, b) => Math.min(b, Math.max(a, v))
export function theatre(canvas, book) {
  const g = canvas.getContext('2d'), I = Object.fromEntries(book.bones.map((b, i) => [b, i])), n = book.bones.length, still = matchMedia('(prefers-reduced-motion: reduce)').matches
  let W = 0, H = 0, u = 1, wide = 1, cam = 0, ground = 0, paper, raf = 0, show = null, glow = { x: 0, y: 0, k: 0 }
  const at = (clip, f, out) => { const m = book.moves[clip], q = clamp(f, 0, m.length - 1), i = Math.floor(q), a = m[i], b = m[Math.min(i + 1, m.length - 1)], w = q - i; for (let k = 0; k < n * 3; k++) out[k] = (a[k] * (1 - w) + b[k] * w) / 100; return out }
  function paint() {
    const d = Math.min(devicePixelRatio || 1, 2); W = canvas.clientWidth; H = canvas.clientHeight; canvas.width = W * d; canvas.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); u = wide = Math.min(W / 4.3, H / 2.55); ground = H * .86
    paper = document.createElement('canvas'); paper.width = canvas.width; paper.height = canvas.height; const p = paper.getContext('2d'); p.scale(d, d); let q = p.createRadialGradient(W * .5, H * .42, 0, W * .5, H * .5, Math.max(W, H) * .72)
    for (const [k, c] of [[0, '#ffe3a1'], [.24, '#ffc368'], [.52, '#f28a45'], [.8, '#c44a37'], [1, '#7c2436']]) q.addColorStop(k, c); p.fillStyle = q; p.fillRect(0, 0, W, H)
    let a = 7; const r = () => (a = a * 16807 % 2147483647) / 2147483647
    for (let i = 0; i < W * H / 900; i++) { p.strokeStyle = r() < .5 ? 'rgba(255,240,205,.10)' : 'rgba(110,30,40,.07)'; p.lineWidth = .5 + r(); const x = r() * W, y = r() * H, t = r() * 6.3, l = 8 + r() * 30; p.beginPath(); p.moveTo(x, y); p.quadraticCurveTo(x + Math.cos(t) * l, y + Math.sin(t) * l, x + Math.cos(t + .7) * l * 1.6, y + Math.sin(t + .7) * l * 1.6); p.stroke() }
    // pines far behind the paper, out of the fighters' way
    p.fillStyle = 'rgba(120,34,44,.30)'; for (const [x, s, m] of [[.06, 1, 1], [.95, 1.15, -1]]) { const X = W * x, h = H * .8 * s; p.beginPath(); p.moveTo(X - h * .03, ground); p.quadraticCurveTo(X + m * h * .09, ground - h * .5, X - m * h * .02, ground - h); p.quadraticCurveTo(X + m * h * .13, ground - h * .5, X + h * .04, ground); p.fill(); for (const [dx, dy, w] of [[.16, .62, .2], [-.12, .75, .16], [.1, .9, .19], [-.02, 1.02, .13]]) { p.beginPath(); p.ellipse(X + m * dx * h, ground - dy * h, w * h, w * h * .24, m * -.1, 0, 7); p.ellipse(X + m * (dx + .06) * h, ground - (dy + .035) * h, w * h * .6, w * h * .2, 0, 0, 7); p.fill() } }
    q = p.createLinearGradient(0, ground, 0, H); q.addColorStop(0, '#5a1a30'); q.addColorStop(1, '#2b0f22'); p.fillStyle = q; p.fillRect(0, ground, W, H - ground); p.fillStyle = 'rgba(255,205,130,.55)'; p.fillRect(0, ground - 1, W, 1.5)
  }
  function limb(ax, ay, bx, by, r1, r2) { const d = Math.hypot(bx - ax, by - ay) || 1e-3, t = Math.atan2(by - ay, bx - ax), k = Math.acos(clamp((r1 - r2) / d, -1, 1)); g.beginPath(); g.arc(ax, ay, r1, t + k, t - k + 6.2832); g.arc(bx, by, r2, t - k, t + k); g.fill() }
  class Body {
    constructor(i, card, sash) { this.i = i; this.dir = i ? -1 : 1; this.fat = 1 + .16 * card.weight; this.tall = 1 + .07 * card.size; this.p = new Float32Array(n * 3); this.q = new Float32Array(n * 3); this.from = null; this.mix = 1; this.clip = 'guard'; this.t = i * .7; this.feet = null; this.lean = 0; this.leanV = 0; this.x = 0; this.shift = 0; this.sash = sash ? Array.from({ length: 8 }, () => [0, 0, 0, 0]) : null; this.at = null }
    play(clip, wind = .1, tail = .5, shift = 0) { this.from = Float32Array.from(this.p); this.mix = 0; this.clip = clip; this.t = 0; this.wind = wind; this.tail = tail; this.want = shift; if (clip !== 'guard') this.feet = null }
    update(dt, x) {
      this.x = x; this.t += dt; this.mix = Math.min(1, this.mix + dt / .11); let shift = 0; const m = book.moves[this.clip]
      if (this.clip === 'guard') at('guard', this.t * 24 % (m.length - 1), this.q)
      else if (this.clip === 'felled') at('felled', this.t * 24, this.q)
      else { const w = this.wind, k = clamp(this.t / w, 0, 1); let f = k < 1 ? 3 * (k < .62 ? .5 * ease(k / .62) : .5 + .5 * ((k - .62) / .38) ** 2) : 3 + Math.max(0, this.t - w - .05) * 24; shift = this.want * (k < 1 ? ease(k) : clamp(1 - (this.t - w - .1) / .25, 0, 1)); if (this.t > w + this.tail || f >= m.length - 1) { this.play('guard'); at('guard', 0, this.q) } else at(this.clip, f, this.q) }
      this.shift = shift; const q = this.q; if (this.clip === 'guard') this.step(dt, q)
      const s = this.from ? ease(this.mix) : 1; for (let k = 0; k < n * 3; k++) this.p[k] = this.from ? this.from[k] * (1 - s) + q[k] * s : q[k]
      this.leanV += (-190 * this.lean - 17 * this.leanV) * dt; this.lean = clamp(this.lean + this.leanV * dt, -.8, .8)
    }
    step(dt, q) { // a planted foot stays where it is until the body has left it behind
      if (!this.feet) this.feet = ['l', 'r'].map(s => ({ s, w: this.x + this.dir * this.p[I['foot_' + s] * 3], t: 1 }))
      const need = this.feet.map(f => Math.abs(this.x + this.dir * q[I['foot_' + f.s] * 3] - f.w)), busy = this.feet.some(f => f.t < 1), k = need[0] > need[1] ? 0 : 1
      if (!busy && need[k] > .15) Object.assign(this.feet[k], { t: 0, a: this.feet[k].w })
      for (const f of this.feet) { const j = I['foot_' + f.s] * 3, home = this.x + this.dir * q[j]; let up = 0; if (f.t < 1) { f.t = Math.min(1, f.t + dt / .17); f.w = f.a + (home - f.a) * ease(f.t); up = Math.sin(f.t * Math.PI) * .07 } const X = this.dir * (f.w - this.x), b = I['ball_' + f.s] * 3, h = I['thigh_' + f.s] * 3, c = I['calf_' + f.s] * 3, bx = q[b] - q[j], l1 = Math.hypot(q[h] - q[c], q[h + 1] - q[c + 1]), l2 = Math.hypot(q[j] - q[c], q[j + 1] - q[c + 1])
        q[j] = X; q[j + 1] += up; q[b] = X + bx; q[b + 1] += up * .7; const dx = q[j] - q[h], dy = q[j + 1] - q[h + 1], d = Math.min(Math.hypot(dx, dy), l1 + l2 - .002) || .01, a = (l1 * l1 - l2 * l2 + d * d) / 2 / d, e = Math.sqrt(Math.max(0, l1 * l1 - a * a)); q[c] = q[h] + dx / d * a - dy / d * e; q[c + 1] = q[h + 1] + dy / d * a + dx / d * e }
    }
    place(j) { const p = this.p, hipY = p[1], a = -this.lean * clamp((p[j * 3 + 1] - hipY + .05) / .35, 0, 1), c = Math.cos(a), s = Math.sin(a), z = p[j * 3], y = p[j * 3 + 1] - hipY; return [W / 2 + (this.x - cam + this.dir * (this.shift + (z * c + y * s) * this.tall + p[j * 3 + 2] * .1)) * u, ground - (hipY + y * c - z * s) * this.tall * u] }
    draw(dt) {
      const P = book.bones.map((_, j) => this.place(j)), J = b => P[I[b]], k = u * this.tall, f = k * this.fat; g.fillStyle = '#21091c'; const T = J('spine_03'), hl = J('thigh_l'), hr = J('thigh_r'), sl = J('upperarm_l'), sr = J('upperarm_r'), nk = J('neck_01'), hd = J('Head'), wa = J('spine_01')
      for (const s of ['_l', '_r']) for (const [a, b, r1, r2] of S) { const A = J(a + s), C = J(b + s); limb(...A, ...C, r1 * f, r2 * f) } for (const s of ['l', 'r']) { const h = J('hand_' + s), e = J('lowerarm_' + s), d = Math.hypot(h[0] - e[0], h[1] - e[1]) || 1; limb(...h, h[0] + (h[0] - e[0]) / d * .07 * k, h[1] + (h[1] - e[1]) / d * .07 * k, .043 * k, .045 * k) }
      limb(...wa, ...T, .125 * f, .155 * f); limb(...hl, ...hr, .1 * f, .1 * f); limb(...sl, ...T, .072 * f, .12 * f); limb(...sr, ...T, .072 * f, .12 * f); limb(...hl, ...wa, .1 * f, .115 * f); limb(...hr, ...wa, .1 * f, .115 * f)
      const tx = hd[0] - nk[0], ty = hd[1] - nk[1], d = Math.hypot(tx, ty) || 1, ux = tx / d, uy = ty / d; limb(...nk, ...hd, .062 * f, .055 * k); g.save(); g.translate(hd[0] + ux * .085 * k + this.dir * .025 * k, hd[1] + uy * .085 * k); g.rotate(Math.atan2(ux, -uy)); g.beginPath(); g.ellipse(0, 0, .083 * k, .118 * k, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(-this.dir * .02 * k, -.035 * k, .092 * k, .092 * k, 0, 0, 7); g.fill(); g.beginPath(); g.moveTo(this.dir * .07 * k, -.02 * k); g.lineTo(this.dir * .103 * k, .025 * k); g.lineTo(this.dir * .072 * k, .04 * k); g.fill(); g.restore()
      if (this.sash) { const L = this.sash, h = [(hl[0] + hr[0]) / 2 - this.dir * .1 * f, (hl[1] + hr[1]) / 2 - .07 * k], len = .085 * k; if (!L[0][0]) L.forEach((q, i) => { q[0] = q[2] = h[0] - this.dir * i * 3; q[1] = q[3] = h[1] + i * len }); L[0][0] = h[0]; L[0][1] = h[1]; for (let i = 1; i < 8; i++) { const q = L[i], vx = (q[0] - q[2]) * .93, vy = (q[1] - q[3]) * .93; q[2] = q[0]; q[3] = q[1]; q[0] += vx; q[1] += vy + 900 * dt * dt } for (let r = 0; r < 4; r++) for (let i = 1; i < 8; i++) { const a = L[i - 1], q = L[i], dx = q[0] - a[0], dy = q[1] - a[1], e = Math.hypot(dx, dy) || 1, o = (e - len) / e; if (i > 1) { a[0] += dx * o / 2; a[1] += dy * o / 2; q[0] -= dx * o / 2; q[1] -= dy * o / 2 } else { q[0] -= dx * o; q[1] -= dy * o } q[1] = Math.min(q[1], ground - 2) }
        g.strokeStyle = '#a3122f'; g.lineCap = g.lineJoin = 'round'; g.lineWidth = .05 * k; g.beginPath(); g.moveTo(...L[0]); for (let i = 1; i < 7; i++) g.quadraticCurveTo(L[i][0], L[i][1], (L[i][0] + L[i + 1][0]) / 2, (L[i][1] + L[i + 1][1]) / 2); g.stroke(); g.lineWidth = .075 * k; g.beginPath(); g.moveTo(h[0], h[1]); g.lineTo(h[0] + this.dir * .2 * f, h[1] + .012 * k); g.stroke() }
      this.at = J
    }
  }
  function play(bout, moves, { onTick, onOver } = {}) {
    const bodies = bout.fighters.map((f, i) => new Body(i, f.card, i === 0)), X = bout.fighters.map(f => f.x), Y = [...X]; let clock = 0, hold = 0, last = 0, rest = 1, end = 0, told = false
    show = { bodies, frame(now) { let dt = Math.min(.05, (now - last) / 1000 || .016); last = now; if (hold > 0) { hold -= dt; dt = 0 } 
      if (rest > 0) rest -= dt; else if (!bout.over) { clock += dt; while (clock >= .1) { clock -= .1; bout.fighters.forEach((f, i) => { X[i] = f.x }); const ev = bout.step(); bout.fighters.forEach((f, i) => { Y[i] = f.x }); const gap = Y[1] - Y[0]
        for (const e of ev) { const b = bodies[e.who], o = bodies[1 - e.who]; if (e.what === 'start') { const n = Math.ceil(e.lands / .1 - 1e-3), far = moves[e.move].reach; b.play(e.move, Math.max(.1, (n - 1) * .1), .62, clamp(gap - .16 - far * b.tall, -.45, .28)) } else if (e.what === 'feint') b.play('guard'); else if (e.what === 'block') b.play('block', .07, .3); else if (e.what === 'duck') b.play('duck', .09, .3)
          else if (e.what === 'hit' || e.what === 'blocked') { const hard = e.what === 'hit' ? e.damage : 2.5; o.leanV -= hard * .75; if (e.what === 'hit') { if (o.clip !== 'guard') o.play('guard'); hold = still ? 0 : .035 + hard * .004 } const p = b.at?.(moves[e.move].limb); if (p) glow = { x: p[0], y: p[1], k: Math.min(1, hard / 12) } }
          else if (e.what === 'over' && e.winner !== null && bout.fighters[1 - e.winner].hp <= 0) bodies[1 - e.winner].play('felled') } onTick?.(bout, ev); if (bout.over) { clock = .1; break } } }
      else if (!told && (end += dt) > 1.3) { told = true; onOver?.(bout) }
      const k = clamp(clock / .1, 0, 1); bodies.forEach((b, i) => b.update(dt, X[i] + (Y[i] - X[i]) * k)); const [a, b] = bodies, k2 = 1 - Math.exp(-dt * 5); cam += ((a.x + b.x) / 2 - cam) * k2; u += (Math.min(wide, W / (b.x - a.x + 2)) - u) * k2; draw(dt) } }   // the view follows both of them
    cam = 0; onTick?.(bout, []); if (!raf) loop()
  }
  function draw(dt) { g.drawImage(paper, 0, 0, W, H); if (glow.k > .02 && !still) { const q = g.createRadialGradient(glow.x, glow.y, 0, glow.x, glow.y, u * .75); q.addColorStop(0, `rgba(255,250,225,${.85 * glow.k})`); q.addColorStop(1, 'rgba(255,240,200,0)'); g.fillStyle = q; g.fillRect(0, 0, W, ground); glow.k *= Math.exp(-dt * 9) }
    for (const b of show.bodies) { g.fillStyle = 'rgba(20,5,18,.5)'; g.beginPath(); g.ellipse(W / 2 + (b.x - cam) * u, ground + 5, .42 * u, .05 * u, 0, 0, 7); g.fill() } for (const b of [...show.bodies].reverse()) b.draw(dt || .001) }
  const loop = now => { raf = requestAnimationFrame(loop); if (now && show) show.frame(now) }; const size = new ResizeObserver(paint); size.observe(canvas); paint(); return { play }
}
