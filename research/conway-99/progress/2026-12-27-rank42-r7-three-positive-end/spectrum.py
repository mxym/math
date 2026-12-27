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
def work(D0,S):
 k=3;m=2
 assert cap(3,5)<BASE*m*D0
 for r in (6,7):assert F(555,3)**3*F(5,r-3)**(r-3)<(7**(r-2)*DLOW[7-r])**2
 assert 185**3<2517**2 and 10<F(19,6)**2 and 1665<41**2
 assert 2517+555*F(19,6)+41*F(5,2)<4396 and 2517*F(19,6)+555*F(5,2)<9408
 assert 185**3*5<5631**2 and 2517*F(5,2)<19*343
 # In rank 5, |e5|/343<19 and it is divisible by a determinant >=15; this binary even kernel has determinant 15 or 16.
 seen=Counter();le=[]
 for r in (3,4,5):
  for h in (14*j-303 for j in range(19,26)):
   e2=(h*h-555)//2
   for e3 in range(-4396,4397,7):
    if (1+h+e2+e3)%49:continue
    if e3%2!=e2%2:continue
    if r==3 and (not e3 or abs(e3)>2520):continue
    for e4 in ([0] if r==3 else range(-9408,9409,49)):
     if r==4 and (e4==0 or e4%98 or abs(e4)>5631):continue
     for e5 in ((0,) if r<5 else (5145,-5145,5488,-5488)):
      if e5%2!=e4%2:continue
      c=[1,-h,e2,-e3,e4,-e5][:r+1]
      q=lambda x:sum(x**(r-i)*u for i,u in enumerate(c))
      P=(-49)**(7-r)*q(7)*q(-7)
      if P%(BASE**2*m)or P<BASE*m*D0 or P>cap(3,0):continue
      a=c[::-1]
      big=variation([coeff_at(a,7,j)for j in range(r+1)])+variation([(-1)**j*coeff_at(a,-7,j)for j in range(r+1)])
      if big!=k:continue
      seen[r]+=1
      if hermite(c):
       le.append([c,P//(BASE*m)])
 assert seen=={3:2,4:222,5:2151} and not le
 print('PASS: integer shifted-variation spectra by rank',dict(seen),'real-compatible',len(le))
work(191804860,5)