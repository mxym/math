"""No zero pair can pay on both of its shared edges (both true-125/no230 fourth supports)."""
from pathlib import Path
import json,gzip,base64,hashlib
src=Path(__file__).with_name('double3_price.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='acc3f07e59c7ede1ecd7ec2d60078612cef8e4361bdb044d817fb91066c9447d'
exec(src.decode().split("pp=Path(sys.argv[1])")[0])
rec=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('z-opposite-prices.b64').read_bytes())))
used=set();out=Counter();xct=ncase=0
for x,y in product(repsZ,repeat=2):
 p,u,m,n=x;a,b,c,d=y
 if not sing(m,n) or not sing(c,d):continue
 xf,yf=sing(p,u);xg,yg=sing(a,b);bf,cf=sing(m,n);bg,cg=sing(c,d)
 for j,w in enumerate(((bf,bg),(cf,cg))):
  # Opposite directions of the first arrow are captured by ordered x,y.
  req=[(xf,yg),w];z=[]
  assert solve(x,(a,b,d,c),req,one=False,collect=z)==len(z)==len(set(z))
  ncase+=1;xct+=len(z)
  if z:out+=shell(x,y,z,j,rec,used)
assert ncase==162 and xct==540 and out=={'empty':274,'strict':266} and used==set(rec) and len(used)==266
print('PASS zero pair can only pay on one common edge: 162 opposite-anchor cases, 540 boards, 274 empty + 266 strictly separated.')
