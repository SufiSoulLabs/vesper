// Vesper's score, written as code: node score.mjs COZY_TRACKER_FOLDER OUT_FOLDER   (needs ffmpeg)
// Built and rendered with cozy-tracker by Gand (MIT). The notes are ours. One tune everywhere: 1 - 2 - 3 - 5, somebody taking off.
// Everything here uses note numbers where 60 is middle C. A row is a sixteenth; a pattern is four bars.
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

const done = [], Dm = [62, 65, 69], Bb = [62, 65, 70], F = [60, 65, 69], C = [60, 64, 67], Gm = [62, 67, 70], A = [61, 64, 69], Am = [60, 64, 69];

{ // ---- the city: sixteen bars, i VI III VII / i VI iv V / VI VII v i / iv VI V V. The fight is written over the same bars.
  const chords = [Dm, Bb, F, C, Dm, Bb, Gm, A, Bb, C, Am, Dm, Gm, Bb, A, A], roots = [38, 34, 41, 36, 38, 34, 43, 45, 34, 36, 45, 38, 43, 34, 45, 33];
  const tune = [[0, 74, 2], [2, 76, 2], [4, 77, 2], [6, 81, 9], [16, 82, 3], [20, 81, 3], [24, 77, 7], [32, 77, 2], [34, 79, 2], [36, 81, 2], [38, 84, 9], [48, 79, 4], [52, 76, 3], [56, 72, 6],
    [64, 74, 2], [66, 76, 2], [68, 77, 2], [70, 81, 9], [80, 82, 3], [84, 81, 3], [88, 74, 7], [96, 79, 2], [98, 81, 2], [100, 82, 2], [102, 86, 9], [112, 85, 7], [120, 81, 6],
    [128, 77, 6], [136, 74, 6], [144, 79, 6], [152, 76, 6], [160, 76, 6], [168, 72, 3], [172, 69, 3], [176, 74, 13],
    [192, 74, 3], [196, 79, 3], [200, 82, 7], [208, 81, 3], [212, 77, 3], [216, 74, 7], [224, 76, 9], [234, 73, 5], [240, 69, 7]];
  const calm = ['kick', 'rim', 'shake', 'bass', 'p1', 'p2', 'p3', 'tine', 'lead', 'echo', 'air'], fight = ['boom', 'snare', 'hat', 'acid', 'acid2', 'horn', 'horn2', 'str', 'gtr', 'crash', 'tom', 'rise'];
  const s = song('city', 118, [['kick', 'kick.soft', 32], ['rim', 'rim', 26], ['shake', 'shaker', 42], ['bass', 'bass.pluck', 32], ['p1', 'pad.warm', 14], ['p2', 'pad.warm', 32], ['p3', 'pad.warm', 50], ['tine', 'keys.tine', 22], ['lead', 'lead.pwm', 34], ['echo', 'lead.pwm', 52], ['air', 'bell.clear', 46],
    ['boom', 'kick.punch', 32], ['snare', 'snare.gated', 32], ['hat', 'hat.closed', 44], ['acid', 'acid.half', 24], ['acid2', 'acid.open', 40], ['horn', 'brass.horns', 26], ['horn2', 'brass.horns', 40], ['str', 'strings.ensemble', 48], ['gtr', 'guitar.power', 16], ['crash', 'cymbal.crash', 36], ['tom', 'tom.round', 28], ['rise', 'fx.riser', 32]], 16, o => {
    chords.forEach((c, b) => { const r = b * 16, root = roots[b], B = b >= 8 && b < 12;
      // the city: a walking pulse, chords that breathe, a bell answering the tune where it rests
      o.hit('kick', r, 60, 50); if (!B) o.hit('kick', r + 10, 60, 40); if (b % 4 === 3) o.hit('kick', r + 14, 60, 34); o.hit('rim', r + 4, 60, 30); o.hit('rim', r + 12, 60, 34); if (b % 2) o.hit('rim', r + 15, 60, 14);
      for (let i = 0; i < 16; i += 2) if (!B || i % 4 === 2) o.hit('shake', r + i, 60, i % 4 === 2 ? 20 : 11);
      for (const [q, k, l, u] of B ? [[0, 0, 5, 44], [6, 0, 2, 34], [8, 7, 5, 36]] : [[0, 0, 2, 48], [3, 0, 2, 34], [6, 12, 2, 36], [8, 0, 2, 42], [11, 0, 2, 32], [14, 12, 2, 36]]) o.pluck('bass', r + q, root + k, l, u);
      c.forEach((n, i) => o.hold(`p${i + 1}`, r, n, 16, B ? 21 : 16)); const up = [0, 1, 2, 1, 0, 2]; [0, 3, 6, 8, 11, 14].forEach((q, i) => o.hit('tine', r + q, c[up[i]] + 12, q ? 22 : 28)); if (b % 4 === 3) [10, 12, 14].forEach((q, i) => o.hit('air', r + q, c[i] + 24, 20 - i * 3));
      // the fight: four on the floor, a line that opens as it climbs, horns that take the tune
      for (let i = 0; i < 16; i += 4) o.hit('boom', r + i, 60, i ? 50 : 58); if (b % 4 === 1) o.hit('boom', r + 14, 60, 40); o.hit('snare', r + 4, 60, 46); o.hit('snare', r + 12, 60, 50); if (b % 4 === 3) [13, 14, 15].forEach((q, i) => o.hit('snare', r + q, 60, 20 + i * 9));
      for (let i = 0; i < 16; i++) { o.hit('hat', r + i, 60, i % 4 === 2 ? 26 : i % 2 ? 10 : 16); const pat = [0, 0, 12, 0, 7, 0, 12, 10, 0, 0, 12, 0, 7, 12, 10, 7][i], k = pat === 10 && c !== Dm && c !== Gm && c !== Am ? 12 : pat; const who = (i % 4 === 2) !== (b % 4 > 1) ? 'acid2' : 'acid', off = who === 'acid' ? 'acid2' : 'acid'; o.hit(who, r + i, root + 12 + k, i % 4 ? 26 : 34); o.cut(off, r + i); }
      o.hit('gtr', r, root + (root < 38 ? 12 : 0), 30); for (let i = 0; i < 16; i += 2) if (i % 6 !== 4) o.pluck('str', r + i, c[(i >> 1) % 3] + 12, 1, i ? 20 : 28);
      if (b % 8 === 0) o.hit('crash', r, 60, 34); if (b === 7 || b === 15) [[8, 67], [10, 64], [12, 60], [14, 55]].forEach(([q, n]) => o.hit('tom', r + q, n, 42)); });
    for (const [r, n, l] of tune) { o.sing('lead', r, n, l, 31, l > 5); if (l > 5) o.sing('echo', r + 3, n, Math.min(l, 5), 11); if (l > 2) o.sing('horn', r, n - 12, l, 40, l > 5); else o.pluck('horn', r, n - 12, l, 36); }
    chords.forEach((c, b) => { if (b % 2 === 1 || b > 7) o.sing('horn2', b * 16 + 8, c[0], 7, 24); }); o.hit('rise', 240 - 0, 60, 26); o.cut('rise', 255);
  }); done.push(s.stem('calm', calm, 0), s.stem('fight', fight, 0));
}

