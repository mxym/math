import math
def gate(k,z,t):
 m=84-2*k;a=5*k
 best=10000
 for x in range(min(2*k,z)+1):
  for y in range(min(2*k-x,t)+1):
   if z+t-x-y>m:continue
   q=[z-x,m-z-t+x+y,t-y];h=[0]*8
   for r,xr in enumerate(q):
    for j in range(5):h[r+j]+=xr
   need=a;v=(2*k-x+y) # half with sign count1 r; baseline C(1,2)=0
   for j,xr in enumerate(h):
    u=min(need,xr);v+=j*u;need-=u
   assert not need
   best=min(best,v)
 return best-k*(k-1)//2
rows=[]
for k in range(24):
 for z in range(85):
  t=z+4*k-84
  if t<0 or z+t>84:continue
  v=gate(k,z,t);rows.append((k,z,t,v))

from fractions import Fraction as F
assert len(rows)==564 and len(rows)==sum(1 for k in range(24)for z in range(85) if 0<=z+4*k-84<=84-z)
near={}
for k,z,t,v in rows:
 assert 3*v>=63+17*(k-21)-7*z
 if k in (20,21,22) and z+t<=8:near[k,z]=v
# Check the local cutoff throughout every feasible nonedge profile, not only at the 9- or 11-site boundaries.
eq=[(k,z)for k,z,t,v in rows if 3*v==63+17*(k-21)-7*z]
print('PASS',len(rows),'physical local margins, equality pairs',eq)
assert (20,4)in eq and (21,0)in eq and (23,1)in eq
# At D=130,n2=12 the only two degree patterns have positive deviations and negative deficits (5,4) or (6,5).
# In both every nonzero deviation is 1. The remaining 2*n0=20 zero-slot endpoints may be anywhere.
# Minimize the exact separable objective over these endpoints, including excess holes at high/neutral vertices.
def bound(bins):
 pop=list(sum(([k]*v for k,v in bins.items()),[]));dp={0:0}
 for k in pop:
  nx={}
  for n,s0 in dp.items():
   for kk,z,t,v in rows:
    if kk==k and z+n<=20:nx[n+z]=min(nx.get(n+z,1000000),s0+v)
  dp=nx
 return dp[20]
a,b=bound({20:4,21:90,22:5}),bound({20:5,21:88,22:6})
print('D130 equality local envelopes',a,b)
assert (a,b)==(2041,2040)
