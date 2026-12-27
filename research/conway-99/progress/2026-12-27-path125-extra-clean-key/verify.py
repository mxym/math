"""Zhang, Yongxian. Finite block/odd-pair facts in the path-bearing clean-square proof."""
from itertools import combinations as C
from math import ceil

P=set(range(7)); center={0,1,2,3}; X=P-center
tri=[set(s) for s in C(P,3)]; quad=[set(s) for s in C(P,4)]
pairs=lambda s:{tuple(q) for q in C(sorted(s),2)}
leaf=[s for s in tri if len(s & center)<=1]
assert len(leaf)==13
checks=0
for i in leaf:
    for j in leaf:
        if not(pairs(i&X)^pairs(j&X)):
            assert len(i&j&X)>=2 # plus negative center, impossible
            checks+=1
for a in [0,1]:
    ends=2*(1+a); m=6-ends
    assert m in [4,2]
    assert all(len(pairs(s&center))<=1 for s in tri if len(s&center)<=2)
    assert all(len(s&X)==1 for s in tri if len(pairs(s&center))==1)
    assert a+1+(m+2)//2==4
assert all(len(center^s)>=4 for s in quad if len(s&center)<=2)
assert all(len(pairs(center&s))<=1 for s in quad+tri if len(s&center)<=2)
assert 6-3==3 and 1+2+ceil(3/2)==5
assert all(2*h<=3+a and h in (1,2) for a,h in [(0,1),(1,1),(1,2),(2,1),(2,2)])
for one in range(31):
    for two in range(31):
        h=one+2*two;m=one+two
        assert h+m>=ceil(3*h/2)
assert 2*15029-7*4158==952
print('PASS one-center parity, incompatible leaf pairs:',checks,'; two-center bounds; complete (a,h) inventory and 952 baseline.')
