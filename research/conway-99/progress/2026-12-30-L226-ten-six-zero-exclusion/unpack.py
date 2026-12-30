from pathlib import Path
import sys,base64,gzip,hashlib
code=b''.join(p.read_bytes().strip()for p in sorted(Path(__file__).parent.glob('prices0-*.b64')))
val=gzip.decompress(base64.b64decode(code,validate=True))
assert hashlib.sha256(val).hexdigest()=='6172258d7f8b2b988d0cacce1463fe8525a6f54fb710a5509b517cee0dcf80fd'
sys.stdout.buffer.write(val)
