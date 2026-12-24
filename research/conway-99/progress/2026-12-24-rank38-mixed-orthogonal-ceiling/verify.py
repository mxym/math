"""Replay the range-wide H-sector ceiling using the original rank38 integer harmonic forms.
Usage: python -I verify.py PATH/TO/2026-12-24-rank38-018-84lines.py
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import floor
import sys, runpy
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/"2026-12-24-rank38-018-84lines.py"
old=runpy.run_path(str(p));M,cs,R,K,Z=[old[k] for k in ('M','cs','R','K','Z')]
assert [[v[2] for v in z] for z in [K[1],K[3]]]==[[(0,3),(1,1),(1,6),(3,0)],[(0,1),(1,0),(2,2),(2,5)]]
perm=[next(j for j,y in enumerate(K[3])if sum(a*b for a,b in zip(x[2],y[2]))%7==0)for x in K[1]]
assert perm==[1,3,2,0]
# Physical rows on (A_0..3,S_0..3,U_0..3,V_0..3,a,F_H,1).
# Neutral isotropic 014 has n=2F_H; all nonzero sectors count true lines / charged fields.
mat=[list(row)+[0,r[(0,14,(0,0))]//2,c]for row,r,c in zip(M,R,cs)]
mat.append([1]*4+[0]*12+[-1,0,0])
piv={}
def add(w,insert=False):
 w=list(map(F,w))
 for k,v in sorted(piv.items()):
  a=w[k]
  if a:w=[x-a*y for x,y in zip(w,v)]
 if not any(w):return True
 if insert:
  k=next(i for i,x in enumerate(w)if x);piv[k]=[x/w[k]for x in w]
 return False
for row in mat:add(row,True)
# Determine linear relations using genuine rows, not by assuming independent sector moments.
def verifyrow(fn):
 e=[[0]*i+[1]+[0]*(18-i)for i in range(19)]
 row=[]
 for xx in e:
  A,S,U,V=xx[:4],xx[4:8],xx[8:12],xx[12:16]
  T=[V[j]for j in perm]
  row.append(fn(A,S,U,V,T,*xx[16:]))
 assert add(row)
verifyrow(lambda A,S,U,V,t,a,f,c:7*sum(S)+2*sum(U)+sum(V)-16*a+56*f+1316*c)
verifyrow(lambda A,S,U,V,t,a,f,c:17*(S[0]+S[3]-S[1]-S[2])-5*(t[0]+t[3]-t[1]-t[2]))
verifyrow(lambda A,S,U,V,t,a,f,c:3*(S[0]-S[3])+5*(t[0]-t[3])-7*(U[2]+U[3]-U[0]-U[1]))
verifyrow(lambda A,S,U,V,t,a,f,c:3*(S[1]-S[2])+5*(t[1]-t[2])-7*(U[0]+U[2]-U[1]-U[3]))
@lru_cache(None)
def pairmax(S,V,u):
 # Flip both signs in this pair: X>=0 WLOG, d can be negative.
 best=None
 for x in range(S%2,S+1,2):
  lo=max(-V,-((-(-7*u-3*x))//5));hi=min(V,(7*u-3*x)//5)
  r=hi-(hi-V)%2
  for d in range(r,max(lo-1,r-14),-2):
   z=3*x+5*d
   if z%7==0 and (z//7-u)%2==0:
    v=x*d;best=v if best is None else max(best,v);break
 return best
@lru_cache(None)
def price(W):
 cap=-1
 for s in range(W//7+1):
  for u in range((W-7*s)//2+1):
   v=W-7*s-2*u
   for k in range(s%2,min(s//5,v//17)+1,2):
    if (v-17*k)%2:continue
    S=(s+5*k)//2;V=(v+17*k)//2
    j=pairmax(S,V,u);l=pairmax(s-S,v-V,u)
    if j is not None and l is not None:cap=max(cap,(S*V+(s-S)*(v-V)+j+l)//2)
 return cap
def cap(d):
 return max(price(28+16*d-56*f)for f in range(5) if 28+16*d-56*f>=0)
cp=[cap(j)for j in range(17)]
assert cp==[4,16,49,75,95,180,220,260,375,435,495,555,740,820,900,1105,1205],cp
eta=F(49,3104);z=F(12,35)
assert (F(17,10)+F(7,10)*z)/(F(52,5)+2*z)**2==eta and eta>F(1,80)
for m,targ in [(1,5459),(2,8053)]:
 b=max(F(cp[j]-4,j)for j in range(1,8*m+1))
 assert floor(4300+25*m*b)==targ
assert 4300+F(25,8)*(eta*(28+128*13)**2-4)<157806
print("PASS: three genuine opposite-sector equations, all local caps through d=16, true 4300/5459/8053 global bounds, continuous all-m bound.")