{ // ---- the Collector: the same climb with its second note bent down a half step, so it never gets off the ground
  const s = song('collector', 118, [['kick', 'kick.punch', 32], ['snare', 'snare.gated', 32], ['hat', 'hat.closed', 42], ['drum', 'perc.timpani', 28], ['chug', 'guitar.chug', 14], ['chug2', 'guitar.chug', 50, { seed: 7 }], ['sub', 'bass.pluck', 32, { drive: 2.5 }], ['horn', 'brass.horns', 24], ['horn2', 'brass.horns', 42], ['choir', 'pad.vowel', 20], ['choir2', 'pad.vowel', 46], ['str', 'strings.ensemble', 36], ['clank', 'perc.clank', 52], ['crash', 'cymbal.crash', 36], ['hit', 'fx.hit', 32]].map(q => q[3]?.seed ? q.slice(0, 3) : q), 16, o => {
    const roots = [38, 38, 39, 38, 38, 38, 39, 45, 43, 43, 39, 38, 46, 45, 39, 45], thirds = [65, 65, 67, 65, 65, 65, 67, 64, 70, 70, 67, 65, 65, 64, 67, 61];
    roots.forEach((n, b) => { const r = b * 16, hush = b === 8 || b === 9; for (const q of hush ? [0, 8] : [0, 3, 6, 8, 10, 14]) o.hit('kick', r + q, 60, q ? 48 : 60); if (!hush) { o.hit('snare', r + 4, 60, 50); o.hit('snare', r + 12, 60, 54); } for (let i = 0; i < 16; i += 2) o.hit('hat', r + i, 60, i % 4 ? 20 : 12);
      for (const i of hush ? [0, 3, 6, 11] : [0, 1, 3, 4, 6, 7, 8, 9, 11, 12, 14]) { const u = i % 8 ? 34 : 46, lift = n > 45 ? -12 : 0; o.hit('chug', r + i, n + lift, u); o.hit('chug2', r + i, n + lift, u * .8); o.hit('sub', r + i, n + lift, u); } if (b % 4 === 3) for (let i = 8; i < 16; i++) o.hit('drum', r + i, 38, 14 + (i - 8) * 5); else o.hit('drum', r, n, 50);
      o.hold('choir', r, thirds[b], 16, hush ? 30 : 20); o.hold('choir2', r, n + 36, 16, 16); for (let i = 0; i < 16; i++) o.pluck('str', r + i, (i % 4 < 2 ? n + 36 : n + 37 - (b % 2)), 1, i % 4 ? 13 : 22); if (b % 2) o.hit('clank', r + 10, 55, 30); if (b % 8 === 0) { o.hit('crash', r, 60, 40); o.hit('hit', r, 50, 40); } });
    for (const at of [0, 64, 160]) for (const [r, n, l] of [[0, 62, 3], [3, 63, 3], [6, 65, 2], [8, 62, 12], [32, 63, 4], [36, 67, 4], [40, 65, 4], [44, 63, 3], [48, 62, 14]]) { if (at + r > 250) continue; o.sing('horn', at + r, n - (at === 160 ? 0 : 0), l, 46); o.sing('horn2', at + r, n - 12, l, 36); }
  }); done.push(s.stem('boss', s.id && Object.keys(s.id), 0));
}

