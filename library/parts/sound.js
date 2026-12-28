// Sound made as it plays, and music in layers that change on the bar. Works with no files at all.
//   const sound = makeSound({ cues: { jump: s => s.tone(210, .14, { to: 430, type: 'triangle', vol: .25 }) },
//                             songs: { bars: 16, pad: .25, secs: 36.896, layers: { calm: 'calm.mp3', fight: 'fight.mp3' }, loud: { fight: .8 } } });
//   sound.start() inside the first click or tap. sound.play('jump'). sound.layer('fight', true): waits for the next bar. sound.duck() under a big moment. sound.toggle()
// Layers must be the same length, over the same bars. pad: seconds of the tune repeated before and after, so the loop has no gap. Without it, set pad: 0.
// secs: how long the tune itself is, the number song.mjs prints. Always give it: a sound file is a little longer than its tune, and By Heart stumbled a quarter of a second at every repeat because the length was guessed from the file.
export function makeSound({ cues = {}, songs = null, music: loud = .6, effects = .8, master: all = .55 } = {}) {
  let ac, master, music, sfx, noise, on = true, t0 = 0, bar = 0; const layers = {}, wanted = {}, id = songs ? Object.keys(songs.layers) : [], full = n => songs.loud?.[n] ?? 1;
  const vary = () => .94 + Math.random() * .12;                         // the same sound twice in a row is what makes a game sound cheap
  const env = (g, t, len, vol, rise) => { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + rise); g.gain.exponentialRampToValueAtTime(.0008, t + Math.max(len, rise + .01)); };
  const kit = (t, out) => ({ t, vary,
    tone(f, len, { to, type = 'sine', vol = .2, at = 0, rise = .006 } = {}) { const o = ac.createOscillator(), g = ac.createGain(), a = t + at; o.type = type; o.frequency.setValueAtTime(f, a); if (to) o.frequency.exponentialRampToValueAtTime(to, a + len); env(g, a, len, vol, rise); o.connect(g).connect(out); o.start(a); o.stop(a + len + .05); },
    hiss(f, len, { to, type = 'bandpass', vol = .3, at = 0, rise = .003 } = {}) { const s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(), a = t + at; s.buffer = noise; s.loop = true; b.type = type; b.frequency.setValueAtTime(f, a); if (to) b.frequency.exponentialRampToValueAtTime(to, a + len); env(g, a, len, vol, rise); s.connect(b).connect(g).connect(out); s.start(a, Math.random()); s.stop(a + len + .05); } });
  const next = () => { const now = ac.currentTime; return bar ? t0 + Math.ceil((now - t0 + .03) / bar) * bar : now; };
  const mix = (n, at, k) => { const q = layers[n]; if (q) q.gain.setTargetAtTime(wanted[n] ? full(n) : 0, at, k); };
  async function load() {
    const got = await Promise.all(id.map(n => fetch(songs.layers[n]).then(r => { if (!r.ok) throw Error(`${r.status} ${songs.layers[n]}`); return r.arrayBuffer(); }).then(b => ac.decodeAudioData(b)))), pad = songs.pad || 0; t0 = ac.currentTime + .1; const len = songs.secs || got[0].duration - pad * 2; bar = len / (songs.bars || 1);
    got.forEach((b, i) => { const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; if (pad) { s.loopStart = pad; s.loopEnd = pad + len; } g.gain.value = 0; s.connect(g).connect(music); s.start(t0, pad); layers[id[i]] = g; if (wanted[id[i]] === undefined) wanted[id[i]] = i === 0; mix(id[i], t0, .3); });
  }
  const sound = {
    start() { if (ac) return void ac.resume(); const A = window.AudioContext || window.webkitAudioContext; if (!A) return; ac = new A(); master = ac.createGain(); master.gain.value = on ? all : 0; master.connect(ac.createDynamicsCompressor()).connect(ac.destination);
      music = ac.createGain(); music.gain.value = loud; music.connect(master); sfx = ac.createGain(); sfx.gain.value = effects; sfx.connect(master); noise = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      document.addEventListener('visibilitychange', () => document.hidden ? ac.suspend() : ac.resume()); for (const e of ['pointerdown', 'touchend', 'keydown']) addEventListener(e, () => { if (ac.state !== 'running' && !document.hidden) ac.resume().catch(() => {}); }, true);   // a phone call stops the sound, and only a touch may start it again
      if (id.length) load().catch(e => console.warn('music', e.message)); },
    play(n, lift = 1) { if (!ac || ac.state !== 'running' || !cues[n]) return; const g = ac.createGain(); g.gain.value = lift; g.connect(sfx); cues[n](kit(ac.currentTime + .005, g)); },
    layer(n, v) { if (wanted[n] === v) return; wanted[n] = v; if (layers[n]) mix(n, next(), v ? .1 : .9); },
    duck(depth = .45) { if (!ac) return; const t = ac.currentTime; music.gain.cancelScheduledValues(t); music.gain.setValueAtTime(loud * depth, t); music.gain.setTargetAtTime(loud, t + .1, .22); },
    toggle() { on = !on; if (master) master.gain.setTargetAtTime(on ? all : 0, ac.currentTime, .03); return on; },
    get now() { return { state: ac ? ac.state : 'none', on, bar, layers: Object.fromEntries(id.map(n => [n, layers[n] ? +layers[n].gain.value.toFixed(2) : null])) }; } };
  return sound;
}
