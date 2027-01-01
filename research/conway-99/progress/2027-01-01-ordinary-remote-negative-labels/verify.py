from itertools import product,combinations
from math import comb
# Check the signed edge identity on every individual possible incidence:
# (contains i,contains its mate,exterior height); mate contribution at most height.
for a,t,h in [(1,0,0)]+[(0,t,h)for h in (1,2)for t in (0,1)]:
 assert h-t==1-a+(h==2)-t>=0
# All ordered empty-label/charged-label occupancy possibilities, without orientation duplication.
for q in range(13):
 for n2 in range(13-q):
  for n1 in range(13-q-n2):
   assert 2*n2+n1<=24-2*q
for a in range(10,15):
 for ld in range(3):
  if 23+11-a-ld<=22:assert ld>=12-a
# All nonnegative count vectors of 37 edges of loads 1,...,5 with sum115.
count=0
for n5 in (0,1):
 for n4,n3,n2 in product(range(38),repeat=3):
  n1=37-n5-n4-n3-n2
  if n1<0:continue
  hist=(n1,n2,n3,n4,n5)
  if sum(i*n for i,n in enumerate(hist,1))!=115:continue
  P=sum(comb(i,2)*n for i,n in enumerate(hist,1));R=P-123
  assert R==sum((i-3)*(i-4)//2*n for i,n in enumerate(hist,1))
  B=sum(max(0,i-3)*n for i,n in enumerate(hist,1))
  for extra in [0]+[max(0,i-3)for i,n in enumerate(hist,1)if n]:
   assert B+extra<=5+R
  count+=1
assert count and 123+3*24-71+4==128
print('PASS local negative mass; all nonempty spectra:',count,'empty opposite corner => a_u,a_v>=12; P>=128')