{ // ---- the Lamplighter: his own four notes at last at full height, over a climb that keeps finding another floor
  const s = song('ship', 132, [['kick', 'kick.punch', 32], ['snare', 'snare.gated', 32], ['hat', 'hat.closed', 44], ['drum', 'perc.timpani', 28], ['sub', 'bass.pluck', 32, { drive: 2 }], ['gtr', 'guitar.power', 14], ['gtr2', 'guitar.power', 50], ['horn', 'brass.horns', 26], ['horn2', 'brass.horns', 40], ['choir', 'pad.vowel', 20], ['choir2', 'pad.vowel', 46], ['str', 'strings.ensemble', 48], ['str2', 'strings.ensemble', 18], ['lead', 'lead.pwm', 32], ['bell', 'bell.clear', 40], ['crash', 'cymbal.crash', 36], ['rise', 'fx.riser', 32], ['tom', 'tom.round', 28]], 16, o => {
    const chords = [Dm, Dm, Bb, C, Dm, F, Gm, A, Bb, C, Dm, F, Gm, A, Bb, C], roots = [38, 38, 34, 36, 38, 41, 43, 45, 34, 36, 38, 41, 43, 45, 46, 48];
    chords.forEach((c, b) => { const r = b * 16, n = roots[b], low = n > 41 ? n - 12 : n, quiet = b === 8 || b === 9;
      for (const q of quiet ? [0, 8] : [0, 3, 6, 10, 12]) o.hit('kick', r + q, 60, q ? 46 : 60); if (!quiet) { o.hit('snare', r + 4, 60, 52); o.hit('snare', r + 12, 60, 56); if (b % 4 === 3) for (let i = 13; i < 16; i++) o.hit('snare', r + i, 60, 22 + i); } for (let i = 0; i < 16; i += 2) o.hit('hat', r + i, 60, i % 4 ? 22 : 12);
      for (const i of quiet ? [0, 6, 12] : [0, 3, 6, 8, 11, 14]) o.hit('sub', r + i, n, i ? 36 : 48); if (!quiet) for (const i of [0, 6, 12]) { o.pluck('gtr', r + i, low + 12, 3, 30); o.pluck('gtr2', r + i, low + 12, 3, 26); } o.hit('drum', r, low + 12, quiet ? 34 : 48);
      for (let i = 0; i < 16; i++) { o.pluck('str', r + i, c[i % 3] + 12, 1, i % 4 ? 15 : 25); if (b > 7) o.pluck('str2', r + i, c[(i + 1) % 3] + 24, 1, i % 4 ? 9 : 16); } o.hold('choir', r, c[2], 16, b > 7 ? 28 : 18); o.hold('choir2', r, c[1], 16, b > 7 ? 24 : 15); if (b % 4 === 0) o.hit('crash', r, 60, 42); });
    for (const [r, n, l] of [[0, 62, 3], [4, 64, 3], [8, 65, 3], [12, 69, 18], [32, 70, 6], [40, 69, 6], [48, 67, 6], [56, 72, 7], [64, 69, 3], [68, 72, 3], [72, 74, 3], [76, 77, 18], [96, 74, 7], [104, 70, 7], [112, 73, 14], [160, 74, 3], [164, 76, 3], [168, 77, 3], [172, 81, 18], [192, 79, 7], [200, 77, 7], [208, 76, 6], [216, 73, 6], [224, 74, 14], [240, 76, 14]]) { o.sing('horn', r, n, l, 50); o.sing('horn2', r, n - 12, l, 40); }
    for (const [r, n, l] of [[128, 74, 3], [132, 76, 3], [136, 77, 3], [140, 81, 8], [150, 84, 8], [172, 89, 14], [192, 86, 12], [208, 85, 14], [224, 86, 14], [240, 88, 14]]) { o.sing('lead', r, n, l, 26, true); o.hit('bell', r, n + 12, 14); } o.hit('rise', 144, 60, 34); for (let i = 0; i < 8; i++) o.hit('tom', 152 + i, 52 + i, 22 + i * 4);
  }); done.push(s.stem('ship', Object.keys(s.id), 0));
}

