from fractions import Fraction as F
from pathlib import Path
from math import ceil,comb
import runpy,sys,json
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else P.parent/'2026-12-30-kw-native-edge-j17'/'verify.py'
sys.argv=[str(src)]+sys.argv[2:]; e=runpy.run_path(str(src))
S,E,N,N2,J,T,o,r,k,put=[e[x] for x in ('S','E','N','U','J','T','o','r','k','put')]
fano=e['old']['Fa']; raw=e['old']['ar']['C028']
A339=e['old']['ar']['C339']
goals={177:('minusC339',-A339,-895,148),195:('triU',231*o+22*J+S+E-A339,-17,161),205:('triU',231*o+22*J+S+E-A339,-4,146),210:('minusJ',-J,-27,162)}
for b,(nm,obj,it,nt) in goals.items():
 z=json.loads((P/(str(b)+'.json')).read_text());assert(z['allow'],z['goal'])==('kw',nm)
 L=F(z['floor']);assert ceil(L)==it
 total=L*o;seen=set()
 for t,key,m in z['terms']:
  assert t in ('i','e')and(t,key)not in seen;seen.add((t,key));q=F(m);assert q and(t=='e' or q>0)
  if key=='equF1':assert t=='i';x=o-fano
  elif key=='Jtarget':assert t=='e';x=J-28*o
  elif key=='uniq28':assert t=='i';x=raw-12*S+2*E-2*b*o
  elif key.startswith('unused/'):
   kn=key.split('/')[1];v=3 if kn in ('kw6n','kw6b') else 6 if kn=='cspu' else int(kn[3:])*(int(kn[3:])+1) if kn.startswith('cbl')else None
   assert t=='i'and v is not None;x=r[kn]-v*b*o
  elif key=='nativeEP':assert t=='i';x=S-E
  elif key.startswith('scheme/'):
   _,i,d,h=key.split('/');assert t=='i'and 28<=int(d)<=30;x=put(int(i),int(h),int(d))
  elif key.startswith('tg/'):
   assert t=='i';j=int(key.split('/')[1]);x=N2-(2*j+1)*N+j*(j+1)*o
  elif key=='atleast14':assert t=='i';x=J-14*o
  else:x=(k if t=='e'else r)[key]
  total+=q*x
 assert len(seen)==nt and len(total)==221 and total==obj
 print('PASS',b,nm,it,nt,flush=True)
q0=ceil(F(99*comb(6,2)+(28*22-99*6)*6-comb(28,2),7));assert q0==177
rows={}
for q in range(q0,210):
 p=comb(28,2)-q;v=F(p,14);s=2*p-v*v-40
 assert 16*s<16*144+(v+8)**2
 low=ceil((v**3+80-15*s+F(153,4)*(v+20)-27*17)/6)
 L=4 if q>=205 else 17 if q>=195 else 895-231-22*28
 X=L+4;up=X+4*(3*X//8)
 assert low>up
 qg=205 if q>=205 else 195 if q>=195 else 177
 rows.setdefault(qg,[]).append((up,low))
assert [(i,len(a),max(t[0]for t in a),min(t[1]for t in a))for i,a in rows.items()]==[(177,18,128,139),(195,10,49,80),(205,5,20,54)]
print('PASS all 33 integer eight-pair populations: upper/lower triangle counts (128,139),(49,80),(20,54). No kw J=28.')
