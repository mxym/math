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
def domain(k,rank):
 if k==3 and rank==3:return ((v,)for v in range(-2520,2521,7)if v)
 if k==3 and rank==4:return ((u,v)for u in range(-7000,7001,7)for v in range(-4410,4411,98)if v)
 if k==2 and rank==3:return ((v,)for v in range(-1246,1247,7)if abs(v)>=7*80)
 if k==2 and rank==4:return ((u,v)for u in range(-2506,2507,7)for v in (-2744,-2646,-2450,2450,2646,2744))
 assert False
def run(k,m,S):
 assert cap(k,S)<D0*BASE*m
 for r in range(5,8):
  # Upper b_r^2 <= (555/k)^k (S/(r-k))^(r-k).
  assert F(555,k)**k*F(S,r-k)**(r-k) < (7**(r-2)*DLOW[7-r])**2
 if k==2:
  assert F(555,2)**2*F(20,2)**2<2776**2
  assert F(2775,49)<57 and F(56,15)+2<6
  three={det([[4,u,v],[u,4,w],[v,w,4]])for u,v,w in product((-1,0,1),repeat=3)}
  assert {a for a in three if a<=56}=={50,54,56}
 # The relaxed [-7000,7000] and [-2506,2506] for the cubic coefficient in rank four exceed the respective
 # sharper absolute bounds 2517+555 sqrt(3) and (555/2)sqrt(40)+10sqrt(1110).
 seen=Counter();left=[]
 for r in (3,4):
  for h in (14*b-303 for b in range(19,26)):
   E=(h*h-555)//2
   for d in domain(k,r):
    c=[1,-h,E,-d[0]]+([d[1]]if r==4 else[]);a=c[::-1]
    q=lambda t:coeff_at(a,t,0)
    P=(-49)**(7-r)*q(7)*q(-7);V=(-1)**(7-k)*P
    if V<=0 or V%(BASE**2*m)or V//(BASE*m)<D0 or q(-1)%49 or V>cap(k,0):continue
    seen[r]+=1;D=V//(BASE*m)
    big=variation([coeff_at(a,7,j)for j in range(r+1)])+variation([(-1)**j*coeff_at(a,-7,j)for j in range(r+1)])
    if big!=k:continue
    seen[r,'variation']+=1
    if not hermite(c):continue
    left.append((r,h,*d,D))
 if (k,m)==(3,3):
  assert seen=={3:1,4:290,(4,'variation'):154}and left==[]
 else:
  assert seen=={3:5,4:49,(3,'variation'):5,(4,'variation'):49}
  assert left==[(3,-9,637,145212480),(3,-9,833,135329964),(3,5,-917,157313520),(3,5,-721,176607956)]
  residues=[]
  for r,h,v,D in left:
   u=abs(v)//7;assert abs(v)%7==0 and 80<=u<160
   # det J >=80 divides u, hence equals u. For a 4-dimensional even Gram, det mod 4 is 0 or 1.
   assert u%4==3;residues.append(u)
  print('impossible four-kernel determinants',residues)
 print('PASS',k,m,'after integral arithmetic',seen[3],seen[4],'real-compatible before final Gram',len(left))
if __name__=='__main__':
 run(3,3,3);run(2,2,20)
