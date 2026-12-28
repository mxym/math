from pathlib import Path
import base64,gzip,hashlib
p=Path(__file__).resolve().parent
s=b"".join(x.read_bytes() for x in sorted(p.glob("prices-*.b64")))
b=gzip.decompress(base64.b64decode(s))
assert hashlib.sha256(b).hexdigest()=="adadad3df58326f5476778c982adb0d107b481e9baedbd7937de45b78802880a"
(p/"prices.json").write_bytes(b)
print("PASS restored",len(b),"bytes")
