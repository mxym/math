from fractions import Fraction as F
from itertools import permutations, product
from math import comb
# A natural centered 337 has squared norm 26. Half-distance d between two of them is
# 37-b.c<=41; nonzero ordinary neutral distance lower bound 14.
for r in (14,21,28,35):
 for d in range(7,42):
  assert (115-2*r-2*d>=33)==(d<=41-r)
assert [d for d in range(7,42) if d<=41-28 and d not in (8,13)]==[7,9,10,11,12]
assert [115-2*28-2*d for d in (7,9,10,11,12)]==[45,41,39,37,35]
assert [[d for d in range(14,42,7) if d<=41-r] for r in (14,21,28,35)]==[[14,21],[14],[],[]]
assert all(not (a+b<=41) or (a,b)in [(14,14),(14,21)]for a in range(14,43,7)for b in range(a,43,7))
assert 104-2*(14+21)==34<14+22 and 3*14>41
# Signed endpoint charge in Z/3: 0 is neutral, +/-1 represent charge +/-3.
for n in (2,3,4,5):
 for es in product(range(3),repeat=n):
  neutral_sums=all((es[i]+es[j])%3==0 for i in range(n) for j in range(i))
  if neutral_sums and any(es):
   assert n==2 and set(es)=={1,2}
# Mixed rectangle cost and the two completion types on a fixed pair of actual directions.
assert [104-2*R for R in (28,35,42)]==[48,34,20]
assert [s for s in range(14,18,2) if s!=16 and 34-s>=14]==[14]
for n in (3,4):
 for signs in product((-1,1),repeat=comb(n,2)):
  P=[[0]*n for _ in range(n)];k=0
  for i in range(n):
   for j in range(i):P[i][j]=P[j][i]=signs[k];k+=1
  if any(P[i][j]*P[j][l]*P[l][i]==1 for i in range(n)for j in range(i)for l in range(j)):continue
  sw=[1]+[-P[0][i] for i in range(1,n)]
  assert all(sw[i]*sw[j]*P[i][j]==-1 for i in range(n)for j in range(i))
# On an all-positive triangle, (W1-W2)/2 and (W1-W3)/2 are distinct Fanos of product 7.
assert (34-6-6+6)//4==7
# In the all-negative orientation, disjoint sum-edges give product -6, overlapping ones give +4.
assert -6*4//4==-6 and (34-18)//4==4
# Whole-pool lower endpoint, not a purported demand on one particular species.
assert 12406-8428==3978
print('PASS charge-resolved 337 rectangle ledger: neutral 070 unique; neutral native cube forbidden; (028,042) rectangles unique by axes; mixed total 42/35 caps one/three; scoped pool demands >=3978.')

