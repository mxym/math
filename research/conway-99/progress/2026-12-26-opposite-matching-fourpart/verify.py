from itertools import combinations_with_replacement
from math import comb
def T(m):
 q,r=divmod(m,4)
 return 4*comb(q,2)+r*q
def d(m):return 2*(m-5)-T(m)+T(m-5)
assert [d(m) for m in range(6,10)]==[0,1,2,2]
assert d(10)==3
for m in range(6,100):assert d(m+4)-d(m)==3 and d(m)>=0
assert [s for s in range(73,87) if s%7==6]==[76,83]
assert [2*s-125 for s in (76,83)]==[27,41]
assert (5**3*(5-4))%7==6
o=[]
for v in combinations_with_replacement(range(7,26),5):
 if sum(v) not in (76,83) or sum(d<19 for d in v)<2:continue
 if (18-3*sum((18-d)**2 for d in v))%7 not in (0,3,5,6):continue
 if sum(max(0,(25-d)//7) for d in v)==2:o.append(v)
assert o==[(12,12,19,19,21),(12,12,19,20,20),(12,13,19,19,20),(12,14,19,19,19),(13,13,19,19,19)]
print("PASS: all four indefinite induction classes, m=10 exception, native distance sums and five actual low-price necessary radius multisets")
