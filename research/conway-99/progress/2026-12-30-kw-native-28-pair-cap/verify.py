from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
import runpy,sys,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:]; e=runpy.run_path(str(src))
S,E,N,N2,J,T,o,r,k,put=[e[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
fano=e['old']['Fa']; raw=e['old']['ar']['C028']
z=json.loads((P/'j30.json').read_text());assert (z['allow'],z['goal'])==('kw','minusC028')
L=F(z['floor']);assert ceil(L)==-370
total=L*o;seen=set()
for t,key,m in z['terms']:
 assert t in ('i','e') and (t,key)not in seen;seen.add((t,key));q=F(m);assert q and (t=='e' or q>0)
 if key=='equF1':assert t=='i';x=o-fano
 elif key=='Jtarget':assert t=='e';x=J-30*o
 elif key=='nativeEP':assert t=='i';x=S-E
 elif key.startswith('scheme/'):
  _,i,d,h=key.split('/');assert t=='i' and 28<=int(d)<=30;x=put(int(i),int(h),int(d))
 elif key.startswith('tg/'):
  assert t=='i';j=int(key.split('/')[1]);x=N2-(2*j+1)*N+j*(j+1)*o
 elif key=='atleast14':assert t=='i';x=J-14*o
 else:x=(k if t=='e' else r)[key]
 total+=q*x
assert len(seen)==160 and len(total)==221 and total==-raw
b,r=divmod(22*30,99);low=(99-r)*comb(b,2)+r*comb(b+1,2);Q=ceil(F(low-comb(30,2),7))
assert (b,r,low,Q)==(6,66,1881,207) and 2*Q>370
print('PASS original 221-coordinate upper price, 160 terms; C028<=370, integer intersection stock forces >=414. No kw J=30.')
