// The cape: the music of the moment he becomes a superhero. node painting/making/cape-music.mjs library/cozy-tracker OUT_FOLDER   (needs ffmpeg), then copy OUT_FOLDER/cape.mp3 to painting/
// 96 beats a minute, so a bar is exactly 2.5 seconds, and the film in cape-scene.js is cut to it: it starts .7 s in, and CUT.land is the first beat of bar 5.
// Same tune as everywhere (1 - 2 - 3 - 5). It begins alone in the minor. The cape lands, and it is major.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const [, , COZY, OUT] = process.argv, NAMES = ['C-', 'C#', 'D-', 'D#', 'E-', 'F-', 'F#', 'G-', 'G#', 'A-', 'A#', 'B-'], nm = n => NAMES[n % 12] + Math.floor(n / 12), v = n => `v${String(Math.max(0, Math.min(64, Math.round(n)))).padStart(2, '0')}`;
fs.mkdirSync(OUT, { recursive: true });

function song(name, bpm, voices, bars, write) {                         // voices: [name, preset, pan, overrides]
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
  fs.writeFileSync(file, JSON.stringify({ title: `Vesper ${name}`, bpm, ticks: 6, mixvol: 58, samples: voices.map(q => ({ name: q[0], synth: { preset: q[1], ...q[3] } })), channelnames: Object.fromEntries(voices.map((q, i) => [i, q[0]])), channelpan: voices.map(q => q[2]), patterns, order: [...once, ...once, ...once] }));
  const tool = (t, ...a) => execFileSync('node', [path.join(COZY, 'tools', t), ...a], { encoding: 'utf8', maxBuffer: 1e8 }), it = path.join(OUT, `${name}.it`); tool('json2it.js', file, it);
  const row = 6 * Math.floor(48000 * 2.5 / bpm), len = n * row / 48000;
  return { name, len, id, file, stem(part, who, gain) {                 // the middle one of three passes, with a little of its neighbours each side, so any decoder delay still loops cleanly
    const wav = path.join(OUT, `${part}.wav`); const log = tool('render.js', it, wav, '--solo', who.map(q => id[q]).join(',')); console.log(part, len.toFixed(4), log.split('\n').filter(l => /peak|LUFS/i.test(l)).join(' | '));
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', String(len - .25), '-t', String(len + .75), '-i', wav, '-af', `volume=${gain}dB,alimiter=limit=.89:level=false`, '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '112k', path.join(OUT, `${part}.mp3`)]); return [part, +len.toFixed(5)]; } };
}


