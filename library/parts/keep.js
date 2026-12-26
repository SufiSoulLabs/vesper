// Close the page, come back, carry on. One small record under one name; a page that may not keep anything simply starts from the beginning.
//   const save = makeKeep('my-game', 1, s => s.level >= 0);   save.put({ level: 2, at: [1, 2] });   const old = save.get();   // null when there is nothing worth offering
// Keep choices and progress, never half a fight: begin a cut-off scene again. Write after each finished thing and when the page is hidden. Clear it at the ending.
// The record changed shape? Raise the number: an old one is left alone and not misread. Worked example: painting/keep.js, with pack and unpack in painting/shades.js.
// Something new each real day, without a server: `today()` is the number of the day where the player is, `ofDay(list, today())` picks the same thing all day. Worked example: painting/home.js, a lantern on another roof every evening.
export const today = (d = new Date()) => Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / 864e5);
export const ofDay = (list, day, salt = 0) => { const q = Math.sin((day + salt * 57) * 127.1 + 11.7) * 43758.5453; return list[Math.floor((q - Math.floor(q)) * list.length)]; };
export function makeKeep(name, version = 1, good = () => true) {
  return {
    get() { try { const s = JSON.parse(localStorage.getItem(name)); return s && s.v === version && good(s.data) ? s.data : null; } catch { return null; } },
    put(data) { try { localStorage.setItem(name, JSON.stringify({ v: version, data })); return true; } catch { return false; } },
    clear() { try { localStorage.removeItem(name); } catch {} },
  };
}
