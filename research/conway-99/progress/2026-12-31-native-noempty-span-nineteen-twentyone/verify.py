from itertools import combinations,product
from fractions import Fraction as F
from math import ceil,comb
def independent(m,n):return sum(comb(m//n+(i<m%n),2)for i in range(n))
for n,k in ((19,4),(21,5)):
 # Polynomial P(w)=(12-w)/4; mean weight in a binary k-subspace <=n/2.
 lower=[ceil(F(3*2**k)-F(2**k*n,8)-3-F(3*h,2)) for h in range(4)]
 assert lower==({19:[7,6,4,3],21:[9,8,6,5]}[n])
 assert independent(8*lower[0],n)>2*comb(lower[0],2)
 assert lower[1]>3 and all(lower[h]>1 for h in [2,3])
 for t in range(3,n//4+1):
  d=min(8-t,12-2*t);need=k-t+1
  assert n-4*t < sum((d+(1<<i)-1)//(1<<i)for i in range(need))
print('PASS even-code prices, occupancy and five Griesmer contradictions.')
N=0
for z in combinations(range(1,16),8):
 S=set(z)
 if any(x^y in S for x,y in combinations(z,2)):continue
 N+=1
 assert any(all((x&v).bit_count()%2 for x in z)for v in range(1,16))
 words=[m for m in range(256)if __import__('functools').reduce(int.__xor__,(v for i,v in enumerate(z)if m>>i&1),0)==0]
 assert sorted(m.bit_count()for m in words)==[0]+[4]*14+[8]
 assert all(any(m!=t and m&t and t.bit_count()==4 for t in words)for m in words if m.bit_count()==4)
assert N==15
print('PASS all 6435 exterior eight-point subsets, 15 sum-free, 14 intersecting weight-four lifts each.')

