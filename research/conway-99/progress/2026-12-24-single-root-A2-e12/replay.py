#!/usr/bin/env python3
"""Decode all frozen certificate shards and run the independent audit."""
import base64, json, pathlib, subprocess, sys, tempfile, zlib
ROOT = pathlib.Path(__file__).resolve().parent
TAGS = {"g0":(0,1,0), "g2":(2,1,0), **{f"g1a{i}":(1,4,i) for i in range(4)}}
for tag in sys.argv[1:] or TAGS:
    row, mod, sh = TAGS[tag]
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp)/"bundle.txt"
        data = json.loads((ROOT/f"{tag}.json").read_text())
        out.write_bytes(b"".join(zlib.decompress(base64.b64decode(s)) for s in data))
        subprocess.run([sys.executable,str(ROOT/"audit.py"),str(ROOT/"mother.js"),str(out),str(row),str(mod),str(sh)],check=True)
