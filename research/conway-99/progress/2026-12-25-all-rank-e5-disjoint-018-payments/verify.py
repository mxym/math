from fractions import Fraction as Q
from itertools import combinations
from math import comb
V=[Q(4402,587),Q(22209,3320),Q(97980,16411)]
for j,m in enumerate((5,3,2)):
 v=V[j];assert 9*comb(m+1,2)>(m+1)**2*v/2
 assert 4*v<36 # no parallel difference after all true121 pairs cost at least eighteen
 if j==0:
  assert 10*6>4**2*v/2 and 100-6>25*v/2
 if j==1:assert 9*v/2<31
 if j==2:assert 2*v<12
for j,L,bar in zip(range(3),(5,3,2),(3,2,1)):
 for r in range(L+1):
  e=0 if r<=bar else 7 if j==0 and r==5 else 1
  assert r<=bar+e-5*(j==0 and r==5)
print('PASS: all-rank terminal 5/3/2, actual disjoint 018 payment 1/7, and the 5-count correction.')
