import base64,json,sys,zlib
from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
rec=dict(json.loads(Path(sys.argv[1]).read_bytes())); pf=json.loads(zlib.decompress(base64.b64decode(rec['holes']))); p=dict((k,F(s))for k,s in pf['i']); z=dict(pf['e']); assert [k for k in p if k.startswith('t/')]==['t/Ylo','t/no0R','t/oldedge','t/sat3cap'];assert {k for k in z if k.startswith('t/')}=={'t/N=0','t/E=0'}; c=2*p['t/no0R']+6*p['t/sat3cap'];assert c==F(17836,323);bound=(F(pf['v'])-27720)/c;assert bound==F(47496,4459) and ceil(bound)==11
q=json.loads(zlib.decompress(base64.b64decode(rec['N0']))); pp=dict(q['i']); assert F(q['v'])==F(-799688,963759) and F(pp['t/no0'])==F(8918,963759)
vals=[ceil(F(963759*n-799688,17836))+10*n-2*comb(n,2) for n in range(1,12)];assert min(vals)==20
print('PASS N=0 weight',c,'threshold',bound,'ceil',ceil(bound),'N>=1 thresholds',vals,'whole X>=6')