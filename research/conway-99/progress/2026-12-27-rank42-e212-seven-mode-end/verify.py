#!/usr/bin/env python3
from fractions import Fraction as F
from math import comb,prod
from itertools import combinations, product
from collections import Counter
D0=132482994
BASE=33614
DLOW=[1,4,15,32,80,128] # kernel dimensions; 15,80 use the actual signed-unit 028 geometry
def cap(k,s):return (49-F(s,7-k))**(7-k)*F(555-49*k-s,k)**k
def coeff_at(c,t,j): # coefficient of x^j in Q(x+t)
 return sum(c[i]*comb(i,j)*t**(i-j)for i in range(j,len(c)))
def variation(z):
 v=[i>0 for i in z if i];return sum(a!=b for a,b in zip(v,v[1:]))
def det(A):
 if not A:return 1
 return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]])for j,v in enumerate(A[0]))
def hermite(c):
 # c=[leading coefficient,...,constant], Newton sums without division.
 r=len(c)-1;u=[r]
 for k in range(1,2*r-1):
  u.append(-sum(c[j]*u[k-j]for j in range(1,min(k-1,r)+1))-(k*c[k]if k<=r else 0))
 return all(det([[u[i+j]for j in v]for i in v])>=0 for l in range(1,r+1)for v in combinations(range(r),l))
import numpy as np
import itertools as it
from math import isqrt
def detm(M):
 if not len(M):return 1
 return sum((-1)**j*int(v)*detm(np.delete(M[1:],j,axis=1))for j,v in enumerate(M[0]))
def tern():
 out={};cnt=0
 for a in (-1,0,1):
  for w,ir in ((4,range(-1,2)),(6,range(-3,4))):
   for b,c in it.product(ir,repeat=2):
    g=np.array([[4,a,b],[a,4,c],[b,c,w]],int);n=detm(g);cnt+=1
    if n<=0 or n>=68:continue
    bs=[isqrt(4*detm(np.delete(np.delete(g,i,0),i,1))//n)for i in range(3)]
    z=np.array([v for v in it.product(*(range(-k,k+1)for k in bs))if v>(0,)*3]);ns=np.sum((z@g)*z,axis=1)
    if min(ns)<4:continue
    u=z[ns==4];h=u@g@u.T
    if np.any(abs(h-np.diag(np.diag(h)))>1):continue
    # Keep all Gram classes up to integral re-basing by the three shortest axes if they form a basis.
    if len(u)==3 and abs(detm(u))==1:g=h
    def ky(g):
     k=np.triu_indices(3)
     return min(tuple((g[np.ix_(p,p)]*np.outer(s,s))[k])for p in it.permutations(range(3))for s in it.product([-1,1],repeat=3))
    out.setdefault(n,set()).add(ky(g))
 assert cnt==174
 return out
js=tern()
assert set(js)=={50,54,56,60,64,66}
assert js[50]=={(4,-1,-1,4,-1,4)} and js[54]=={(4,-1,-1,4,1,4)}
d0=240412276
def search(r):
 counts=Counter();le=[]
 for h in (14*b-303 for b in range(19,26)):
  e=(h*h-555)//2
  for u in range(-3192,3193,7):
   if not u%2 or (1+h+e+u)%49:continue
   for v in (range(-7448,7449,49)if r==5 else [v for j in js for v in (-49*j,49*j)]):
    for w in ((-5488,5488,-5145,5145)if r==5 else (0,)):
     if (v+w)%2:continue
     c=[1,-h,e,-u,v]+([-w]if r==5 else []);a=c[::-1];q=lambda t:coeff_at(a,t,0)
     V=-(-49)**(7-r)*q(7)*q(-7)
     if V%(BASE**2)or V<BASE*d0 or V>cap(2,0):continue
     if variation([coeff_at(a,7,j)for j in range(r+1)])+variation([(-1)**j*coeff_at(a,-7,j)for j in range(r+1)])!=2:continue
     counts['shift']+=1
     if hermite(c):le.append((c,V//BASE))
 return le,counts
assert cap(2,24)<BASE*d0
assert F(555,2)*12<49*68 and F(555,2)**2*8**3<(343*19)**2
# sqrt(72)<8.5, sqrt(1110)<33.4 and 8^(3/2)<22.7
assert F(17,2)**2>72 and F(167,5)**2>1110 and F(227,10)**2>8**3
assert F(555,2)*F(17,2)+24*F(167,5)+F(227,10)<3192
assert F(555,2)*24+F(167,5)*F(227,10)<7448
a,b=search(4);a5,b5=search(5)
assert a==[([1,-5,-265,1701,-2646],249046126),([1,-33,267,203,-2450],251701632)] and b=={'shift':238}
assert a5==[] and b5=={'shift':14554}
# The two surviving ternary Grams are 3I+11^t or 5I-11^t up to signed basis.
J3=3*np.eye(3,dtype=int)+np.ones((3,3),dtype=int)
J5=5*np.eye(3,dtype=int)-np.ones((3,3),dtype=int)
assert detm(J3)==54 and detm(J5)==50
assert (J5%5==4).all() and 203%5!=0
# In the remaining 3-primary zero cluster, the reduced quotient M0=3N has det N valuation one and trace N a multiple of three.
assert (J3%3==1).all() and 2646%27==0 and 2646%81!=0 and 1701%9==0
assert [u%3 for u in a[0][0]]==[1,1,2,0,0]
unit = lambda num,den:(num*pow(den,-1,3))%3
tglobal=unit(-1,BASE);uline=unit(-4,7);tzero=uline;tt=unit(tglobal,tzero);hb=(tt*2)%3
Hall=unit(-1,2);H0=unit(Hall,hb)
assert (tglobal,uline,tzero,tt,hb,Hall,H0)==(1,2,2,2,1,1,1)
# Exhaustive binary sanity check over F3: square det is anisotropic and admits no nonzero self-adjoint square-zero endomorphism.
both=0
for x,y,z in it.product(range(3),repeat=3):
 H=np.array([[x,y],[y,z]],int)
 if detm(H)%3!=1:continue
 assert all((v@H@v)%3!=0 for v in (np.array(v)for v in it.product(range(3),repeat=2)if v!=(0,0)))
 for n in it.product(range(3),repeat=4):
  N=np.array(n).reshape(2,2)
  if not np.any(N) or np.any((N.T@H-H@N)%3) or np.any((N@N)%3):continue
  both+=1
assert both==0
print('PASS ternary 174 Grams; quartic 238 -> 2, quintic 14554 -> 0; Smith-5 and anisotropic-3 remove both quartics')
