// Close the page, come back, carry on. One small record under one name; a page that may not keep anything simply starts from the beginning.
//   const save = makeKeep('my-game', 1, s => s.level >= 0);   save.put({ level: 2, at: [1, 2] });   const old = save.get();   // null when there is nothing worth offering
// Keep choices and progress, never half a fight: begin a cut-off scene again. Write after each finished thing and when the page is hidden. Clear it at the ending.
// The record changed shape? Raise the number: an old one is left alone and not misread. Worked example: painting/keep.js, with pack and unpack in painting/shades.js.
export function makeKeep(name, version = 1, good = () => true) {
  return {
    get() { try { const s = JSON.parse(localStorage.getItem(name)); return s && s.v === version && good(s.data) ? s.data : null; } catch { return null; } },
    put(data) { try { localStorage.setItem(name, JSON.stringify({ v: version, data })); return true; } catch { return false; } },
    clear() { try { localStorage.removeItem(name); } catch {} },
  };
}
