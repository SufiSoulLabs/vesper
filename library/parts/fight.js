// What a fight between two bodies needs besides the blows themselves (those are in meet.js): seen from the side, never inside each other, a blow taken on the feet, and a light wall behind them.
// Taken out of Vesper, where each of these was paid for: painting/game.js (C.bout, struck, uStage), painting/shades.js (the spacing), painting/look.js (stage). Needs Three.js. Positions are the middle of a body, about a metre above its feet.
//   const view = new FightView({ ray }), wall = new LightWall();                 ray(from, unit direction, max) = metres of free air, as in camera.js
//   every picture, after the chase camera has placed cam and its look-at point:   view.tick(dt, cam, look, me, foe, { on, flying, floor, calm });  cam.lookAt(look);  wall.tick(dt, me, foe, on)
// Test on another body: node library/parts/check/fight.cjs 8125 picture.png
import * as THREE from 'three';
const ease = (r, dt) => 1 - Math.exp(-r * dt), mix = (a, b, k) => a + (b - a) * k, V = () => new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0), X = V(), Y = V(), Z = V();

// From behind his back he hides his own fist. This stands beside the two of them while blows fall, on the side with more room, and gives the camera back afterwards.
// on: a chain is running. flying: his opponent is on the way to a place that matters, so the view may go up to 9 m with him instead of 4.2. calm: the player asked for less motion, so nothing happens. Returns the lens to use, or 0 for your own.
export class FightView {
  constructor({ ray = () => 99, far = 3.9, lens = 42, tallLens = 58, after = .38 } = {}) { Object.assign(this, { ray, far, lens, tallLens, after }); this.k = 0; this.b = null; }
  tick(dt, cam, look, me, foe, { on = true, flying = false, floor = -1e9, calm = false } = {}) {
    if (calm) { this.b = null; this.k = 0; return 0; }
    if (on && foe && (!this.b || this.b.foe !== foe)) { const x = V().subVectors(foe, me).setY(0); if (x.lengthSq() < 1e-6) x.set(1, 0, 0); x.normalize(); const n = V().crossVectors(x, UP), near = n.dot(Z.subVectors(cam.position, me)) >= 0 ? 1 : -1, l = this.ray(me, n, 6), r = this.ray(me, Z.copy(n).negate(), 6), s = Math.min(l, 4.5) + .8 * near >= Math.min(r, 4.5) ? 1 : -1;   // the side he is on already counts for .8 m: no needless jump across
      this.b = { foe, x, n: n.multiplyScalar(s), room: s > 0 ? l : r, t: 0, r: this.b ? this.b.r : this.far, m: this.b ? this.b.m : V().addVectors(me, foe).multiplyScalar(.5) }; }
    const b = this.b; if (!b) return 0; b.t = on ? 0 : b.t + dt; const hold = b.room > 2.4 && b.t < this.after; this.k = mix(this.k, hold ? 1 : 0, ease(on ? 13 : 7, dt)); if (b.t > .3 && this.k < .01) { this.b = null; this.k = 0; return 0; }
    const goal = Y.copy(b.foe).sub(me).clampLength(0, flying ? 9 : 4.2).add(me), gap = Math.max(0, goal.distanceTo(me) - 2), tall = cam.aspect < 1;   // whoever flies away stays in the picture, and he himself is never the one who is lost
    if (hold) { b.r = mix(b.r, Math.min(b.room - .5, (this.far + Math.min(3, gap * .7)) * (tall ? 1.3 : 1)), ease(gap > .3 ? 20 : 9, dt)); b.m.lerp(X.copy(me).lerp(goal, tall ? Math.min(.5, .9 / Math.max(1, gap + 1)) : .5), ease(gap > .3 ? 26 : 12, dt)); }   // an upright phone is narrow: when they are far apart it leans towards him
    X.copy(b.m).addScaledVector(b.n, b.r).addScaledVector(b.x, -b.r * .42); X.y = Math.max(floor + .4, b.m.y + .1); Z.subVectors(X, b.m); const l = Z.length(), free = this.ray(b.m, Z.divideScalar(l), l + .3) - .3; if (free < l) X.copy(b.m).addScaledVector(Z, Math.max(.8, free));   // never behind a wall
    cam.position.lerp(X, this.k); look.lerp(b.m, this.k); if (this.k <= .02) return 0;
    const wide = Math.hypot(me.x - b.m.x, me.z - b.m.z) + .4, need = Math.atan(wide / Math.max(1, X.distanceTo(b.m)) / cam.aspect) * 114.6;   // close to a wall there is no room to step back: then the lens opens, as far as it must
    return { fov: Math.min(88, Math.max(tall ? this.tallLens : this.lens, need)), k: this.k };
  }
}

