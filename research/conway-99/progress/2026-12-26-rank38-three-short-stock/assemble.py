from pathlib import Path
from base64 import b64decode
from gzip import decompress
from hashlib import sha256
p=Path(__file__).resolve().parent
data=decompress(b64decode((p/'cases.part00').read_bytes()))
assert sha256(data).hexdigest()=='6f55bc18ce51f4ce836966f9adf231ffc2ec7684714323745cdbe7a787298d60'
(p/'cases.json').write_bytes(data)
print('PASS exact cases.json hash')
