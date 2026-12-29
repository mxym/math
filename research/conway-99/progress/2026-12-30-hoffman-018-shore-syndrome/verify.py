from itertools import combinations,product
from math import comb
for t in range(4):
    n=72-14*t
    assert (42*t+n-28*t)//4==18
    for i in range(5):
        assert i%2==i-2*comb(i,2)+4*comb(i,3)-8*comb(i,4)
    for a,b in product(range(78),repeat=2):
        s=2*t; m2=2*comb(s,2)-3*a-6*b
        m1=14*s-2*m2-3*a-4*b
        m0=77-m1-m2-a-b
        if min(m0,m1,m2)<0:continue
        odd=s+m1+a
        assert odd==15*s-4*comb(s,2)+4*a+8*b
        if t==2:assert n-odd==4*(2-a-2*b)
        if t==3 and not (a or b): assert (m0,m1,m2,n,odd)==(23,24,30,30,30)
for A,B,C in combinations(map(set,combinations(range(6),4)),3):
    if max(map(len,(A&B,B&C,A&C)))<=2:
        assert all(sum(x in S for S in(A,B,C))==2 for x in range(6))
for A,B in combinations(map(set,combinations(range(6),3)),2):
    if A&B:assert min(len(A^B),6-len(A^B))==2
assert (72-14*2,72-14*3)==(44,30)
print('PASS: four integral norms, 77-block parity census, marked triple neighborhoods, all 3+3 colorings; t2 double count and t3 uncolored uniqueness.')
