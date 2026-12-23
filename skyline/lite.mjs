// A lighter Vesper for outlines, dash copies and phones: node lite.mjs give.glb MESHOPTIMIZER_FOLDER > hero-lite.js   (same points, fewer triangles; meshoptimizer is MIT)
import fs from 'node:fs'; import zlib from 'node:zlib'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const { MeshoptSimplifier: Z } = await import(pathToFileURL(path.resolve(process.argv[3], 'meshopt_simplifier.js')).href); await Z.ready;
const f = fs.readFileSync(process.argv[2]), n = f.readUInt32LE(12), g = JSON.parse(f.subarray(20, 20 + n)), bin = f.subarray(28 + n);
const read = i => { const a = g.accessors[i], v = g.bufferViews[a.bufferView], T = { 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }[a.componentType], k = { SCALAR: 1, VEC3: 3 }[a.type], o = (v.byteOffset || 0) + (a.byteOffset || 0); if (v.byteStride && v.byteStride !== k * T.BYTES_PER_ELEMENT) throw Error('interleaved'); return new T(bin.buffer.slice(bin.byteOffset + o, bin.byteOffset + o + a.count * k * T.BYTES_PER_ELEMENT)); };
const prim = g.meshes.flatMap(m => m.primitives).find(p => p.attributes.COLOR_0 !== undefined), pos = read(prim.attributes.POSITION), ix = new Uint32Array(read(prim.indices));
const [out, err] = Z.simplify(ix, pos, 3, Math.floor(ix.length * .28 / 3) * 3, .004, ['Permissive']);
console.error(`triangles ${ix.length / 3} -> ${out.length / 3}, points ${pos.length / 3}, error ${err}`);
console.log(`export const LITE = "${zlib.gzipSync(Buffer.from(out.buffer, out.byteOffset, out.byteLength), { level: 9 }).toString('base64')}";`);
