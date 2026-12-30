from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
import runpy,sys,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:]; e=runpy.run_path(str(src))
S,E,N,N2,J,T,o,r,k,put=[e[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
fano=e['old']['Fa']; raw=e['old']['ar']['C028']
one=lambda x:r['nonneg'+str(('C',x))]
C236=sum((one(x)for x in ((-3,39,-1),(-2,36,1),(-2,36,0),(-2,36,-1),(-1,23,1))),0*o)
Z=C236-693*o-17*S;L339=e['old']['ar']['C339']-231*o-22*J-S-E
goals={'d17':(150,27,'minusZ',-Z,-374,165),'d16':(150,28,'joint6',-Z-6*L339,-719,155),'250':(250,28,'minusJ',-J,-25,171)}
for tag,(b,lowdim,nm,obj,it,nt)in goals.items():
 z=json.loads((P/(tag+'.json')).read_text());assert(z['allow'],z['goal'])==('kw',nm)
 L=F(z['floor']);assert ceil(L)==it
 total=L*o;seen=set()
 for t,key,m in z['terms']:
  assert t in ('i','e')and(t,key)not in seen;seen.add((t,key));q=F(m);assert q and(t=='e' or q>0)
  if key=='equF1':assert t=='i';x=o-fano
  elif key=='Jtarget':assert t=='e';x=J-26*o
  elif key=='uniq28':assert t=='i';x=raw-12*S+2*E-2*b*o
  elif key.startswith('unused/'):
   kn=key.split('/')[1];v=3 if kn in ('kw6n','kw6b') else 6 if kn=='cspu' else int(kn[3:])*(int(kn[3:])+1) if kn.startswith('cbl')else None
   assert t=='i'and v is not None;x=r[kn]-v*b*o
  elif key=='nativeEP':assert t=='i';x=S-E
  elif key.startswith('scheme/'):
   _,i,d,h=key.split('/');assert t=='i'and lowdim<=int(d)<=30;x=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   assert t=='i';j=int(key.split('/')[1]);x=N2-(2*j+1)*N+j*(j+1)*o
  elif key=='atleast14':assert t=='i';x=J-14*o
  else:x=(k if t=='e'else r)[key]
  total+=q*x
 assert len(seen)==nt and len(total)==221 and total==obj
 print('PASS',b,nm,it,nt,flush=True)
assert ceil(F(99*comb(5,2)+(26*22-99*5)*5-comb(26,2),7))==150
f=runpy.run_path(str(P/'spectrum.py'))['lower']
for d,k0,upper,low,cc in ((16,2,779,786,93948),(17,0,410,445,107162)):
 rows=[f(26,325-q,d,k0,400)for q in range(150,250)]
 assert all(c and lo>upper for lo,c in rows)
 assert min(x[0]for x in rows)==low and sum(x[1]for x in rows)==cc
 print('PASS d=%d k=%d; 100 integer q, %d Perron cells, lower %d > upper %d'%(d,k0,cc,low,upper))
print('PASS both native dimensions at J=26; no kw J=26; 491 exact source terms.',flush=True)

