// Two people touch, whatever their size. A recording of two people only fits two bodies of that size: on others the hand stops short or goes through. Here the hand arrives, the palm turns to what it holds, the fingers close, and whoever is too far away comes nearer.
//   const touch = new Touch(a, b, [['hand_r', 'upperarm_l', .7, 5]]);   a, b: { group, bone: name => their bone }; his hand, their hand / arm / back, from and to which second of the move. hero/folk.py puts what it needs to know about a body in the file, library/motion/folk.json has the touches
//     every picture, after both mixers: touch.after(second, dt). Before the mixers: touch.before()
import * as THREE from 'three';
import { Meet } from './meet.js';
const V = () => new THREE.Vector3(), p = V(), q = V(), d = V(), n = V(), m = V(), s = V(), t = V(), x = new THREE.Quaternion(), y = new THREE.Quaternion(), m4 = new THREE.Matrix4(), soft = k => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
export class Touch {
  constructor(a, b, list, ease = .35) { this.ease = ease; this.a = a; this.b = b; this.list = list; this.near = V(); this.gap = 0; this.look = {}; this.spot = {}; for (const w of [a, b]) { const bones = new Proxy({}, { get: (_, k) => w.bone(k) }); w.meet = new Meet(w.group, bones); w.rest = {}; for (const h of ['l', 'r']) for (const f of ['grip_', 'bend_']) w.rest[f + h] = w.bone(f + h).quaternion.clone(); } }
  before() { this.a.meet.before(); this.b.meet.before(); }
  palm(w, h, out) { const o = w.bone(h); return o.localToWorld(out.fromArray(o.userData.palm)); }
  limb(h) { const k = h.slice(-2); return ['upperarm' + k, 'lowerarm' + k, h, 0]; }
  reach(w, h, hand = .03) { const l = this.limb(h); w.bone(l[0]).getWorldPosition(s); w.bone(l[1]).getWorldPosition(t); const u = s.distanceTo(t); w.bone(h).getWorldPosition(m); return (u + t.distanceTo(m)) * .97 + hand; }   // s is left at the shoulder
  fingers(w, h, much, k) { const e = h.slice(-2), a = m.fromArray(w.bone(h).userData.hinge); for (const [f, g] of [['grip', .62], ['bend', 1]]) { const o = w.bone(f + e), r = w.rest[f + e]; w.meet.held.push([o, r.clone()]); o.quaternion.copy(r).multiply(x.setFromAxisAngle(a, much * g * k)); o.updateWorldMatrix(false, true); } }
  arrive(w, h, at, face, k, close) {                                  // the palm to this place, looking that way
    const o = w.bone(h); w.meet.held.push([o, o.quaternion.clone()]);
    const goal = this.palm(w, h, V()).lerp(at, k), turn = V().fromArray(o.userData.face).transformDirection(o.matrixWorld).lerp(face, k).normalize();   // half way in means half way there. Easing inside the loop eases five times, and the hand lets go with a jerk
    for (let i = 0; i < 5; i++) {                                     // turning the palm moves it a little, so: turn, reach, and once more
      n.fromArray(o.userData.face).transformDirection(o.matrixWorld); y.setFromUnitVectors(n, turn); o.parent.getWorldQuaternion(x); o.quaternion.premultiply(y.premultiply(x.clone().invert()).multiply(x)); o.updateWorldMatrix(false, true);
      this.palm(w, h, p); o.getWorldPosition(q); w.meet.bend(this.limb(h), q.add(d.subVectors(goal, p))); }
    this.fingers(w, h, close, k); return this.palm(w, h, p).distanceTo(at);
  }
  after(sec, dt = 0) {
    this.gap = 0; const { a, b } = this, want = V(), jobs = [], at0 = a.group.position.clone(); a.group.updateWorldMatrix(true, true); b.group.updateWorldMatrix(true, true);
    for (const [h, on, from, to] of this.list) { const k = Math.min(from <= 0 ? 1 : soft((sec - from + this.ease) / this.ease), soft((to + this.ease - sec) / this.ease)); if (k > 0) jobs.push([h, on, k]); }
    for (let i = 0; i < 3; i++) for (const [h, on, k] of jobs) {      // too far apart for these arms: she comes nearer. Worked out anew in every picture from the recording alone: a correction that remembers the last one feeds on itself, and walks her into him
      let far = this.reach(a, h, on.startsWith('hand') ? 0 : -.10); const o = s.clone(), to = V(); if (on.startsWith('hand')) { far += this.reach(b, on, 0); to.copy(s); } else this.skin(b, on, this.palm(a, h, V()), to, n);
      to.sub(o); const up = to.y; to.y = 0; const l = to.length(), miss = l - Math.sqrt(Math.max(.01, far * far - up * up)); if (miss > 0) { to.multiplyScalar(miss * k / l); want.add(to); if (want.length() > .4) want.setLength(.4); a.group.position.copy(at0).add(want); a.group.updateWorldMatrix(true, true); } }
    this.near.copy(want);
    for (const [h, on, k] of jobs) {
      if (on.startsWith('hand')) { const A = this.palm(a, h, V()), C = this.palm(b, on, V()), far = this.reach(a, h), sa = s.clone(), fb = this.reach(b, on), sb = s.clone(), at = A.clone().add(C).multiplyScalar(.5);
        for (let i = 0; i < 8; i++) for (const [o, r] of [[sa, far], [sb, fb]]) { d.subVectors(at, o); if (d.length() > r) at.copy(o).add(d.setLength(r)); }      // a place both can reach
        const fa = V().fromArray(a.bone(h).userData.face).transformDirection(a.bone(h).matrixWorld), fc = V().fromArray(b.bone(on).userData.face).transformDirection(b.bone(on).matrixWorld), look = fa.clone().sub(fc); if (look.length() < .5) look.subVectors(C, A); look.normalize(); { const was = this.look[h] ||= look.clone(); if (dt) was.lerp(look, 1 - Math.exp(-10 * dt)).normalize(); else was.copy(look); look.copy(was); }
        this.gap = Math.max(this.gap, k > .98 ? this.arrive(a, h, at.clone().addScaledVector(look, -.012), look, k, 1.05) : (this.arrive(a, h, at, look, k, 1.05), 0)); const e = this.arrive(b, on, at.clone().addScaledVector(look, .012), look.negate(), k, 1.05); if (k > .98) this.gap = Math.max(this.gap, e);
      } else { const at = V(), out = V(); this.skin(b, on, this.palm(a, h, V()), at, out); this.rest(b, on, h, at, out, dt); out.negate(); const e = this.arrive(a, h, at, out, k, .42); if (k > .98) this.gap = Math.max(this.gap, e); } }
  }
  rest(w, on, h, at, out, dt) {                                       // a hand lies where it was laid. The nearest place on an arm changes sides when somebody stands up, and the hand jumped across with it
    const o = w.bone(on); o.worldToLocal(at); out.transformDirection(m4.copy(o.matrixWorld).invert()); const was = this.spot[h] ||= { at: at.clone(), out: out.clone() }, k = dt ? 1 - Math.exp(-1.2 * dt) : 1;
    was.at.lerp(at, k); was.out.lerp(out, k).normalize(); o.localToWorld(at.copy(was.at)); out.copy(was.out).transformDirection(o.matrixWorld);
  }
  skin(w, on, from, at, out) {                                        // the place on that arm or back nearest to the hand, clothes and all
    const o = w.bone(on), T = o.userData.thick;
    if (on.startsWith('spine')) { o.localToWorld(at.fromArray(o.userData.mid)); o.worldToLocal(out.copy(from)).sub(m.fromArray(o.userData.mid)); out.y = 0; out.normalize(); const r = 1 / Math.hypot(out.x / T[0], out.z / T[1]); out.transformDirection(o.matrixWorld); at.addScaledVector(out, r); }
    else { const e = w.bone(on.replace('upperarm', 'lowerarm')); o.getWorldPosition(at); e.getWorldPosition(m).sub(at); const u = Math.min(.8, Math.max(.3, out.subVectors(from, at).dot(m) / m.lengthSq())); at.addScaledVector(m, u); out.subVectors(from, at); out.addScaledVector(m, -out.dot(m) / m.lengthSq()).normalize(); at.addScaledVector(out, T[0]); }
  }
}
