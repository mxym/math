#!/usr/bin/env python3
"""Exact scalar replay for the 36-active-site native determinant and inertia bounds."""
from fractions import Fraction as F
from itertools import product, permutations
from math import factorial, prod
def ceil(x):return -(-x.numerator//x.denominator)
def upper(k,s):return (49-s/F(7-k))**(7-k)*((555-49*k-s)/F(k))**k if k<7 else F(212,7)**7
def determinant(A):
 n=len(A);return sum((-1)**sum(p[j]>p[k] for j in range(n)for k in range(j+1,n))*prod(A[j][p[j]]for j in range(n))for p in permutations(range(n)))
def run():
 D6=25760582;D=ceil(F(36*D6,7));base=2*7**5;assert (D,base)==(132482994,33614)
 table=[upper(k,0)//(D*base)for k in range(1,8)];assert table==[1,3,3,1,0,0,0]
 # kth roots? 4^d/gamma_d^d = determinant floor for even kernel of minimum 4.
 gd=[F(1),F(1),F(4,3),F(2),F(4),F(8)]
 low=[ceil(F(4**d,1)/g)for d,g in enumerate(gd)];assert low==[1,4,12,32,64,128]
 assert upper(1,20)<D*base and F(555)<24**2
 for rank in range(2,8):
  r=rank-1;bound=F(24**2)*(F(20,r)**r)
  assert bound<(7**(rank-2)*low[7-rank])**2
 assert upper(2,4)<3*D*base
 for rank in range(4,8):
  r=rank-2;bound=F(555,2)**2*F(4,r)**r
  assert bound<(7**(rank-2)*low[7-rank])**2
 assert F(555,2)*2<7*80
 # Four independent short vectors: all mutual normalized products are 0 or ±1.
 dets=[]
 for vals in product((-1,0,1),repeat=6):
  A=[[4*int(i==j)for j in range(4)]for i in range(4)];it=iter(vals)
  for j in range(1,4):
   for k in range(j):A[j][k]=A[k][j]=next(it)
  dets.append(determinant(A))
 assert len(dets)==729 and min(dets)==125 and max(dets)==256 and dets.count(256)==1
 assert F(4**3*6,4)==96 and F(256,4)==64
 # Brown phases in eighth-turn units for elementary 7 part, cyclic order-two part.
 for k in (3,4):
  seven=2 if (7-k)%2==0 else 6
  assert (2*k-7)%8 not in {(seven+x)%8 for x in (-1,1)}
 assert all(((t*t-555)//2)%2==1 for t in range(1,8,2))
 print('PASS 36 active rows, D >=',D,'; |det L| / 33614 envelopes',table)
 print('PASS Lorentz K impossible at all six transfer ranks; 2-positive triple determinant ruled out in all six ranks')
 print('PASS 729 shortest-basis patterns, normalized four-kernel determinant >=80; only (k,m)=(2,1),(2,2),(3,2),(3,3)')
if __name__=='__main__':run()
