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
def cubics():
 k=2;m=1;Dmin=191804860
 assert cap(2,32)<BASE*Dmin and F(555,2)**2*32<1603**2
 sel=[]
 for h in (14*b-303 for b in range(19,26)):
  e2=(h*h-555)//2
  for e3 in range(-1603,1604,7):
   if not e3%2 or (1+h+e2+e3)%49 or not e3 or abs(e3)<560:continue
   c=[1,-h,e2,-e3];a=c[::-1];q=lambda t:coeff_at(a,t,0);V=-(-49)**4*q(7)*q(-7)
   if V%(BASE**2) or V<BASE*Dmin or V>cap(2,0)or not hermite(c):continue
   if variation([coeff_at(a,7,j)for j in range(4)])+variation([(-1)**j*coeff_at(a,-7,j)for j in range(4)])!=2:continue
   n=abs(e3)//7
   for d in range(80,n+1):
    if n%d==0 and d%4<=1:sel.append((h,e3,d,V//BASE))
 assert len(sel)==9
 return sel
import itertools as I,math,numpy as np
from collections import Counter,defaultdict
from math import isqrt,prod
S=cubics()
Ds={p[2]for p in S}
assert Ds=={165,105,133,161,173,145,117,89,93}

def adj3(a,b,c,f,e,d):return np.array([[b*c-d*d,e*d-c*f,f*d-e*b],[e*d-c*f,a*c-e*e,e*f-a*d],[f*d-e*b,e*f-a*d,a*b-f*f]],dtype=int)
def can(g):
 # signed permutation only
 n=len(g);P=I.permutations(range(n));S=np.array([(1,)+s for s in I.product((1,-1),repeat=n-1)]);idx=np.triu_indices(n);S=S[:,idx[0]]*S[:,idx[1]]
 return min(tuple(row) for p in P if list(np.diag(g)[list(p)])==sorted(np.diag(g)) for row in S*g[np.ix_(p,p)][idx])
def unpack(k,n=4):
 g=np.zeros((n,n),int);idx=np.triu_indices(n);g[idx]=k;return g+g.T-np.diag(np.diag(g))
def detmat(M):
 if not len(M):return 1
 return sum((-1)**j*int(M[0,j])*detmat(np.delete(M[1:],j,1)) for j in range(len(M)))
def tryit():
 left=Counter();keys=set();tot=0
 for f,e,d in I.product((-1,0,1),repeat=3):
  T=np.array([[4,f,e],[f,4,d],[e,d,4]])
  A=adj3(4,4,4,f,e,d);dt=detmat(T)
  for c,ran in ((4,range(-1,2)),(6,range(-3,4))):
   for V in I.product(ran,repeat=3):
    x=np.array(V)
    n=dt*c-x@A@x;tot+=1
    if n not in Ds:continue
    g=np.zeros((4,4),int);g[:3,:3]=T;g[3,3]=c;g[:3,3]=g[3,:3]=x
    b=[isqrt(4*detmat(np.delete(np.delete(g,i,0),i,1))//n) for i in range(4)]
    v=np.array([y for y in I.product(*(range(-k,k+1)for k in b))if y>(0,)*4]);ns=np.sum((v@g)*v,axis=1)
    if min(ns)<4:continue
    u=v[ns==4];h=u@g@u.T
    if np.any(abs(h-np.diag(np.diag(h)))>1):continue
    left[(n,u.shape[0])]+=1
    if u.shape==(4,4)and abs(detmat(u))==1:keys.add(can(h))
    else:keys.add(can(g))
 assert tot==9990 and left=={(165,4):264} and keys=={(4,-1,-1,-1,4,-1,-1,4,1,4)}
 G=unpack(next(iter(keys)));assert [u for u in S if u[2]==165]==[(-37,-1155,165,236642560)]
 assert 73920==176*15*28==165*64*7 and 176==16*11
 inds=[k for k in I.combinations(range(4),3)]
 ts=[detmat(G[np.ix_(w,w)])for w in inds];assert ts==[50,50,54,54]
 s={}
 for p in (3,5):
  t=next(t for t in ts if t%p)
  s[p]=[i for i in range(1,7)if 7*t*2**i*pow(176,-1,p)%p in {a*a%p for a in range(1,p)}]
 assert s=={3:[2,4,6],5:[1,3,5]}
 print('PASS 9 spectra and 9990 kernel Grams -> 1 pair; incompatible norm exponents',s)
tryit()