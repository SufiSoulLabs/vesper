// Music written as notes, turned into layers that loop without a gap. For a script that runs once, not for the game itself. Needs node, ffmpeg and library/cozy-tracker.
//   import { makeSong } from '../library/parts/song.mjs';
//   const s = makeSong({ name: 'main', bpm: 96, bars: 16, out: '/tmp/music', voices: [['harp', 'pluck.harp', 24], ['bass', 'bass.upright', 32]] }, o => { o.hit('harp', row, note, loud); ... });    // 16 rows are a bar. note: 60 is the middle C. loud: 0 to 64
//   s.stem('calm', ['harp', 'bass'], 0);      one layer: which voices, how many dB louder.  Play them with sound.js: songs: { bars: 16, pad: .25, secs: s.len, layers: {...} }, with s.len written out as the number printed here
// voices: [name, preset, where between 0 left and 64 right]. All presets: node -e "console.log(Object.keys(require('./library/cozy-tracker/tools/synth-presets.js').PRESETS||{}).join(' '))"
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { execFileSync } from 'node:child_process';
const COZY = path.join(path.dirname(fileURLToPath(import.meta.url)), '../cozy-tracker'), NAMES = ['C-', 'C#', 'D-', 'D#', 'E-', 'F-', 'F#', 'G-', 'G#', 'A-', 'A#', 'B-'], nm = n => NAMES[n % 12] + Math.floor(n / 12), v = n => `v${String(Math.max(0, Math.min(64, Math.round(n)))).padStart(2, '0')}`;
export function makeSong({ name, bpm, voices, bars, out: OUT, title = name }, write) { fs.mkdirSync(OUT, { recursive: true });                         // voices: [name, preset, pan, overrides]
  const n = bars * 16, ch = voices.map(() => ({})), id = Object.fromEntries(voices.map((q, i) => [q[0], i])), put = (c, r, e) => { if (r >= 0 && r < n) ch[c][r] = { ...ch[c][r], ...e }; };
  const hit = (who, r, note, vol) => put(id[who], r, { note: nm(note), instrument: id[who], vol: v(vol) });
  const cut = (who, r) => { if (r < n && !ch[id[who]][r]?.note) put(id[who], r, { note: '^^' }); };
  const pluck = (who, r, note, len, vol) => { hit(who, r, note, vol); cut(who, r + len); };
  const sing = (who, r, note, len, vol, vib) => {                       // swell in, lean on it, let go before the cut
    hit(who, r, note, vol * .78); for (let i = 1; i < len; i++) { const e = { vol: v(i === len - 1 ? vol * .3 : i === len - 2 && len > 4 ? vol * .65 : i === 1 ? vol : vol * .9) }; if (vib && i > 3) e.fx = 'H63'; put(id[who], r + i, e); } cut(who, r + len); };
  const hold = (who, r, note, len, vol) => { const up = Math.min(6, len >> 2); hit(who, r, note, 2); for (let i = 1; i <= up; i++) put(id[who], r + i, { vol: v(vol * i / up) }); for (let i = 1; i <= 3; i++) put(id[who], r + len - 4 + i, { vol: v(vol * (1 - i / 4)) }); if (r + len < n) cut(who, r + len); else put(id[who], n - 1, { note: '^^' }); };
  write({ hit, cut, pluck, sing, hold });
  const patterns = []; for (let p = 0; p < n / 64; p++) patterns.push({ name: `${name} ${p + 1}`, rows: 64, channels: ch.map(c => Object.fromEntries(Object.entries(c).filter(([r]) => r >= p * 64 && r < p * 64 + 64).map(([r, e]) => [r - p * 64, e]))) });
  const once = patterns.map((_, i) => i), file = path.join(OUT, `${name}.json`);
  fs.writeFileSync(file, JSON.stringify({ title, bpm, ticks: 6, mixvol: 58, samples: voices.map(q => ({ name: q[0], synth: { preset: q[1], ...q[3] } })), channelnames: Object.fromEntries(voices.map((q, i) => [i, q[0]])), channelpan: voices.map(q => q[2]), patterns, order: [...once, ...once, ...once] }));
  const tool = (t, ...a) => execFileSync('node', [path.join(COZY, 'tools', t), ...a], { encoding: 'utf8', maxBuffer: 1e8 }), it = path.join(OUT, `${name}.it`); tool('json2it.js', file, it);
  const row = 6 * Math.floor(48000 * 2.5 / bpm), len = n * row / 48000;
  return { name, len, id, file, stem(part, who, gain) {                 // the middle one of three passes, with a little of its neighbours each side, so any decoder delay still loops cleanly
    const wav = path.join(OUT, `${part}.wav`); const log = tool('render.js', it, wav, '--solo', who.map(q => id[q]).join(',')); console.log(part, len.toFixed(4), log.split('\n').filter(l => /peak|LUFS/i.test(l)).join(' | '));
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', String(len - .25), '-t', String(len + .5), '-i', wav, '-af', `volume=${gain}dB,alimiter=limit=.89:level=false`, '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '112k', path.join(OUT, `${part}.mp3`)]); return [part, +len.toFixed(5)]; } };
}