// Two bodies never stand in one place. Moves `other` away from `me`, sideways only. Call it after everybody has moved.
// striking: he is in his blow, so he is put right at once. reeling: `me` has just been hit, so the others keep off. held: `me` has somebody else in his hands, so they make room. Do not call it for the one he is holding or throwing.
export function apart(me, other, dt, { striking = false, reeling = false, held = false, body = 1.15 } = {}) {
  if (Math.abs(other.y - me.y) > 2.2) return 0; let x = other.x - me.x, z = other.z - me.z, l = Math.hypot(x, z); if (l < .001) { x = 1; z = 0; l = 1e-3; } else { x /= l; z /= l; }
  const room = held ? 3.8 : reeling ? 1.5 : body, k = Math.max(0, room - l) * (striking ? 1 : Math.min(1, dt * (held ? 7 : 16))); other.x += x * k; other.z += z * k; return k;
}

// How a body takes a blow. On the ground he stays on the ground: most blows push him back on his feet, and only a hard one lays him over. We used to throw him into the air each time, and he hung there helpless for half a second.
// from, me: positions. lead: where he faces. Returns what your clip has to show: { side: 'front' | 'back' | 'left' | 'right' (where it came from), down, time until he may move, v: his speed now }. Let v fade with slow(dt) every picture.
export function struck(from, me, lead, { hard = false, air = false, speed = 15 } = {}) {
  const d = V().subVectors(me, from).setY(0); if (d.lengthSq() < 1e-6) d.copy(lead).negate(); d.normalize(); const f = -d.dot(lead), s = -(d.x * -lead.z + d.z * lead.x), side = Math.abs(f) >= Math.abs(s) ? f > 0 ? 'front' : 'back' : s > 0 ? 'right' : 'left';
  return { side, down: hard && !air, time: air ? .5 : hard ? 1.1 : .55, v: d.multiplyScalar(speed * (air ? 1 : hard ? 1.1 : .62)).setY(air ? 11 : -2), slow(dt) { if (air) return; const k = ease(hard ? 3.2 : 4.2, dt); this.v.x *= 1 - k; this.v.z *= 1 - k; } };
}

// Black needs a light wall. Two dark figures in front of a dark house cannot be read, however good the blow is. The wall behind the two of them turns one warm colour, like the panel of a comic, from the first blow until it is over.
// Put uStage: wall.uniform into the material of whatever stands behind them, WALL_GLSL into its fragment shader, and before the end of main():  c = lightWall(c, world position, cameraPosition);  Set uStage.w to 0 while a mirror or a shadow is drawn.
export class LightWall {
  constructor() { this.uniform = { value: new THREE.Vector4(0, -999, 0, 0) }; }
  tick(dt, me, foe, on = false) { const q = this.uniform.value, far = foe ? me.distanceTo(foe) : 99, to = far < 99 ? THREE.MathUtils.clamp((15 - far) / 6, 0, 1) : 0; if (to > 0) { X.addVectors(me, foe).multiplyScalar(.5); const e = on || q.w < .02 ? 1 : ease(22, dt); q.x = mix(q.x, X.x, e); q.y = mix(q.y, X.y, e); q.z = mix(q.z, X.z, e); } q.w = mix(q.w, to, ease(to > q.w ? on ? 40 : 9 : 3, dt)); if (q.w < .004) q.w = 0; }   // on: a chain is running. It must be there with the first blow
}
export const WALL_GLSL = `uniform vec4 uStage;
float stage(vec3 w, vec3 eye){ if (uStage.w <= 0.) return 0.; vec3 a = uStage.xyz - eye, d = w - eye; float l = length(a), r = length(d), t = dot(d, a) / max(l * l, .01); if (t <= 0.) return 0.; vec3 o = d / t - a; o.y *= 1.25; return uStage.w * (1. - smoothstep(1.3, 5.2, length(o))) * smoothstep(l - 1.2, l + .8, r); }
vec3 lightWall(vec3 c, vec3 w, vec3 eye){ float s = stage(w, eye), g = dot(c, vec3(.3, .59, .11)); return mix(c, vec3(.86, .42, .31) * (.86 + .30 * smoothstep(0., .6, g)), s * .95); }   // the colour belongs to your own look. Keep it in the middle: dark bodies and a light coat must both stand out
`;
