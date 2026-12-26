from pathlib import Path
from base64 import b64decode
from gzip import decompress
from hashlib import sha256
p=Path(__file__).resolve().parent
data=decompress(b64decode(b''.join((p/f'cases.part{i:02}').read_bytes() for i in range(3))))
assert sha256(data).hexdigest()=='f5cbabdd681ff93d94c39b255f4bef595db9781d4ad2d754ac45b8e5729df506'
(p/'cases.json').write_bytes(data)
print('PASS exact cases.json hash')
