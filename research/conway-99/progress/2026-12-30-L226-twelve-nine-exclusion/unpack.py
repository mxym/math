from pathlib import Path
import sys,base64,gzip,hashlib
code=b''.join(p.read_bytes().strip()for p in sorted(Path(__file__).parent.glob('price-*.b64')))
val=gzip.decompress(base64.b64decode(code,validate=True))
assert hashlib.sha256(val).hexdigest()=='6f64ce980513cbb58f8e36a14df3732a4c860176c33dd48ecdd04ca9ff45b303'
sys.stdout.buffer.write(val)
