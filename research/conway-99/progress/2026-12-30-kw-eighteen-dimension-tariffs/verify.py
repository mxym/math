from pathlib import Path
from fractions import Fraction as F
from math import ceil
import runpy,sys,base64,gzip,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:];A=runpy.run_path(str(src))
S,E,N,U,J,T,o,r,k,put=[A[x]for x in ('S','E','N','U','J','T','o','r','k','put')]
expected={29:[18,-2411,58816,-32,-14],28:[20,-2238,61026,-31,-12],27:[22,-2076,64336,-29,-10]}
allz=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))));num=0
for dim,result in expected.items():
 for lab,goal,cut in zip(['J','hiN','T','minusJ','minusS0'],[J,-N,T,-J,-S],result):
  z=allz.pop(f'{dim}/{lab}');assert (z['goal'],z['allow'])==(lab,'kw');y=F(z['floor']);assert ceil(y)==cut;out=y*o;seen=set()
  for t,key,m in z['terms']:
   assert (t,key)not in seen;seen.add((t,key));w=F(m);assert w and(t=='e'or(t=='i'and w>0))
   if key=='nativeEP':assert t=='i';v=S-E
   elif key.startswith('scheme/'):
    _,i,d,h=key.split('/');assert t=='i'and dim<=int(d)<=30;v=put(int(i),int(h),int(d))
   elif key.startswith('tg/'):
    assert t=='i';b=int(key.split('/')[1]);v=U-(2*b+1)*N+b*(b+1)*o
   elif key=='atleast14':assert t=='i';v=J-14*o
   else:v=(k if t=='e'else r)[key]
   out+=w*v
  assert out==goal and len(out)==221;num+=len(seen);print('PASS',dim,lab,cut,len(seen),flush=True)
assert not allz;print('PASS 15 exact original-coordinate prices;',num,'terms',flush=True)
