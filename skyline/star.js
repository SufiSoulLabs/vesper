// What the city lends him, and what it is for. One bright star strains at a Meridian chain over every district, out past the tower where he can see it from his own roof, higher than any launch.
// Its light runs down the chain in beads, so the eye finds the chain first and follows it up.
// Streets he relights lend him seconds of flight; a star he frees joins the others in the sky of every district.
import * as THREE from 'three';
import { propMaterial } from './look.js';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), S = V(), a = V(), b = V();
export const ABOVE = 280, BEYOND = 220, NEAR = 24;                        // metres over the tower's roof, metres past it, and how close is close enough
const spike = r => { const s = new THREE.Shape(); for (let i = 0; i < 8; i++) { const w = i * Math.PI / 4, k = i % 2 ? r * .2 : i % 4 ? r * .62 : r; s[i ? 'lineTo' : 'moveTo'](Math.sin(w) * k, Math.cos(w) * k); } return new THREE.ShapeGeometry(s); };
const paint = (g, c) => { const n = g.attributes.position.count, l = new Float32Array(n * 3); for (let i = 0; i < n; i++) l.set(c, i * 3); g.setAttribute('color', new THREE.BufferAttribute(l, 3)); return g; };
const glint = spike(1), gem = new THREE.OctahedronGeometry(1, 0), band = paint(new THREE.TorusGeometry(9, .75, 6, 28), [.20, .17, .38]), link = paint(new THREE.CylinderGeometry(.4, .4, 1, 6).translate(0, .5, 0), [.24, .20, .44]);
const light = (r, g, b2) => new THREE.MeshBasicMaterial({ color: new THREE.Color().setRGB(r, g, b2, ''), side: THREE.DoubleSide }), GOLD = light(1, .84, .42), PALE = light(1, .95, .78), THREAD = new THREE.LineBasicMaterial({ color: 0xffd98a, transparent: true, opacity: .5 });
// where each freed star sits: a slow climb round the sky, always above the roofs
const seat = (i, o = V()) => { const w = 2.2 + i * .34 + (i % 3) * .07, h = .46 + .15 * Math.sin(i * 1.9) + Math.min(.3, i * .018); return o.set(Math.sin(w) * Math.cos(h), Math.sin(h), Math.cos(w) * Math.cos(h)).multiplyScalar(1900); };

export function makeStar({ scene, W, place, city, onFree }) {
  const roof = Math.max(...W.tower.parts.map(p => p.y1)), foot = V(W.tower.x, roof, W.tower.z), home = V(W.tower.x - W.home.x, 0, W.tower.z - W.home.z).setLength(BEYOND).add(foot).setY(roof + ABOVE), p = home.clone(), T = { p, roof, get free() { return !!city.stars[place.key]; } };
  const body = new THREE.Group(); for (const [x, y, z] of [[2.2, 6.4, 2.2], [6.4, 2.2, 2.2], [2.2, 2.2, 6.4]]) { const m = new THREE.Mesh(gem, GOLD); m.scale.set(x, y, z); body.add(m); } const flare = new THREE.Mesh(glint, PALE); scene.add(body, flare);
  const iron = propMaterial(), rings = new THREE.InstancedMesh(band, iron, 3), chain = new THREE.InstancedMesh(link, iron, 1); rings.frustumCulled = chain.frustumCulled = false; const BEADS = 26, beads = new THREE.InstancedMesh(gem, GOLD, BEADS), along = home.clone().sub(foot), long = along.length() - 9, lean = new THREE.Quaternion().setFromUnitVectors(UP, along.normalize()); beads.frustumCulled = false; scene.add(rings, chain, beads);
  const sky = new THREE.Group(), seats = new THREE.InstancedMesh(glint, PALE, 60), thread = new THREE.Line(new THREE.BufferGeometry(), THREAD); seats.frustumCulled = thread.frustumCulled = false; sky.add(seats, thread); scene.add(sky);
  let gone = T.free ? 9 : -1, count = -1;
  const chart = () => { count = Math.min(60, city.starCount()); const pts = []; for (let i = 0; i < 60; i++) { if (i >= count) { seats.setMatrixAt(i, M.makeScale(0, 0, 0)); continue; } seat(i, a); pts.push(a.clone()); Q.setFromUnitVectors(V(0, 0, 1), b.copy(a).normalize().negate()); seats.setMatrixAt(i, M.compose(a, Q, S.setScalar(i % 4 ? 62 : 92))); } seats.instanceMatrix.needsUpdate = true; thread.geometry.dispose(); thread.geometry = new THREE.BufferGeometry().setFromPoints(pts); thread.visible = count > 1; };
  T.reset = () => { gone = T.free ? 9 : -1; p.copy(home); chart(); };
  T.tick = (dt, clock, eye, P, open) => {
    const step = Math.floor(clock * 12) / 12; sky.position.copy(eye);
    if (gone < 0 && open && b.copy(P.p).setY(P.p.y + 1).distanceTo(p) < NEAR) { gone = 0; city.stars[place.key] = 1; city.save(); onFree(p); }
    if (gone >= 0 && gone < 9) { gone += dt; if (gone > 2.4) { gone = 9; chart(); } }
    const up = gone < 0 ? 0 : Math.min(1, gone / 2.4), here = gone < 9; body.visible = flare.visible = here; rings.visible = chain.visible = here; beads.visible = gone < 0; if (!here) return;
    if (gone < 0) p.copy(home).setY(home.y + Math.sin(step * .8) * 1.6); else p.copy(home).lerp(seat(city.starCount() - 1, a).add(eye), up * up * up);
    body.position.copy(p); body.rotation.set(step * .5, step * .8, 0); body.scale.setScalar(1 + .06 * Math.sin(step * 5)); const far = eye.distanceTo(p); flare.position.copy(p).addScaledVector(b.copy(eye).sub(p).normalize(), 8); flare.lookAt(eye); flare.rotateZ(step * .25); flare.scale.setScalar(Math.max(9, far * (.040 + .006 * Math.sin(step * 4))));
    if (gone > .7 && far < 70) body.visible = flare.visible = false;      // on its way up it must not cross the camera
    for (let i = 0; i < 3; i++) { Q.setFromAxisAngle(b.set(i === 0 ? 1 : .3, i === 1 ? 1 : .2, i === 2 ? 1 : .1).normalize(), step * (.35 + i * .12) + i * 2.1); a.copy(home).setY(home.y - (gone > 0 ? 40 * gone * gone : 0)); if (gone > 0) a.x += (i - 1) * 14 * gone; rings.setMatrixAt(i, M.compose(a, Q, S.setScalar(1 + i * .13))); } rings.instanceMatrix.needsUpdate = true;
    chain.setMatrixAt(0, M.compose(foot, lean, S.set(1, Math.max(.01, long * (1 - Math.min(1, Math.max(0, gone) * .9))), 1))); chain.instanceMatrix.needsUpdate = true;
    if (gone < 0) { for (let i = 0; i < BEADS; i++) { const k = 1 - (i / BEADS + step * .045) % 1; beads.setMatrixAt(i, M.compose(a.copy(foot).addScaledVector(along, long * k), Q.identity(), S.setScalar(a.distanceTo(eye) < 14 ? 0 : 1 + .8 * k))); } beads.instanceMatrix.needsUpdate = true; }
  }; chart(); return T;
}
