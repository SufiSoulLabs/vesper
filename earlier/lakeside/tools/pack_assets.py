"""Packs the built .glb files into assets.json: python pack_assets.py <glb folder>"""
import base64, json, pathlib, sys
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).parent.parent/'assets.json'
out.write_text(json.dumps({p.stem: base64.b64encode(p.read_bytes()).decode() for p in sorted(src.glob('*.glb'))}, indent=0))
print(out, out.stat().st_size)
