#!/usr/bin/env python3
"""Rank 38 terminal-six signed residue: second-level support gap (stdlib, exact)."""
from collections import Counter,defaultdict
from itertools import product,combinations_with_replacement
from math import factorial
from functools import lru_cache
p=7
def dot(x,y):return 5*sum(a*b for a,b in zip(x,y))%7
def typ(x):return (x[0],*sorted(min(j,-j%7) for j in x[1:]))
def sgn(x):return int(x[0] in (1,2,3))-int(x[0] in (4,5,6))
def tx(x):return (min(x[0],-x[0]%7),*typ(x)[1:])
W=(0,0,0,1,2,3)
C=[(4,(0,1,1,0,2,1),W,(6,0,1,0,1,4)),
(3,(1,1,3,0,1,4),W,(0,4,0,0,1,4)),(3,(1,2,2,0,2,1),W,(0,2,3,0,3,5)),
(3,(1,1,3,0,1,4),W,(0,1,2,0,0,0)),(3,(0,0,1,0,3,5),W,(5,1,0,0,0,0))]
B=[(5,(1,1,3,0,1,4),W,(0,4,0,0,1,4)),(4,(1,0,1,2,0,6),(0,1,1,1,3,3),(0,0,5,3,5,4)),(6,(0,1,1,0,2,1),W,(2,0,3,0,3,5)),(3,(1,2,0,1,2,2),(0,0,1,1,1,2),(0,4,0,0,6,4)),(2,(1,1,0,0,2,6),(0,0,1,1,1,2),(0,6,0,3,4,0))]
T=B+[(-m,u,w,y)for m,u,w,y in C]
PM=((9,-9,-6,6),(-6,-6,9,9),(6,-9,6,9),(-9,6,9,6))
SM=((25,-25,-1,1),(-1,-1,25,25),(-1,25,-1,-25),(25,-1,-25,-1))
JM=((-4,0,-13,13),(0,-4,-13,-13),(13,13,4,0),(-13,13,0,4))
F125={1:-9,6:9,2:-6,5:6};F333={2:-1,5:1,3:-25,4:25};F335={2:-4,5:4,3:13,4:-13,0:0}
s7=((0,2),(2,0),(3,3),(3,4))
for M,F,S in [(PM,F125,((1,3),(1,4),(3,1),(3,6))),(SM,F333,((1,2),(1,5),(2,1),(2,6))),(JM,F335,((0,1),(1,0),(2,2),(2,5)))]:
 for i,x in enumerate(s7):
  for j,y in enumerate(S):
   assert M[i][j]==F[sum(a*b for a,b in zip(x,y))%7]
V=list(product(range(7),repeat=6)); cn=[sum(a*a for a in v)*5%7 for v in V]
X=[v for v,q in zip(V,cn) if q==4]; U=[v for v,q in zip(V,cn) if q==5];Y=[v for v,q in zip(V,cn)if q==1]
assert len(X)==len(U)==len(Y)==16856
D=2**5*factorial(5);assert D==3840 and D%7
ks={tx(x)for x in X if sgn(x)};assert len(ks)==24
def left(T):
 out=Counter()
 for m,u,w,y in T:
  assert not any(dot(i,j)for i,j in [(u,u),(w,w),(u,w),(u,y),(w,y)]) and dot(y,y)==4
  xs={tuple((a+b*bx+c*cx)%7 for a,bx,cx in zip(y,u,w))for b,c in product(range(7),repeat=2)}
  assert len(xs)==49
  for x in xs:
   if sgn(x):out[tx(x)]+=m*sgn(x)
 assert all(out[k]%7==0 for k in ks)
left(T);left(C)
# For a square source normalized at the physical 333 vector e, the quotient columns after
# k=(a+3b)/7 are X=F125(3r) and L=(F333(r)-3X)/7; J=F335(r) for the other type.
def vals(r,kind):
 if kind=='J':return (F335[r],)
 xx=F125[3*r%7]; b,rest=divmod(F333[r]-3*xx,7); assert not rest
 return xx,b
for pop,kind in [(U,'S'),(Y,'J')]:
 orbit=defaultdict(lambda:[0,0,0]); lsingle=Counter(); csq=Counter(); cj=Counter(); n=2 if kind=='S' else 1
 for x in pop:
  zz=orbit[typ(x)];zz[0]+=1
  for m,u,w,y in C:
   if dot(x,u)==0 and dot(x,w)==0:
    a=vals(dot(x,y),kind)
    if kind=='S':csq[typ(x)]+=m*a[0];lsingle[typ(x)]+=m*a[1]
    else:cj[typ(x)]+=m*a[0]
  for m,u,w,y in T:
   if dot(x,u)==0 and dot(x,w)==0:
    for j,v in enumerate(vals(dot(x,y),kind),1):zz[j]+=m*v
 for k,zz in orbit.items():
  denom=zz[0]; assert D%denom==0
  t=k[0]
  if kind=='S':assert (lsingle[k]-denom*t)%7==0 and (csq[k]-denom*5*t**3)%7==0
  else:assert (cj[k]-denom*(3*t+2*t**3))%7==0
  expect=((3*t**3-2*t,0)if kind=='S' else (-3*t**3-t,))
  assert all((zz[j]-denom*v)%7==0 for j,v in enumerate(expect,1))
# Every homogeneous cubic which vanishes on the norm-5 anchor shell is the zero polynomial.
mon=list(combinations_with_replacement(range(6),3));bas={}
for x in U:
 row=[x[i]*x[j]*x[k]%7 for i,j,k in mon]
 for i,b in sorted(bas.items()):
  if row[i]:z=row[i];row=[(v-z*w)%7 for v,w in zip(row,b)]
 i=next((i for i,v in enumerate(row)if v),None)
 if i is not None:bas[i]=[v*pow(row[i],-1,7)%7 for v in row]
 if len(bas)==len(mon):break
assert len(bas)==56
print('PASS: 48 bivariate coefficients; 10 actual plane rows annihilate the 24 signed target orbits.')
print('PASS: averaged source laws on all 16,856+16,856 original oriented vectors; cubics on the norm-5 shell have rank 56.')

from itertools import combinations, product
F=7
for d in [(1,1),(1,3),(1,0),(3,0)]:
 ds=[]
 for a,b in [(1,t)for t in range(7)]+[(0,1)]:
  q=(a*a*d[0]+b*b*d[1])%7
  if not q:continue
  nm=1 if q in (1,2,4)else 5; s=next(r for r in (1,2,3)if r*r*q%7==nm);a,b=s*a%7,s*b%7
  z=(a,b,0,0)if nm==5 else (0,0,a,b)
  mul=1 if nm==5 else 2
  ds.append(tuple(z)+tuple(mul*v for v in [a**3,a*a*b,a*b*b,b**3]))
 counts=[0,0]; surv=[]
 for n in (5,6):
  for I in combinations(range(len(ds)),n):
   for double in (range(-1,n)if n==5 else [-1]):
    for signs in product((-1,1), repeat=n):
     co=[sg*(2 if k==double else 1)for k,sg in enumerate(signs)]
     counts[n-5]+=1
     if all(sum(ds[i][j]*m for i,m in zip(I,co))%7==0 for j in range(8)):surv.append((I,co))
 print(d,len(ds),counts,len(surv))
 assert not surv
