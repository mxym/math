from pathlib import Path
import sys,base64,gzip,hashlib
code=b''.join(p.read_bytes().strip()for p in sorted(Path(__file__).parent.glob('suite-*.b64')))
val=gzip.decompress(base64.b64decode(code,validate=True))
assert hashlib.sha256(val).hexdigest()=='c5f0f65dbf0139603d33d2feeace5ba177381e8a267c6b636087e29e0232ebd4'
sys.stdout.buffer.write(val)
