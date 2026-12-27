// Looks at poses the way a stranger does: small, side by side, from several angles, on a plain ground.
//   node painting/check/pose-sheet.cjs http://127.0.0.1:8171/ OUT land,rest,fly [-60,-25,5,35]
// OUT is a folder. One picture for each clip and angle (0 is the front, 90 his left side), and OUT/sheet.png with one row for each clip.
// land:.2 shows a clip at .2 seconds. Without a time it is shown settled. The page must be a built painting (painting/build.sh).
const { chromium } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const [,, url, out, list, turns = '-60,-25,5,35'] = process.argv, angles = turns.split(',').map(Number), pics = [], near = +(process.env.NEAR || 0);   // NEAR=1: only his chest, hands and face, large
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 300, height: 340 } });
  p.on('pageerror', e => { console.log('ERR', e.stack.slice(0, 300)); process.exit(1); });
  await p.addInitScript(() => { Element.prototype.requestPointerLock = () => Promise.resolve(); });
  await p.goto(url); await p.waitForFunction(() => !document.getElementById('go').disabled, null, { timeout: 60000 });
  await p.click('#go'); await p.waitForFunction(() => vesper.now.why > .3); await p.evaluate(() => vesper.why.finish()); await p.waitForTimeout(500);
  await p.addStyleTag({ content: 'body>*:not(canvas){opacity:0!important}' });
  for (const item of list.split(',')) for (const deg of angles) {
    const [clip, at = 1.2] = item.split(':'), file = path.join(out, `${clip}_${at}_${deg}.png`);
    await p.evaluate(([clip, deg, at, near]) => {
      const V = vesper, L = V.job.all[4].look, cam = V.cam, skins = []; window.__draw ||= V.finish.draw.bind(V.finish);   // the fifth shadow has a body of its own; it wears the hero's paint here
      V.hero().traverse(o => { if (o.isSkinnedMesh && o.visible) skins.push(o); }); const paint = k => skins.find(o => o.material.defines && k in o.material.defines).material, body = paint('K_BODY'), face = paint('K_FACE');
      L.body.traverse(o => { if (o.isSkinnedMesh) o.material = o.geometry.attributes.color ? body : face; }); window.__left = 9; let left = at;
      L.play(clip === 'fall' ? 'rest' : 'fall', 1, .001); L.tick(.1, V.C.at.clone().set(0, 0, 0), 60, 5, true);   // another clip first, so this one starts from its beginning
      V.finish.draw = (scene, ...rest) => {
        for (const o of scene.children) if (o !== L.body) o.visible = false;
        V.gl.setClearColor(0x8a86a8, 1); L.caped = false; if (!L.body.visible) L.show(true); L.body.position.set(0, 60, 0); L.body.rotation.set(0, 0, 0); L.play(clip, 1, .001);
        const step = Math.min(.1, left), a = Math.PI / 2 + deg * Math.PI / 180; left -= step; L.tick(step + 1e-5, V.C.at.clone().set(0, 0, 0), 60, 5, true);
        const far = near ? 1.6 : 3.3, up = near ? 61.35 : 61; cam.position.set(Math.sin(a) * far, up + (near ? .15 : 0), Math.cos(a) * far); cam.lookAt(0, up - (near ? 0 : .2), 0); cam.fov = 45; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); V.U.uCam.value.copy(cam.position); window.__left = left; return window.__draw(scene, ...rest);
      };
    }, [clip, deg, +at, near]);
    await p.waitForFunction(() => window.__left <= 1e-4, null, { timeout: 20000 }); await p.waitForTimeout(150); await p.screenshot({ path: file }); pics.push(file);
  }
  await b.close();
  execFileSync('python3', [path.join(__dirname, '../../.claude/skills/game-floor/scripts/sheet.py'), path.join(out, 'sheet.png'), ...pics], { env: { ...process.env, COLS: angles.length } });
  console.log(path.join(out, 'sheet.png'));
})();
