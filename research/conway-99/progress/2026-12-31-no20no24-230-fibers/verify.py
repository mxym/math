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

setup=S['matrices'](True);rr,kk,o,L,D,N,ar,T,Fa,g,a,b,x,v=setup
assert 'B0'not in kk;allow='acdguvw';r,k,N,J,nn,*_=S['support'](setup,allow,True)
assert set(x[4:]for x in k if x.startswith('abs/'))==set('lk') and not any(x.startswith(('positive/','active/'))for x in r)
for nm,ids in atomterms().items():r[nm]=sum((fac*r['atom'+str(i)]for i,fac in ids.items()),0*o)
ranges=[(0,20,99999,1015),(21,39,99999,729),(40,49,99999,650),(50,52,23,687),(53,63,17,2174),(64,81,12,3643),(82,98,8,5055),(99,120,5,6125),(121,129,1,8074),(130,138,0,8625)]
assert [i for lo,hi,cap,ans in ranges for i in range(lo,hi+1)]==list(range(139))
sbound={23:15,17:14,12:11,8:7,5:4,1:1,0:0}
# D<=141 is already in the all-palette verifier. Actually D<=138 from the same Welch bound alone.
assert 256*139>44*(252+4*139)
terms=0
for lo,hi,cap,ans in ranges+[(0,52,99999,626)]:
 assert all(cap==99999 or 44-ceil(F(256*n,252+4*n))<=sbound[cap] for n in range(lo,hi+1))
 rows=r.copy();rows.update({'Jcap':cap*o-J,'capD':hi*o-D,'minD':D-lo*o,'secantD':(lo+hi)*D-(lo*hi)*o-D-2*sum(b.values()),'welch0':324*N+2*sum(j*j*z for j,z in a.items())-F(324,44)*nn})
 z=json.loads((P/('w5I%d_%d_%d%s-00-G230.json'%(cap,hi,lo,allow))).read_text());assert z['goal']=='G230' and z['allow']==allow
 floor=F(z['floor']);acc=floor*o;seen=set()
 for ty,key,wt in z['terms']:
  assert(ty,key)not in seen;seen.add((ty,key));w=F(wt);assert w and(ty=='e'or ty=='i'and w>0)
  if ty=='e':row=k[key]
  elif key.startswith(('tan/','fineNt')):
   q=int(key[4:]if key.startswith('tan/')else key[6:]);row=nn-(2*q+1)*N+q*(q+1)*o
  else:
   assert key!='Jcap' or cap!=99999
   row=rows[key]
  acc+=w*row
 assert len(acc)==221 and acc==ar['G230'] and ceil(floor)==ans
 terms+=len(seen);print('PASS D',lo,hi,'Jcap',cap,'true 230 >=',ans,'terms',len(seen),flush=True)
print('PASS complete D range 0..138, true 230 >=650,',terms,'exact terms including coarse 0..52 cross-check')

