// Keys, mouse and touch, all read the same way. It draws its own touch stick and buttons.
//   const input = makeInput({ area: canvas, keys: { Space: 'jump', KeyE: 'use' }, buttons: [{ id: 'jump', label: 'JUMP' }], onLook: (dx, dy) => cam.turn(dx, dy) });
//   every step: input.move() -> { x: right, y: forward }, input.held.jump, and input.take('jump') is true once per press
// A press is kept until something takes it, so a quick tap between two steps is never lost. Set input.on = false behind menus.
const MOVE = { KeyW: 'up', ArrowUp: 'up', KeyS: 'down', ArrowDown: 'down', KeyA: 'left', ArrowLeft: 'left', KeyD: 'right', ArrowRight: 'right' };
export function makeInput({ area, keys = {}, buttons = [], onLook = () => {}, capture = true, speed = { mouse: .0026, touch: .0062 }, touch = matchMedia('(pointer: coarse)').matches }) {
  const map = { ...MOVE, ...keys }, held = {}, hit = {}, stick = { x: 0, y: 0 }; let on = true, drag = false, jumped = 0, left = null, right = null, knob = null;
  const press = k => { if (!held[k]) hit[k] = performance.now(); held[k] = true; }, lift = k => { held[k] = false; };
  const clear = () => { for (const k in held) held[k] = false; for (const k in hit) hit[k] = 0; left = right = null; stick.x = stick.y = 0; place(); };
  const look = (dx, dy, k) => { if (on && (dx || dy)) onLook(dx * k, dy * k); }, place = () => { if (knob) knob.style.transform = `translate(${stick.x * 40}px,${stick.y * 40}px)`; };
  addEventListener('keydown', e => { const k = map[e.code]; if (!on || !k || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); if (!e.repeat) press(k); });
  addEventListener('keyup', e => { if (map[e.code]) lift(map[e.code]); }); addEventListener('blur', clear);                                                    // a key let go in another window is never heard here
  area.addEventListener('mousedown', () => { if (!on || touch) return; drag = true; if (capture && document.pointerLockElement !== area) try { area.requestPointerLock()?.catch?.(() => {}); } catch {} });
  addEventListener('mouseup', () => { drag = false; }); document.addEventListener('pointerlockchange', () => { jumped = performance.now(); });                 // browsers report a false jump as they capture the mouse
  addEventListener('mousemove', e => { if (performance.now() - jumped < 200 || Math.abs(e.movementX) + Math.abs(e.movementY) > 320) return; if (drag || document.pointerLockElement === area) look(e.movementX, e.movementY, speed.mouse); });
  area.addEventListener('touchstart', e => { e.preventDefault(); if (!on) return; for (const t of e.changedTouches) { const f = { id: t.identifier, x: t.clientX, y: t.clientY }; if (t.clientX < innerWidth * .45 && !left) left = f; else if (!right) right = f; } }, { passive: false });
  area.addEventListener('touchmove', e => { e.preventDefault(); for (const t of e.changedTouches) {
    if (left?.id === t.identifier) { const x = (t.clientX - left.x) / 46, y = (t.clientY - left.y) / 46, l = Math.max(1, Math.hypot(x, y)); stick.x = x / l; stick.y = y / l; place(); }
    if (right?.id === t.identifier) { look(t.clientX - right.x, t.clientY - right.y, speed.touch); right.x = t.clientX; right.y = t.clientY; } } }, { passive: false });
  for (const n of ['touchend', 'touchcancel']) area.addEventListener(n, e => { for (const t of e.changedTouches) { if (left?.id === t.identifier) { left = null; stick.x = stick.y = 0; place(); } if (right?.id === t.identifier) right = null; } });
  if (touch) {                                                          // plain on purpose: restyle .pad-stick and .pad-button to suit the game
    const css = document.createElement('style'); css.textContent = `.pad-stick{position:fixed;left:calc(24px + env(safe-area-inset-left));bottom:calc(24px + env(safe-area-inset-bottom));width:144px;height:144px;border:3px solid #fff8;border-radius:50%;pointer-events:none}.pad-stick i{position:absolute;inset:42px;border-radius:50%;background:#fffc}.pad-button{position:fixed;width:108px;height:108px;border-radius:50%;border:3px solid #fff8;background:#0009;color:#fff;font:700 20px system-ui;touch-action:none;user-select:none;-webkit-user-select:none}.pad-button.on{background:#fff;color:#000}`;
    document.head.prepend(css); const s = document.createElement('div'); s.className = 'pad-stick'; knob = s.appendChild(document.createElement('i')); document.body.append(s);
    buttons.forEach((b, i) => { const q = document.createElement('button'); q.className = 'pad-button'; q.id = 'pad-' + b.id; q.textContent = b.label; q.style.right = `calc(${20 + (i >> 1) * 120}px + env(safe-area-inset-right))`; q.style.bottom = `calc(${20 + (i % 2) * 120 + (i >> 1) * 14}px + env(safe-area-inset-bottom))`; document.body.append(q);
      q.addEventListener('pointerdown', e => { e.preventDefault(); if (!on) return; try { q.setPointerCapture(e.pointerId); } catch {} q.classList.add('on'); press(b.id); }); for (const n of ['pointerup', 'pointercancel']) q.addEventListener(n, () => { q.classList.remove('on'); lift(b.id); }); });
  }
  return { held, touch, get on() { return on; }, set on(v) { on = v; clear(); },
    take(k, fresh = 150) { const t = hit[k]; if (!t) return false; if (performance.now() - t > fresh) { hit[k] = 0; return false; } hit[k] = 0; return true; },   // fresh: how long an early press still counts, in ms. Only call it when the action is possible
    move() { let x = stick.x + (held.right ? 1 : 0) - (held.left ? 1 : 0), y = -stick.y + (held.up ? 1 : 0) - (held.down ? 1 : 0); const l = Math.max(1, Math.hypot(x, y)); return { x: x / l, y: y / l }; } };
}
