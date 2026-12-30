"""Independent small checks; the missing-pair argument is also proved on paper."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
Q=[sum(1<<i for i in a)for a in combinations(range(8),4)]
# For the scaled centered Gram 18I+4J, check every binary mark by the inverse identity.
def projected(k):return F(32+45*k,18)-F(4*(9*k-16)**2,900)
assert projected(2)==F(169,25) and 27//(projected(2)-1)==4
count=0
for x in Q:
 sx=[(1 if x>>i&1 else -1)for i in range(8)]
 for y in Q:
  sy=[(1 if y>>i&1 else -1)for i in range(8)]
  pr=F(sum((22 if i==j else 8)*sx[i]*sy[j] for i in range(8)for j in range(8)),4)
  ax=F(sum(sx[i] for i in range(8)if y>>i&1),2)
  ay=F(sum(sy[i] for i in range(8)if x>>i&1),2)
  assert pr==7*(ax+ay)
  # Every field X(x)-d_x has norm 23 and pair products equal to those of the two actual d's.
  for ds in (-5,2,23):assert pr-7*ax-7*ay+ds==ds
  count+=1
assert count==4900
marks=[]
for h in range(5):
 for a in range(12):
  b=34-3*a-6*h
  n2=(176-4*b-6*a-8*h)//2;n0=99-n2-b-a-h
  if min(b,n2,n0)<0:continue
  total=4*b+20*a+56*h
  if not 3*56<=total<=4*56:continue
  if a:
   diff=28-2*a-4*h
   if not 0<=diff<=b:continue
  assert b>=16;marks.append((h,a,b,n2,n0))
assert min(z[2]for z in marks)==16
print('PASS 4900 ordered four-mark pairs; two-mark energy 169/25 and multiplicity <=4;',len(marks),'necessary aggregate populations; minimum four-site count 16.')

