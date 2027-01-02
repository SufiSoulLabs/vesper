// Somebody flies round a post the way strong people do it: both hands on it, one above the other, the body held out level like a flag. For any skeleton, over any pose with straight arms and closed fists.
// One hand and one still pose was the first try. It read as a dancer at a pole, and as a figure turned on a stick. What makes it a deed: two hands, one long line, and three beats (knees in, kick out, legs ahead and gone).
//   const swing = new Swing(meet, body, bones);   meet: your Meet (meet.js), which takes our turns off again before the next picture
//     bones, named as in meet.js. With R_Index1, R_Pinky1 and the same on the left the fists turn to lie round the post, with L_Eye and R_Eye he looks ahead
//   every picture, after the mixer and with the body roughly in place:
//   swing.tick({ x, z, y }, out, lead, k, beat);   y: the height between his hands. out: level, from the post to him. lead: level, where he is going. k: 0 to 1, how far he has hold of it
//     beat: { tuck, sweep, down } from beats(done, left): how far round he is, and how far he still has to go, in radians. rate in it is how fast he turns beside the middle speed
//   swing.let(seconds since he let go, how long);   afterwards, until it says false: he comes out of it softly, no limb jumps
// Which way round: R: out = (cos a, sin a) and lead = (-sin a, cos a) in x and z. L: lead the other way. The upper hand finds itself
// Used in painting/game.js (seize, round, hang). Test: node library/parts/check/swing.cjs
import * as THREE from 'three';
const V = () => new THREE.Vector3(), Q = () => new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), I = Q(), a = V(), b = V(), c = V(), line = V(), limb = V(), chest = V(), face = V(), goal = V(), turn = Q(), twist = Q(), part = Q(), own = Q(), soft = (x, l = 0, h = 1) => { x = Math.min(1, Math.max(0, (x - l) / (h - l))); return x * x * (3 - 2 * x); };
export function beats(done, left) { const out = soft(done, .35, 1.5), go = soft(1.15 - left, 0, 1.15); return { tuck: 1 - out, sweep: -.34 * out + .80 * go, down: .62 - .50 * out, rate: 1.12 - .22 * out + .42 * go }; }
export class Swing {
  constructor(meet, body, bones, { wide = .46, post = .17, arms = .94 } = {}) { this.m = meet; this.g = body; this.b = bones; this.wide = wide; this.post = post; this.arms = arms; this.was = new Map(); this.off = V(); }   // wide: each hand above and below the middle. post: how thick. arms: how straight
  hold(o) { this.m.held.push([o, o.quaternion.clone()]); return o; }
  aim(name, end, dir, k) { const o = this.hold(this.b[name]); a.setFromMatrixPosition(o.matrixWorld); b.setFromMatrixPosition(this.b[end].matrixWorld).sub(a).normalize(); this.m.turn(o, b.clone(), c.copy(b).lerp(dir, k).normalize().clone()); }
  tick(at, out, lead, k, beat) {
    if (k <= 0) return; const B = this.b, g = this.g, w = n => a.setFromMatrixPosition(B[n].matrixWorld); g.updateWorldMatrix(true, true);
    line.copy(out).addScaledVector(UP, -beat.down).addScaledVector(lead, -.10).normalize(); face.copy(lead).addScaledVector(line, -lead.dot(line)).normalize();   // from his head to his feet, and where his chest looks
    limb.copy(w('Hip')).sub(w('Neck')).normalize(); chest.copy(w('R_Upperarm')).sub(w('L_Upperarm')); chest.cross(limb).addScaledVector(line, 0).normalize(); turn.setFromUnitVectors(limb, line); chest.applyQuaternion(turn); chest.addScaledVector(line, -chest.dot(line)).normalize();
    turn.premultiply(twist.setFromAxisAngle(line, Math.atan2(c.crossVectors(chest, face).dot(line), chest.dot(face)))); g.quaternion.premultiply(part.slerpQuaternions(I, turn, k)); g.updateWorldMatrix(true, true);
    // his shoulders as far from the post as straight arms allow
    const R = V().copy(w('R_Upperarm')), L = V().copy(w('L_Upperarm')), high = R.y > L.y ? 'R' : 'L', len = w('R_Upperarm').distanceTo(b.setFromMatrixPosition(B.R_Forearm.matrixWorld)) + b.distanceTo(c.setFromMatrixPosition(B.R_Hand.matrixWorld)), half = Math.abs(R.y - L.y) / 2, far = Math.sqrt(Math.max(.01, (len * this.arms) ** 2 - (this.wide - half) ** 2)) * (1 - .25 * beat.tuck);
    goal.set(at.x, at.y, at.z).addScaledVector(out, this.post + far).sub(R.add(L).multiplyScalar(.5)); g.position.addScaledVector(goal, k); g.updateWorldMatrix(true, true);
    for (const [s, e] of [['R', 1], ['L', -1]]) {   // knees in, kick out, legs ahead: one a little before the other, so that it is a man and not a plank
      const t = beat.sweep + e * .10, n = beat.tuck * (s === high ? 1.5 : 1.15), m = t + n, l = t + n - beat.tuck * 1.9 - .10 - (s === high ? 0 : .22);
      this.aim(s + '_Thigh', s + '_Calf', V().copy(line).multiplyScalar(Math.cos(m)).addScaledVector(face, Math.sin(m)), k); this.aim(s + '_Calf', s + '_Foot', V().copy(line).multiplyScalar(Math.cos(l)).addScaledVector(face, Math.sin(l)), k); }
    for (const s of ['R', 'L']) { const l = [s + '_Upperarm', s + '_Forearm', s + '_Hand', 0], up = s === high ? 1 : -1; goal.set(at.x, at.y + up * this.wide, at.z).addScaledVector(out, this.post); const now = V().copy(w(s + '_Hand')); this.m.bend(l, now.lerp(goal, k));
      // the fist closes round it: the line of his knuckles along the post
      const h = B[s + '_Hand'], f1 = B[s + '_Index1'], f4 = B[s + '_Pinky1']; if (f1 && f4) { this.hold(h); const ax = V().copy(w(s + '_Hand')).sub(b.setFromMatrixPosition(B[s + '_Forearm'].matrixWorld)).normalize(), kn = V().setFromMatrixPosition(f1.matrixWorld).sub(b.setFromMatrixPosition(f4.matrixWorld)); kn.addScaledVector(ax, -kn.dot(ax)).normalize(); c.copy(UP).addScaledVector(ax, -ax.y).normalize(); if (c.dot(kn) < 0) c.negate(); const an = Math.atan2(b.crossVectors(kn, c).dot(ax), kn.dot(c)); this.spin(h, ax, an * k); } }
    if (B.L_Eye && B.R_Eye) { const h = this.hold(B.Head), eye = V().copy(w('L_Eye')).add(b.setFromMatrixPosition(B.R_Eye.matrixWorld)).multiplyScalar(.5).sub(w('Head')).normalize(), side = V().copy(w('R_Eye')).sub(b.setFromMatrixPosition(B.L_Eye.matrixWorld)).normalize(); eye.applyAxisAngle(side, -.76); const an = eye.angleTo(lead); if (an > .02) this.spin(h, b.crossVectors(eye, lead).normalize().clone(), Math.min(an, .7) * k); }   // and he looks where he is going
    for (const [o] of this.m.held) this.was.set(o, (this.was.get(o) || Q()).copy(o.quaternion));
  }
  spin(o, axis, angle) { twist.setFromAxisAngle(axis, angle); o.parent.getWorldQuaternion(own); o.quaternion.premultiply(twist.premultiply(part.copy(own).invert()).multiply(own)); o.updateWorldMatrix(false, true); }
  let(t, len = .3) { if (t >= len || !this.was.size) { this.was.clear(); return false; } const k = 1 - soft(t, 0, len); for (const [o, q] of this.was) { this.hold(o); o.quaternion.slerp(q, k); } this.g.updateWorldMatrix(true, true); return true; }
}