const D = [62, 66, 69], Dm = [62, 65, 69], Gm = [62, 67, 70], A4 = [62, 64, 69], A = [61, 64, 69], Bb = [62, 65, 70], C = [60, 64, 67], G = [62, 67, 71], Bm = [62, 66, 71], Em = [59, 64, 67];
const chords = [Dm, Bb, Gm, A4, D, Bb, D, G, D, C, G, A], roots = [38, 34, 43, 45, 38, 34, 42, 43, 38, 36, 43, 45];
const s = song('cape', 96, [['piano', 'keys.piano', 32], ['low', 'keys.piano', 26], ['s1', 'strings.ensemble', 14], ['s2', 'strings.ensemble', 50], ['s3', 'strings.ensemble', 32], ['ch', 'pad.vowel', 20], ['ch2', 'pad.vowel', 46], ['vio', 'strings.solo', 42], ['harp', 'pluck.harp', 22], ['harp2', 'pluck.harp', 44], ['drum', 'tom.round', 32], ['gong', 'perc.gong', 32], ['rise', 'fx.riser', 32],
  ['kick', 'kick.punch', 32], ['snare', 'snare.gated', 32], ['crash', 'cymbal.crash', 36], ['horn', 'brass.horns', 24], ['horn2', 'brass.horns', 42], ['horn3', 'brass.horns', 32], ['bass', 'bass.upright', 32], ['ost', 'strings.ensemble', 12], ['ost2', 'strings.ensemble', 52], ['bell', 'bell.clear', 46], ['lead', 'lead.pwm', 34]], 12, o => {
  chords.forEach((c, b) => { const r = b * 16, big = b >= 4, loud = [12, 15, 21, 26, 38, 34, 42, 42, 32, 32, 34, 36][b];
    c.forEach((n, i) => o.hold(`s${i + 1}`, r, n, 16, loud)); if (b > 1) { o.hold('ch', r, c[2] + (b > 5 ? 0 : 0), 16, big ? 34 : 16 + b * 2); o.hold('ch2', r, c[1], 16, big ? 30 : 14 + b * 2); }
    if (!big) { o.hit('low', r, roots[b], 34); if (b) for (const q of [0, 2, 8, 10]) o.hit('drum', r + q, 38, (q % 8 ? 16 : 28) + b * 3); }   // a heart, before anything else
    else { for (const q of b < 8 ? [0, 10] : [0, 4, 8, 12]) o.hit('kick', r + q, 60, q ? 46 : 60); for (const q of [4, 12]) if (b > 4) o.hit('snare', r + q, 60, b < 8 ? 34 : 44); if (b % 2 === 1) for (let i = 13; i < 16; i++) o.hit('snare', r + i, 60, 12 + i); o.hit('bass', r, roots[b], 56); o.hit('bass', r + 6, roots[b] + 12, 34); o.hit('bass', r + 10, roots[b], 44); if (b % 2 === 0) o.hit('crash', r, 60, b === 4 ? 58 : 38); o.hit('drum', r, 38, 54); o.hit('drum', r + 14, 43, 34);
      for (let i = 0; i < 16; i++) { o.pluck('ost', r + i, c[i % 3] + 12, 1, i % 4 ? 14 : 24); if (b > 5) o.pluck('ost2', r + i, c[(i + 1) % 3] + 24, 1, i % 4 ? 9 : 16); } } });
  // alone: two of him, and the sun between them
  for (const [r, n, u] of [[2, 74, 40], [5, 76, 38], [8, 77, 42], [12, 81, 46], [18, 82, 40], [22, 81, 36], [26, 77, 38], [34, 79, 40], [40, 82, 44]]) { o.hit('piano', r, n, u); }
  for (const [r, n, l] of [[20, 74, 10], [32, 79, 7], [40, 82, 8]]) o.sing('vio', r, n, l, 24, true);
  // it is torn loose and goes over the sun: harps, a riser, a roll
  for (let i = 0; i < 16; i++) o.hit(i % 2 ? 'harp2' : 'harp', 40 + i, 62 + [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 24, 21, 19, 16][i], 18 + i); for (let i = 0; i < 16; i++) { o.pluck('ost', 48 + i, [69, 71, 73, 76][i % 4] + (i > 7 ? 12 : 0), 1, 10 + i * 1.6); o.hit('snare', 48 + i, 60, 4 + i * 2.6); if (i % 2 === 0) o.hit('drum', 48 + i, 45, 20 + i * 2.2); } o.hit('rise', 42, 60, 40); o.sing('vio', 48, 81, 14, 30, true); o.hit('gong', 64, 60, 44);
  // it lands. The same four notes, in the open
  for (const [r, n, l] of [[64, 62, 3], [67, 64, 3], [70, 66, 3], [73, 69, 14], [88, 70, 4], [92, 72, 4], [96, 74, 3], [99, 76, 3], [102, 78, 3], [105, 81, 14], [120, 83, 4], [124, 81, 4], [128, 74, 6], [134, 76, 2], [136, 78, 7], [144, 79, 6], [150, 78, 2], [152, 76, 7], [160, 74, 3], [163, 76, 3], [166, 78, 3], [169, 83, 7], [176, 81, 8], [184, 76, 7]]) { o.sing('horn', r, n, l, 56); o.sing('horn2', r, n - 12, l, 46); if (l > 5) o.sing('horn3', r, n - 5, l, 30); }
  for (const [r, n, l] of [[76, 81, 11], [105, 93, 13], [128, 86, 6], [136, 90, 7], [144, 91, 7], [152, 88, 7], [169, 95, 7], [176, 93, 14]]) { o.sing('lead', r, n, l, 22, true); o.hit('bell', r, n, 20); }
});
console.log(s.stem('cape', Object.keys(s.id), 0));
