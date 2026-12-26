// The music goes wrong with him. Nothing is swapped: the same tunes run through this, so there is never a jump, and at 0 they are untouched.
// tick(k), k from 0 to 1: first out of tune, then a low note a half step off, then muffled, then a heart, then whispers.
const part = (k, from, to) => Math.max(0, Math.min(1, (k - from) / (to - from)));
export function makeTaint(Sound) {
  let n = null, beat = 0, word = 0;
  const wire = () => {
    const [ac, , noise, score, turn, master] = Sound.wire(); if (!ac || !score || !turn) return null;
    const gain = v => { const g = ac.createGain(); g.gain.value = v; return g; }, dry = gain(1), wet = gain(0), low = ac.createBiquadFilter(), late = ac.createDelay(.2), slow = ac.createOscillator(), deep = gain(0), hum = gain(0), soft = ac.createBiquadFilter();
    low.type = 'lowpass'; low.frequency.value = 18000; low.Q.value = .4; late.delayTime.value = .03; slow.frequency.value = .42; slow.connect(deep).connect(late.delayTime); slow.start();
    turn.disconnect(); turn.connect(dry).connect(low); turn.connect(late).connect(wet).connect(low); low.connect(master);
    soft.type = 'lowpass'; soft.frequency.value = 420; for (const [f, v] of [[73.4, .5], [77.8, .42], [146.8, .16], [155.6, .14]]) { const o = ac.createOscillator(), g = gain(v); o.type = 'sawtooth'; o.frequency.value = f; o.connect(g).connect(soft); o.start(); } soft.connect(hum).connect(score);
    return { ac, noise, score, dry, wet, low, deep, hum };
  };
  const thud = (t, v) => { const { ac, score } = n, o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(96, t); o.frequency.exponentialRampToValueAtTime(42, t + .16); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .012); g.gain.exponentialRampToValueAtTime(.0008, t + .26); o.connect(g).connect(score); o.start(t); o.stop(t + .3); };
  const whisper = (t, v) => { const { ac, noise, score } = n, s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(), p = ac.createStereoPanner ? ac.createStereoPanner() : null; let u = t; s.buffer = noise; s.loop = true; b.type = 'bandpass'; b.Q.value = 2.2; g.gain.setValueAtTime(0, t); for (let i = 0; i < 4 + Math.random() * 4; i++) { const l = .07 + Math.random() * .13; b.frequency.setValueAtTime(1300 + Math.random() * 2600, u); g.gain.linearRampToValueAtTime(v * (.5 + Math.random() * .5), u + l * .4); g.gain.linearRampToValueAtTime(v * .06, u + l); u += l; } g.gain.linearRampToValueAtTime(0, u + .1); s.connect(b).connect(g); if (p) { p.pan.value = Math.random() * 1.6 - .8; g.connect(p).connect(score); } else g.connect(score); s.start(t, Math.random()); s.stop(u + .15); };
  return { tick(k) {
    if (!n) { if (k < .01 || !(n = wire())) return; } const { ac } = n, t = ac.currentTime; if (ac.state !== 'running') return;
    const set = (p, v) => p.setTargetAtTime(v, t, .8), sour = part(k, 0, .7), under = part(k, .12, 1), wool = part(k, .35, 1), heart = part(k, .45, 1), voices = part(k, .65, 1);
    set(n.dry.gain, 1 - .35 * sour); set(n.wet.gain, .75 * sour); set(n.deep.gain, .003 + .009 * sour); set(n.hum.gain, .16 * under); set(n.low.frequency, 18000 * (1700 / 18000) ** wool);
    if (heart > 0 && t > beat) { beat = t + 1.25 - .45 * heart; thud(t + .02, .30 + .45 * heart); thud(t + .24, .20 + .30 * heart); }
    if (voices > 0 && t > word) { word = t + 5.5 - 3.4 * voices + Math.random() * 2; whisper(t + .02, .10 + .16 * voices); }
  } };
}
