"""How large his head is, set in the finished file: python3 head.py hero.glb .91
The scan's own head makes a body about 6.4 heads tall. .91 is about 7 (the owner's choice for Vesper, 26 December 2026), .85 about 7.5. Hair, face and ears go with it."""
import json, struct, sys
path, size = sys.argv[1], float(sys.argv[2]); b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); rest = b[20 + n:]
i = next(i for i, x in enumerate(g['nodes']) if x.get('name') == 'Head'); g['nodes'][i]['scale'] = [size] * 3
for a in g['animations']: a['channels'] = [c for c in a['channels'] if (c['target']['node'], c['target']['path']) != (i, 'scale') and not g['nodes'][c['target']['node']].get('name', '').endswith('_Eye')]      # no move may set it back
j = json.dumps(g, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(path, 'wb').write(b[:8] + struct.pack('<I', 20 + len(j) + len(rest)) + struct.pack('<I', len(j)) + b[16:20] + j + rest)
