from itertools import product
from fractions import Fraction as F
for v in product([-1,1],repeat=4):
 d=[i for i in range(3) if v[i]==v[i+1]]
 if any(i+1 in d for i in d):continue
 term=F((v[0]-v[1]+v[2]-v[3])**2,4)
 assert 4-term<=sum([3,4,3][j]for j in d)
 if all(not (v[j]==v[(j+1)%4]==v[(j+2)%4]) for j in range(4)):
  d4=sum(v[j]==v[(j+1)%4]for j in range(4))
  assert 4*term==16-8*d4
for t in range(0,25,4):
 assert 16*(56+t)>864+14*t
 assert (864+14*t)-15*(56+t)==24-t
 for s in range(3):assert 96+t-10*(4-2*s)==56+t+20*s
assert 28+23-28==23 and set([0,14,-14,28,-28]).isdisjoint([7])
print("PASS: exact four-interval defects, 36/40 Bessel charges, m<=15, endpoint slack and shared double-flag payments.")
