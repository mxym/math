from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys,runpy,json
P=Path(__file__).resolve().parent;S=runpy.run_path(str(P/'source.py'))
from pathlib import Path
import runpy,tarfile,json,gzip,itertools
from collections import Counter

def atomterms():
 canon=S['canon']
 atlas=S['raw']
 ids={(ty,cc,tuple(code)):i for i,row in enumerate(atlas) if isinstance(row,list) for ty,cc,code in [row]}
 masks=[set(),{(0,1)},{(0,1),(1,2)},set(itertools.combinations(range(3),2))]
 def chart(q,n,k,sg):
  v=Counter()
  for i,fac in ([(0,1 if k==0 else 99)] if k<2 else enumerate([4158,693] if k==2 else [98406,49896,8316,231])):
   for word in (itertools.product(range(-3,4),repeat=2) if k==0 else itertools.product(sg,range(-3,4))if k==1 else itertools.product(sg,repeat=k)):
    j=ids.get((i if k<3 else 'T%d'%i,'C',tuple(canon(q,n,masks[i],word))))
    if j is not None:v[j]+=fac
  return v
 H=[chart(0,28,i,(-2,2))for i in range(4)]
 M=[chart(1,37,i,(-2,2))for i in range(4)]
 P2=chart(1,37,2,(2,));S3=chart(1,37,3,(-2,))
 def combine(items):
  v=Counter()
  for t,z in items:
   for i,x in z.items():v[i]+=t*x
  return {i:x for i,x in v.items()if x}
 return {'physical137':combine([(1,M[0]),(-1,M[1]),(1,M[2]),(-1,M[3]),(1,P2),(3,S3)]),'physical028':combine([(1,M[0]),(-14,H[0]),(14,H[1]),(-14,H[2]),(14,H[3])])}

from itertools import combinations as c2
from functools import lru_cache
def trees(n):
 yield [(i,i+1)for i in range(n-1)]
 for a in range(1,n):
  for b in range(a,n):
   c=n-1-a-b
   if c<b or sum(F(1,i+1)for i in(a,b,c))<=1:continue
   es=[];u=0
   for arm in(a,b,c):
    v=0
    for j in range(arm):u+=1;es.append((v,u));v=u
   yield es
def induced2(es):
 E={frozenset(e)for e in es}
 return sum(not(set(a)&set(b))and all(frozenset((x,y))not in E for x in a for y in b)for a,b in c2(es,2))
prof={n:{(len(es),induced2(es))for es in trees(n)}for n in range(1,19)}
@lru_cache(None)
def forest(n,m):
 if not n:return {(0,0)}
 return {(a+c,b+d+a*c)for t in range(m,n+1)for a,b in prof[t]for c,d in forest(n-t,t)}
deficit=[max(e-i for e,i in forest(n,1)) for n in range(19)]
assert deficit==[0,0,1,2,3]+[4]*14
setup=S['matrices'](True);rr,kk,o,L,D,N,ar,T,Fa,g,a,b,x,v=setup
assert 'B0'not in kk
r,k,N,J,nn,*_=S['support'](setup,'acdgkluvw',True)
assert not any(z.startswith(('abs/','zeroB/')) for z in k) and not any(z.startswith(('positive/','active/'))for z in r)
for nm,ids in atomterms().items():r[nm]=sum((fac*r['atom'+str(i)]for i,fac in ids.items()),0*o)
B=ar['G337'];H=ar['C028']/2;A=ar['C042']/2;s=ar['C123']-99*o;E=693*r['atom770'];U=H-6*s+E
k['noN']=N
r['T31']=T-31*o;r['E0S']=s-E;r['Snnpos']=344*(ar['W123']-ar['C123'])-14*Fa;r['active-star']=2772*o-8*D-g
total=0;table={}
for (lo,hi,fmax)in [(0,5,54),(6,11,54),(12,15,54),(16,17,6)]:
 R=dict(r)
 R['Jlo']=J-lo*o;R['Jhi']=hi*o-J;R['flo']=Fa-3*o;R['fhi']=fmax*o-Fa
 R['Dwelch/'+str(lo)]=256*D+2*sum(j*j*y for j,y in b.items())-F(256,44-lo)*(D+2*sum(b.values()))
 for t in range(23):
  low=t*J-t*(t+1)//2*o
  q=low-J+int(lo>0)*o
  R['q028/'+str(t)]=U-q;R['q042/'+str(t)]=A-5107*o-560*s+187*E-1155*J-110*U-29*q-low
  R['forestH/'+str(t)]=H-low+4*o
 for nm,obj in [('B',B),('T',T),('BplusT',B+T),('hiB',-B),('hiT',-T)]:
  rows=json.loads((P/('bands-%02d.json'%lo)).read_text())
  z=rows[nm];assert z['goal']==nm
  floor=F(z['floor']);acc=floor*o;seen=set()
  for ty,tag,wt in z['terms']:
   assert (ty,tag)not in seen;seen.add((ty,tag));w=F(wt);assert w and(ty=='e'or ty=='i' and w>0);acc+=w*(k if ty=='e' else R)[tag]
  assert acc==obj and len(acc)==221
  total+=len(seen);table[lo,nm]=ceil(floor)
 print(lo,hi,[table[lo,nm] for nm in('B','T','BplusT','hiB','hiT')],flush=True)
assert total==1940 and [[table[lo,n]for n in ('B','T','BplusT','hiB','hiT')]for lo in(0,6,12,16)]==[[4007,31,69057,-98787,-104934],[6436,11950,75013,-89001,-104943],[8991,25702,81210,-78186,-104776],[14424,35230,86239,-68647,-98352]]
print('PASS entire three-Fano second entrance; forest deficits',deficit,';',total,'exact source terms')
