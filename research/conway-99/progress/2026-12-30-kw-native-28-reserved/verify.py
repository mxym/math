from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
import runpy,sys,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:]; e=runpy.run_path(str(src))
S,E,N,N2,J,T,o,r,k,put=[e[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
fano=e['old']['Fa']; raw=e['old']['ar']['C028']
z=json.loads((P/'j29.json').read_text());assert (z['allow'],z['goal'])==('kw','minusJ')
L=F(z['floor']);assert ceil(L)==-28
total=L*o;seen=set()
for t,key,m in z['terms']:
 assert t in ('i','e') and (t,key)not in seen;seen.add((t,key));q=F(m);assert q and (t=='e' or q>0)
 if key=='equF1':assert t=='i';x=o-fano
 elif key=='uniq28':assert t=='i';x=raw-12*S+2*E-384*o
 elif key=='unused/cbl5':assert t=='i';x=r['cbl5']-30*192*o
 elif key=='unused/kw6b':assert t=='i';x=r['kw6b']-3*192*o
 elif key=='nativeEP':assert t=='i';x=S-E
 elif key.startswith('scheme/'):
  _,i,d,h=key.split('/');assert t=='i' and 28<=int(d)<=30;x=put(int(i),int(h),int(d))
 elif key.startswith('tg/'):
  assert t=='i';j=int(key.split('/')[1]);x=N2-(2*j+1)*N+j*(j+1)*o
 elif key=='atleast14':assert t=='i';x=J-14*o
 else:x=(k if t=='e' else r)[key]
 total+=q*x
assert len(seen)==162 and len(total)==221 and total==-J
assert {('i','uniq28'),('i','unused/cbl5'),('i','unused/kw6b')}<=seen
a,b=divmod(22*29,99);h=(99-b)*comb(a,2)+b*comb(a+1,2)
assert (a,b,h,ceil(F(h-comb(29,2),7)))==(6,44,1749,192)
for t in range(7): assert (t-5)*(t-6)>=0 and comb(t,2)<=15
assert (0-5)*(0-6)==30
print('PASS 192 reserved genuine native 028s; direct 162-term original price J<=28.851946; no kw J=29.')
