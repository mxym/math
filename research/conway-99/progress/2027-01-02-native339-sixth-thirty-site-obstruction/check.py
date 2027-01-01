"""Apply the hash-pinned thirty-site certificate checker to further frame types."""
from pathlib import Path
import sys,hashlib,json,base64,gzip
if not __debug__:raise RuntimeError("enable Python checks")
here=Path(__file__).resolve().parent
checks=(Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2027-01-02-native339-first-thirty-site-obstruction').resolve()
seven=Path(sys.argv[2]) if len(sys.argv)>2 else here.parent/'2027-01-02-native339-seven-frames'
for f,digest in [('verify.py','b9b59eb3340fc9ef2fbdc046914a8f2a15fc590911212717e401d2c2af168d1a'),('rebuild.py','048b016442c0433dcab96f18efefdc07ef3c4bc29ef34f7df801fec0a16b3bc4')]:
 assert hashlib.sha256((checks/f).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(checks))
import verify as checker
checker.rebuild.start(seven)
goals={385: (3956, '4d900df7b3328cd93789d1375a320caef7d17a6bf93de7dc5026f8379f36d7e0')}
total=0
for i,(n,digest) in goals.items():
 raw=gzip.decompress(base64.b64decode(''.join(x.read_text().strip() for x in sorted(here.glob(f'proof-{i}-*.b64'))),validate=True))
 assert hashlib.sha256(raw).hexdigest()==digest
 assert checker.run(i,json.loads(raw))==n
 total+=n
print("PASS: excluded",list(goals),"with",total,"induced graphs, no remaining board.")

