// words.cjs list : prints every line, file by file, to read them all in one go.   words.cjs PORT : does every line the game can say stay on the screen, in play and in a film, on phones held both ways and on a computer?
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), port = process.argv[2] || 8171;
(async () => {
  const L = new Set(); let was = ''; for (const f of ['why', 'hours', 'keep', 'game', 'will', 'shades', 'home']) for (const m of fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8').matchAll(/'((?:[^'\\\n]|\\.)*)'|"([^"\n]*)"|`([^`\n]*)`/g)) {
    const t = (m[1] ?? m[2] ?? m[3]).replace(/\\u201c/g, '“').replace(/\\u201d/g, '”').replace(/\\u2019/g, '’').replace(/\$\{(key|jump_)\}/g, 'Space').replace(/\$\{.*?\}/g, 'three'); if (/^[A-Z“].* .*[.!?”]$/.test(t) && !/[;{}=]/.test(t) && !/^Pull the darkness out/.test(t)) { if (port === 'list') { if (f !== was) console.log('\n' + (was = f)); console.log('  ' + t); } L.add(t); } }   // that one is on the first page, not in the caption
  if (port === 'list') return console.log(`\n${L.size} lines. A few made of pieces, such as those with a count of buildings, are only in the files`);
  const b = await chromium.launch(); let bad = 0;
  for (const [w, h, touch] of [[1280, 720], [1024, 600], [844, 390, 1], [667, 375, 1], [768, 1024, 1], [390, 780, 1], [360, 640, 1], [320, 568, 1]]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h }, hasTouch: !!touch, isMobile: !!touch })).newPage(); await p.route('**/*.js', r => r.abort()); await p.goto(`http://127.0.0.1:${port}/index.html`);
    const out = await p.evaluate(([L, touch]) => { const s = document.getElementById('say'), B = document.body.classList, out = []; B.toggle('touch', !!touch); for (const f of ['', 'film', 'why']) { B.toggle('film', !!f); B.toggle('why', f === 'why'); for (const t of L) { s.textContent = t; const r = document.createRange(); r.selectNodeContents(s); const q = r.getBoundingClientRect(), n = Math.round(q.height / parseFloat(getComputedStyle(s).lineHeight)); if (q.left < 4 || q.right > innerWidth - 4 || (f ? q.height > s.clientHeight : n > (innerWidth < 340 ? 4 : innerHeight > innerWidth ? 3 : 2))) out.push(`${f || 'play'}, ${n} lines: ${t}`); } } return out; }, [[...L], touch]);
    bad += out.length; for (const o of out) console.log(`${w}x${h} ${o}`); await p.close(); }
  console.log(`${L.size} lines, 8 screens, do not fit ${bad}`); await b.close(); process.exit(bad || !L.size ? 1 : 0);
})();
