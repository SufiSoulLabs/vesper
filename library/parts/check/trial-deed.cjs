// The plan for trial.cjs, and its example: node library/parts/trial.cjs library/parts/check/trial-deed.cjs OUT       Ends with: ok
module.exports = { dir: '../../..', page: 'library/parts/check/deed.html?manual', start: '#go', limit: 150, every: 5, same: 'finger',
  score: g => g.now.done ? 1 - Math.min(.5, g.now.slips * .04) : (g.now.stage + (g.deed?.got || 0) * .5) / 6,
  see: g => ({ at: g.deed?.at, swell: g.deed?.swell, wind: g.deed?.wind, fear: g.deed?.fear, got: g.deed?.got, ask: g.deed?.ask }),
  cut: g => g.now.mode,
  hand(g, t, R) { const d = g.seen, H = window.H ||= { x: .8, y: -.8, swell: 0, on: false, nx: 0, ny: 0, next: 0 }; if (!d.at) return {}; if ((H.next -= 1 / 30) < 0) { H.next = .3; H.nx = (R() - .5) * .1; H.ny = (R() - .5) * .1; }
    const gx = d.at.x + H.nx - H.x, gy = (d.at.y - 1.25) / .75 + H.ny - H.y, l = Math.hypot(gx, gy), v = Math.min(d.ask === 'come' ? (d.fear > .3 ? .1 : .55) : 1.6, l * 5) / 30; if (l > .01) { H.x += gx / l * v; H.y += gy / l * v; }
    const up = d.swell > H.swell; H.swell = d.swell; H.on = d.ask === 'breathe' ? up : d.ask === 'letgo' ? !(d.got > .88 && d.wind < .05) : true; return { x: H.x, y: H.y, on: H.on }; } };
