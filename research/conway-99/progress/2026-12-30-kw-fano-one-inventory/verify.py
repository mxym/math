from pathlib import Path
from fractions import Fraction as F
from math import ceil
import json,runpy,sys,base64,gzip
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:];e=runpy.run_path(str(src))
S,E,N,U,J,T,o,r,k,put=[e[x]for x in ('S','E','N','U','J','T','o','r','k','put')];fano=e['old']['Fa']
rates={29:[1866,-2394,-12,-31],28:[1866,-2222,-10,-30],27:[1894,-2061,-8,-28,64407]}
Z=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True) for f in sorted(P.glob('prices-*.b64')))))
count=0
for dim,ends in rates.items():
 for goal,objective,end in zip(['N','hiN','minusS0','minusJ','T'],[N,-N,-S,-J,T],ends):
  z=Z.pop(f'{dim}/{goal}');assert (z['allow'],z['goal'])==('kw',goal);L=F(z['floor']);assert ceil(L)==end
  acc=L*o;seen=set()
  for t,key,m in z['terms']:
   assert t in ('i','e')and (t,key) not in seen;seen.add((t,key));w=F(m);assert w and (t=='e' or w>0)
   if key=='pairF1':assert t=='i';v=o-fano
   elif key=='nativeEP':assert t=='i';v=S-E
   elif key.startswith('scheme/'):
    _,i,d,h=key.split('/');assert t=='i' and dim<=int(d)<=30;v=put(int(i),int(h),int(d))
   elif key.startswith('tg/'):
    assert t=='i';b=int(key.split('/')[1]);v=U-(2*b+1)*N+b*(b+1)*o
   elif key=='atleast14':assert t=='i';v=J-14*o
   else:v=(k if t=='e' else r)[key]
   acc+=w*v
  assert len(acc)==221 and acc==objective;count+=len(seen)
  print('PASS',dim,goal,end,len(seen),flush=True)
assert not Z
print('PASS all thirteen original-coordinate identities;',count,'terms',flush=True)
