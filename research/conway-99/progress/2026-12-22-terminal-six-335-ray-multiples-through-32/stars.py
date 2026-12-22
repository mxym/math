"""Exact rational lower bounds for every one-center two-edge star. Pass stock32 local directory."""
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
def dot(v,w):return sum(x*y for x,y in zip(v,w))%7
X=[w for w in product(range(7),repeat=6)if dot(w,w)==1 and next(x for x in w if x)<=3]
x=(1,0,0,0,0,0);assert len(X)==8428
for mode in ('tangent','nontangent'):
 gamma=1 if mode=='tangent'else 3
 y=next(z for z in X if z!=x and z[0]==gamma)
 L={tuple((a*h+b*j)%7 for h,j in zip(x,y)):(a,b)for a,b in product(range(7),repeat=2)}
 zs={}
 for z in X:
  if z in(x,y)or z[0]!=gamma:continue
  q=dot(y,z)
  if q==0 or mode=='nontangent'and q in(1,6):continue
  if z not in L:tag=(q,3)
  elif mode=='tangent':tag=(q,2,L[z][1])
  else:tag=(q,2,7*L[z][0]+L[z][1])
  zs.setdefault(tag,z)
 rows=json.loads(Path(__file__).with_name(mode+'-cost.json').read_text());assert {tuple(r['tag'])for r in rows}==set(zs)
 assert len(zs)==(11 if gamma==1 else 5)
 for info in rows:
  tag=tuple(info['tag']);z=zs[tag];assert list(z)==info['z'];roots=(x,y,z)
  span={tuple((a*h+b*j+c*k)%7 for h,j,k in zip(x,y,z))for a,b,c in product(range(7),repeat=3)};classes={};orbs=[];reps=[]
  for jj,w in enumerate(X):
   a=tuple(dot(w,u)for u in roots);lab=('L',jj)if w in span else('q',*min(a,tuple(-c%7 for c in a)))
   if lab not in classes:classes[lab]=len(orbs);orbs.append([]);reps.append(w)
   orbs[classes[lab]].append(w)
  wt=[F(1)for O in orbs]
  for i,mult in info['lambda']:
   rr=reps[i];t=F(mult)
   for j,O in enumerate(orbs):
    total=0
    for w in O:
     v=dot(rr,w);total+=50 if w==rr else(2,1,-2,0)[min(v,7-v)]
    wt[j]-=t*F(total,len(O))
  lb=F(0)
  for j,w in enumerate(reps):
   if w in roots:lb+=wt[j]
   elif all(dot(w,u) not in ((0,)if gamma==1 else(0,1,6))for u in roots):assert wt[j]>=0
  assert lb==F(info['bound'])and lb>=(35 if gamma==1 else 34);print(mode,tag,'analytic lower bound',lb,flush=True)
print('All 16 original incidence chart duals passed.')
