from pathlib import Path
from base64 import b64decode
from hashlib import sha256
from gzip import decompress
p=Path(__file__).resolve().parent
z=decompress(b64decode(''.join((p/('cases.part%02d'%i)).read_text().strip() for i in range(2)),validate=True))
assert sha256(z).hexdigest()=='2cf6a6110633b838c03dcbe43816d72f4ba891d8a04e91fa6b5f6027fff55288'
(p/'cases.json').write_bytes(z)
print('PASS',len(z))
