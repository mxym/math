"""True all-two station-star certificates; integer checks throughout."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
if not __debug__:raise ValueError('run with assertions')
def replay(j,k,rec):
 ns=['pop','cs','pc','tr','t','w','rt','tt','wt','ww']+[('at',i)for i in range(j+1)]+[('aw',i)for i in range(j+1)]+[('edge',i,b)for i in range(j)for b in range(i+1,j+1)if i+b<=j]
 need=set(); pair=comb(k,2)
 for e in range(j):
  s=F(j,2)+e
  if 2*pair<=3*k+2*(4-s)*k*k/(9+4*s):need.add(e)
 seen=set();mingap=None;count=0
 for es,arr in rec:
  assert len(arr)==len(ns)and set(es)<=need and not(set(es)&seen);seen.update(es);v=dict(zip(ns,arr));assert v['tr']>=0
  for e in es:
   d,r=divmod(2*e,j)
   indep=max(0,comb(j,3)-(j-2)*e+j*comb(d,2)+r*d)
   rhs=[99,22*j,8*comb(j,2)-7*e,-3*indep,14*k,15*k,2*k*j,14*k+4*pair,4*pair,15*k+4*pair]
   gap=-sum(a*b for a,b in zip(arr,rhs));assert gap>0,(j,k,e,gap)
   mingap=gap if mingap is None else min(gap,mingap)
  for m in range(j+1):
   q=4*(j-m)
   for t in range(min(k,7)+1):
    for w in range(0,1 if m else k-t+1):
     local=[1,m,comb(m,2),-comb(m,3),t,w,m*t,t*t,w*t,w*w];bc=sum(a*b for a,b in zip(arr,local))-(2*k+2*t-2*w)*v['at',m]-3*(k-t-w)*v['aw',m]
     c=[t*v['at',i]+w*v['aw',i]+(v['edge',m,i] if m<i else -v['edge',i,m] if m>i else 0)for i in range(j-m+1)]
     for a in range(q//14+1):
      for b in range((q+13)//14,j-m+1):
       if a==b:assert bc+14*c[a]>=0
       else:assert (b-a)*bc+(14*b-q)*c[a]+(q-14*a)*c[b]>=0
       count+=1
 assert seen==need
 print('J,k,endpoint forest e, neighborhood checks, exact gap:',j,k,sorted(seen),count,mingap)
data=json.loads(Path(__file__).with_name('prices.json').read_text())
assert [(a,b) for a,b,c in data]==[(2,7),(3,5),(5,4),(10,3)]
for rec in data:replay(*rec)
print('PASS caps for J>=2/3/5/10: 6/4/3/2.')
