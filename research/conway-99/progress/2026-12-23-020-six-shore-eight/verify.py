#!/usr/bin/env python3
"""Nine true020 fields sharing six fixed negatives: exact finite inequalities."""
from itertools import product
from math import comb,isqrt
m=9
# Each column is an exterior site relative to the six common negatives.
weights=(-6,6,-38,-13,9,16,-6)
tight=[]
for d in range(7):
 for s in range(m+1):
  for t in range(m+1-s):
   if (d and t) or t>2 or (d<=2 and s>2) or (d>4 and s):continue
   a=(1,d,comb(d,2),s,t,d*s,int(d==4))
   gap=3*(s-t)**2-sum(w*x for w,x in zip(weights,a))
   assert gap>=0
   if not gap:tight.append((d,s,t))
b=(93,84,30,10*m,4*m,24*m,3)
lo=6*m*m+sum(w*x for w,x in zip(weights,b))//3
assert sum(w*x for w,x in zip(weights,b))%3==0 and lo==952
def wedges(n,d):
 if not n:return (10**9 if d else 0)
 q,r=divmod(d,n);return n*q*(q-1)//2+q*r
def gcap(n):return isqrt(n*n*max(0,n-1))//2
by=[]
for h in range(3):
 U=m-2*h;mx=-10**8;arg=None
 for e in range(gcap(m)+1):
  for D in range(2*e+1):
   E=2*e-D
   if wedges(2*h,D)+wedges(U,E)>comb(m,2)-e:continue
   if D<e-gcap(U) or E<e-gcap(2*h):continue
   val=10*comb(m,2)+2*e+3*h-max(0,D-(2 if h==2 else 0))
   if val>mx:mx=val;arg=(e,D,E)
 by.append((h,mx,arg))
assert max(x[1] for x in by)==385
assert (lo-20*m)//2==386
print('PASS: dual lower',lo,'dot sum >=386; upper',by,'<=385; six signed sites carry <=8 lines')