{ // ---- giving it back: the tune comes home to D major
  const G = [62, 67, 71], D = [62, 66, 69], Bm = [62, 66, 71], A2 = [61, 64, 69], bars = [D, G, Bm, A2, D, G, A2, D], roots = [38, 43, 47, 45, 38, 43, 45, 38];
  const s = song('give', 84, [['piano', 'keys.piano', 28], ['piano2', 'keys.piano', 36], ['bass', 'bass.upright', 32], ['h1', 'pluck.harp', 18], ['h2', 'pluck.harp', 46], ['s1', 'strings.ensemble', 18], ['s2', 'strings.ensemble', 46], ['s3', 'strings.ensemble', 32], ['fl', 'lead.flute', 40], ['bell', 'bell.clear', 50], ['shake', 'shaker', 44], ['kick', 'kick.soft', 32]], 8, o => {
    bars.forEach((c, b) => { const r = b * 16; o.hit('bass', r, roots[b], 46); o.hit('bass', r + 8, roots[b] + (roots[b] > 43 ? -5 : 7), 34); c.forEach((n, i) => o.hold(`s${i + 1}`, r, n, 16, b > 3 ? 30 : 20)); [0, 1, 2, 3, 4, 3, 2, 1].forEach((k, i) => o.hit(i % 2 ? 'h2' : 'h1', r + i * 2, c[k % 3] + (k > 2 ? 12 : 0), 26)); if (b > 3) { o.hit('kick', r, 60, 40); o.hit('kick', r + 10, 60, 30); for (let i = 2; i < 16; i += 4) o.hit('shake', r + i, 60, 18); } o.hit('bell', r + 14, c[2] + 12, 16); });
    for (const [r, n, u] of [[0, 74], [3, 76], [6, 78], [10, 81], [16, 83], [22, 81], [26, 78], [32, 74], [35, 76], [38, 78], [42, 83], [48, 81], [56, 76], [64, 74], [67, 76], [70, 78], [74, 81], [80, 86], [86, 83], [90, 81], [96, 81], [102, 79], [106, 76], [112, 74]]) { o.hit('piano', r, n, u || 48); if (r % 16 === 0) o.hit('piano2', r, n - 12, 32); }
    for (const [r, n, l] of [[74, 86, 6], [80, 90, 8], [90, 88, 5], [96, 85, 8], [106, 81, 5], [112, 81, 13]]) o.sing('fl', r, n, l, 28, true);
  }); done.push(s.stem('give', Object.keys(s.id), 0));
}
{ // ---- keeping it: the tune, alone, with the wrong second note
  const s = song('keep', 62, [['piano', 'keys.piano', 32], ['low', 'keys.piano', 26], ['drone', 'reed.drone', 32], ['ch', 'pad.vowel', 22], ['ch2', 'pad.vowel', 44], ['vio', 'strings.solo', 42], ['gong', 'perc.gong', 32], ['air', 'pad.air', 32]], 4, o => {
    const c = [[62, 65], [63, 67], [62, 65], [63, 70]], roots = [38, 39, 38, 39]; c.forEach(([x, y], b) => { const r = b * 16; o.hold('drone', r, roots[b] + (roots[b] < 36 ? 12 : 0), 16, 24); o.hold('ch', r, y, 16, 22); o.hold('ch2', r, x + 0, 16, 16); o.hit('low', r, roots[b], 40); o.hold('air', r, 60, 16, 8); }); o.hit('gong', 0, 60, 26);
    for (const [r, n, u] of [[0, 74], [3, 75], [6, 77], [10, 81], [32, 74], [35, 75], [38, 77], [42, 74], [52, 70], [58, 67]]) o.hit('piano', r, n, u || 44); for (const [r, n, l] of [[18, 79, 9], [28, 77, 4], [44, 74, 4], [48, 75, 12]]) o.sing('vio', r, n, l, 22, true);
  }); done.push(s.stem('keep', Object.keys(s.id), 0));
}
console.log(JSON.stringify(Object.fromEntries(done)));
