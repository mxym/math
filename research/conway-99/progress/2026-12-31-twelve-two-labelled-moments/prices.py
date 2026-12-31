from pathlib import Path
import hashlib,gzip,base64,json
def get():
 h=Path(__file__).resolve().parent; b=base64.b64decode(b"".join((h/("moment-%02d.b64"%i)).read_bytes().strip()for i in range(5)),validate=True)
 assert hashlib.sha256(b).hexdigest()=="feed531d0ca05d586003c11159fa5c3b23d9561184d45e69fbad473c64602860"
 a=gzip.decompress(b);assert hashlib.sha256(a).hexdigest()=="7e1f9a3d49c23b8877628e4dac93c885bb1483b83bb1715f0435c629e98683c1"
 return json.loads(a)
