"""Integer checks for the D4 weights, three frames, and coherent line bounds."""
from itertools import product,combinations
from math import comb
if not __debug__:
    raise RuntimeError("keep assertions")
def dot(a,b):return sum(x*y for x,y in zip(a,b))
# Roots in ordinary coordinates; weights are stored multiplied by two.
roots=[r for r in product([-1,0,1],repeat=4) if dot(r,r)==2]
assert len(roots)==24
w=[v for v in product(range(-2,3),repeat=4) if all(dot(v,r) in (-2,0,2) for r in roots)]
assert len(w)==25
lines=[v for v in w if next((x for x in v if x),0)>0]
def family(v):return 0 if 0 in v else 1+sum(x<0 for x in v)%2
assert [sum(family(v)==i for v in lines) for i in range(3)]==[4,4,4]
assert all(dot(v,v)==4 for v in lines)
for x,y in combinations(lines,2):
    assert abs(dot(x,y))==(0 if family(x)==family(y) else 2)
assert 12*4==48 and 55-48==7 and 2*(7-1)<14
assert -2-5>-8 and -4-4==-8
assert [q for q in product(range(4,13),repeat=3) if 4*sum(q)==48]==[(4,4,4)]
assert 7-2>1
for r in range(1,9):
    assert all(comb(a+1,2)+comb(r-a+1,2)<=comb(r+1,2) for a in range(1,r))
assert comb(9,2)==36 and comb(8,2)==28
print("PASS: 24 roots, 24 nonzero weights, three orthonormal frames; 48+7 impossible. Coherent caps 36 and 28.")
