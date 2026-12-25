// The beat of the game: rules run in equal steps, pictures run as often as the screen allows, and sharpness looks after itself.
//   const loop = makeLoop({ gl, step: dt => rules, draw: (dt, part) => picture, size: () => camera and passes, seconds: 1/60 });  await loop.start();
// part (0 to 1) is how far this picture is between two steps: draw moving things at old + (new - old) * part, or they stutter.
import { makeSharp } from './sharp.js';
export function makeLoop({ gl, step, draw, size = () => {}, seconds = 1 / 60, most = Math.min(devicePixelRatio || 1, 2) }) {
  const touch = matchMedia('(pointer: coarse)').matches, sharp = makeSharp(touch ? Math.min(1.5, most) : most, touch ? { start: 1, cool: true } : { low: Math.min(.75, most), step: .25 }); let past = 0, left = 0, stop = 0, speed = 1, frames = 0, time = 0;
  const fit = () => { gl.setPixelRatio(sharp.now); gl.setSize(innerWidth, innerHeight); size(innerWidth, innerHeight, sharp.now); };
  function frame(now) {
    requestAnimationFrame(frame); if (!sharp.due(now)) return; const gap = Math.max(0, (now - past) / 1000), dt = Math.min(gap, .1); past = now; frames++;   // after a pause, carry on. Do not catch up
    if (stop > 0) stop -= dt; else { left += dt * speed; while (left >= seconds) { left -= seconds; time += seconds; step(seconds); if (stop > 0) { left = 0; break; } } }
    draw(dt, left / seconds); if (frames > 120 && sharp.tick(gap)) fit();
  }
  addEventListener('resize', fit);
  return { fit, freeze(s) { stop = Math.max(stop, s); }, slow(v) { speed = v; }, get now() { return { frames, time, sharp: sharp.now }; },   // freeze: a blow lands. slow(.3): a big moment, slow(1) to end it
    async start() { fit(); const beat = () => new Promise(requestAnimationFrame), gaps = []; let a = await beat(); for (let i = 0; i < 14; i++) { const b = await beat(); gaps.push((b - a) / 1000); a = b; } sharp.idle(gaps); past = await beat(); requestAnimationFrame(frame); } };   // the pace of an empty page tells a phone that saves power from one that struggles
}
