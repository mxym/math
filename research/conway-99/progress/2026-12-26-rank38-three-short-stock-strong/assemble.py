from pathlib import Path
from base64 import b64decode
from gzip import decompress
from hashlib import sha256
p=Path(__file__).resolve().parent
data=decompress(b64decode(b''.join((p/f'cases.part{i:02}').read_bytes() for i in range(2))))
assert sha256(data).hexdigest()=='9e231cf2e503e82cb5c3d7b712509095514b33e73e85e35e217334ada085e760'
(p/'cases.json').write_bytes(data)
print('PASS exact cases.json hash')
