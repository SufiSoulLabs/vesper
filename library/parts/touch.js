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
    const goal = this.palm(w, h, V()).lerp(at, k), turn = V().fromArray(o.userData.face).transformDirection(o.matrixWorld); turn.applyQuaternion(new THREE.Quaternion().slerp(y.setFromUnitVectors(turn, face), k));   // by equal steps of angle: a mix of two opposite directions flips over in the middle
      // half way in means half way there. Easing inside the loop eases five times, and the hand lets go with a jerk
    for (let i = 0; i < 5; i++) {                                     // turning the palm moves it a little, so: turn, reach, and once more
      n.fromArray(o.userData.face).transformDirection(o.matrixWorld); y.setFromUnitVectors(n, turn); o.parent.getWorldQuaternion(x); o.quaternion.premultiply(y.premultiply(x.clone().invert()).multiply(x)); o.updateWorldMatrix(false, true);
      this.palm(w, h, p); o.getWorldPosition(q); w.meet.bend(this.limb(h), q.add(d.subVectors(goal, p))); }
    this.fingers(w, h, close, k); return this.palm(w, h, p).distanceTo(at);
  }
  // Bodies take up room. A recording of an adult and a child puts two adults inside each other, so: first they stand apart, then no free hand goes through a chest or a head, it goes round
  wide(w, y, out) {                                                   // his middle at this height, how wide he is there (across, deep), and how much he is there at all: nobody is anywhere above his own shoulders
    const L = w.levels ||= ['pelvis', 'spine_01', 'spine_02', 'spine_03'].map(k => ({ o: w.bone(k), u: w.bone(k === 'pelvis' ? 'spine_01' : k).userData, at: V() })); for (const l of L) l.o.localToWorld(l.at.fromArray(l.u.mid));
    let i = 0; while (i < 2 && y > L[i + 1].at.y) i++; const A = L[i], B = L[i + 1], k = Math.min(1, Math.max(0, (y - A.at.y) / Math.max(.01, B.at.y - A.at.y))); out.at.lerpVectors(A.at, B.at, k); out.x = A.u.thick[0] + (B.u.thick[0] - A.u.thick[0]) * k; out.z = A.u.thick[1] + (B.u.thick[1] - A.u.thick[1]) * k;
    d.set(0, 0, 1).transformDirection(L[2].o.matrixWorld); out.turn = Math.atan2(d.x, d.z); out.much = 1 - soft((y - L[3].at.y - .10) / .12); return out;
  }
  where(h, on) {                                                      // round a child's back an arm goes from above. Round the back of somebody as tall it would have to go through the chest, so the hand takes the nearer arm
    if (!on.startsWith('spine')) return on; const at = this.spots ||= {}; if (at[h]) return at[h]; const e = n => this.b.bone(n).getWorldPosition(V()), o = this.a.bone('upperarm' + h.slice(-2)).getWorldPosition(V()), l = e('upperarm_l'), r = e('upperarm_r');
    return at[h] = (l.y + r.y) / 2 < o.y * .8 ? (on === 'spine' ? on : 'spine_03') : l.distanceTo(o) < r.distanceTo(o) ? 'upperarm_l' : 'upperarm_r';
  }
  half(o, angle) { angle -= o.turn; return 1 / Math.hypot(Math.sin(angle) / o.x, Math.cos(angle) / o.z); }                 // from his middle to his clothes, that way
  apart(a, b) {                                                       // how far a has to step away from b. Somebody who is held by the arm needs room for that arm and the hand on it
    const arm = this.list.some(([h, on]) => this.where(h, on) !== on) ? .13 : 0;
    const A = this.A ||= { at: V() }, B = this.B ||= { at: V() }, way = V(); let most = 0; const at = ['pelvis', 'spine_01', 'spine_02', 'spine_03'].map(k => a.bone(k).getWorldPosition(p).y);
    for (const y of at) { this.wide(a, y, A); this.wide(b, y, B); way.add(A.at).sub(B.at); } way.y = 0; if (way.length() < 1e-4) return way; way.normalize(); const g = Math.atan2(way.x, way.z);
    for (const y of at) { this.wide(a, y, A); this.wide(b, y, B); q.subVectors(A.at, B.at).y = 0; most = Math.max(most, (this.half(A, g) + this.half(B, g) + arm - q.dot(way)) * B.much); }
    const arms = (w, z, Z, to) => { for (const e of ['_l', '_r']) { if (w === a && this.list.some(([h]) => h.endsWith(e) && this.where(h, 'spine') === 'spine')) continue; const E = w.bone('lowerarm' + e).getWorldPosition(V()), H = w.bone('hand' + e).getWorldPosition(V());      // elbows need room too, but not the arm that lies round a child
      for (const k of [0, .25, .5, .75]) { q.lerpVectors(E, H, k); this.wide(z, q.y, Z); q.sub(Z.at).y = 0; const l = q.dot(way) * to, side = Math.sqrt(Math.max(0, q.lengthSq() - l * l)), w_ = this.half(Z, g + Math.PI / 2) + .04; if (side < w_) most = Math.max(most, ((this.half(Z, g) + .04) * Math.sqrt(1 - (side / w_) ** 2) - l) * Z.much); } } };
    arms(b, a, A, -1); arms(a, b, B, 1); return way.multiplyScalar(Math.min(most, .5));
  }
  round(w, h, other, free, dt) {                                      // the side a hand came in on is remembered, and it slides round from there. The shortest way out changes sides in the middle, and the hand jumps
    const B = this.B ||= { at: V() }, goal = this.palm(w, h, V()), from = goal.clone(), keep = .09, key = h + (w === this.a ? 'a' : 'b');
    for (const part of ['body', 'head']) { let much = free;
      if (part === 'body') { this.wide(other, goal.y, B); much *= B.much; B.x += keep + other.bone('upperarm_l').userData.thick[0] * 2; B.z += keep; }   // his arms hang there too else { other.bone('Head').getWorldPosition(B.at); B.at.y += .08; const y = (goal.y - B.at.y) / .155; B.x = B.z = .125 * Math.sqrt(Math.max(0, 1 - y * y)) + 1e-4; B.turn = 0; }
      const x = goal.x - B.at.x, z = goal.z - B.at.z, is = Math.atan2(x, z), l = Math.hypot(x, z), mem = this.side ||= {}, was = mem[key + part]; if (l >= this.half(B, is) || was === undefined || !dt) mem[key + part] = is; else { let e = is - was; e = Math.atan2(Math.sin(e), Math.cos(e)); mem[key + part] = was + Math.max(-7 * dt, Math.min(7 * dt, e)); }
      if (l < this.half(B, is) && much > 0) { const g = mem[key + part], r = this.half(B, g); goal.x += (B.at.x + Math.sin(g) * r - goal.x) * much; goal.z += (B.at.z + Math.cos(g) * r - goal.z) * much; } }
    goal.sub(from); const now = (this.aside ||= {})[key] ||= { at: goal.clone(), v: V() }, w_ = 12; if (dt) { const e = Math.exp(-w_ * dt), x_ = now.at.clone().sub(goal), t_ = now.v.clone().addScaledVector(x_, w_).multiplyScalar(dt); now.v.addScaledVector(t_, -w_).multiplyScalar(e); now.at.copy(goal).addScaledVector(x_.add(t_), e); } else { now.at.copy(goal); now.v.set(0, 0, 0); } goal.copy(now.at).add(from);      // a spring: it starts softly and stops softly, whatever the pictures a second
    if (goal.distanceTo(from) > .001) { w.bone(h).getWorldPosition(q); w.meet.bend(this.limb(h), goal.sub(from).add(q)); }
  }
  after(sec, dt = 0) {
    this.gap = 0; const { a, b } = this, want = V(), jobs = [], steps = []; a.group.updateWorldMatrix(true, true); b.group.updateWorldMatrix(true, true); const at0 = a.group.position.clone();
    for (const [h, on, from, to] of this.list) { const k = Math.min(from <= 0 ? 1 : soft((sec - from + this.ease) / this.ease), soft((to + this.ease - sec) / this.ease)); if (k > 0) jobs.push([h, this.where(h, on), k]); const slow = Math.min(from <= 0 ? 1 : soft((sec - from + this.ease) / this.ease), soft((to + 1 - sec) / 1)); if (slow > 0) steps.push([h, this.where(h, on), slow]); }   // a hand lets go at once, a body needs its time to stand elsewhere again
    for (let i = 0; i < 3; i++) for (const [h, on, k] of steps) {      // too far apart for these arms: she comes nearer. Worked out anew in every picture from the recording alone: a correction that remembers the last one feeds on itself, and walks her into him
      let far = this.reach(a, h, on.startsWith('hand') ? 0 : -.10); const o = s.clone(), to = V(); if (on.startsWith('hand')) { far += this.reach(b, on, 0); to.copy(s); } else this.skin(b, on, this.palm(a, h, V()), to, n);
      to.sub(o); const up = to.y; to.y = 0; const l = to.length(), miss = l - Math.sqrt(Math.max(.01, far * far - up * up)); if (miss > 0) { to.multiplyScalar(miss * k / l); want.add(to); if (want.length() > .4) want.setLength(.4); a.group.position.copy(at0).add(want); a.group.updateWorldMatrix(true, true); } }
    a.group.position.add(this.apart(a, b)); a.group.updateWorldMatrix(true, true);      // after coming nearer, never before it: room has the last word, or the two rules undo each other
    this.near.copy(want); for (const [w, o] of [[a, b], [b, a]]) for (const h of ['hand_l', 'hand_r']) this.round(w, h, o, 1 - jobs.reduce((m, [x, on, k]) => (w === a ? x : on) === h ? Math.max(m, k) : m, 0), dt);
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
    else { const e = w.bone(on.replace('upperarm', 'lowerarm')); o.getWorldPosition(at); e.getWorldPosition(m).sub(at); const u = Math.min(.8, Math.max(.3, out.subVectors(from, at).dot(m) / m.lengthSq())); at.addScaledVector(m, u); out.subVectors(from, at); out.addScaledVector(m, -out.dot(m) / m.lengthSq()).normalize(); { const c = w.bone('spine_03').getWorldPosition(V()).sub(at).negate(); c.y = 0; c.normalize(); const g = out.dot(c); if (g < .3) out.addScaledVector(c, .3 - g).normalize(); } at.addScaledVector(out, T[0]); }   // never on the inner side: there is a chest
  }
}
