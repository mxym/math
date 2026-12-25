"""Exact local prices. No graph search or floating point."""
from fractions import Fraction as F
from itertools import product
# Same-side negative pair -> genuine 016 pair at impossible product 7.
assert 16+16-10==22
assert 26+22-2*16==16 and (16+16-18)//2==7
# Use a=w-h0 and project out the two perpendicular real axes h0,a.
# scale the residual Gram entries by 20/7.
def entry(dot,b,c):return F(20,7)*(dot-F(2*2,16)-F(b*c,70))
assert entry(16,14,14)==37
assert entry(2,14,14)==-3
assert entry(2,14,-14)==13 and entry(-5,14,-14)==-7
good=[]
for d,k in product(range(1,14),repeat=2):
    a,b=d-1,k-1
    # p=0 with a=0 or b=0 must still enforce the single-shore bound.
    assert 40-3*a>=0 and 40-3*b>=0
    if a*b:
        assert (169*a*b<=(40-3*a)*(40-3*b))==((4*d-1)*(4*k-1)<=169)
    if (4*d-1)*(4*k-1)<=169:good.append((d,k))
assert min(F(1,a)+F(1,b) for a,b in good)==F(7,12)
assert [(a,b) for a,b in good if F(1,a)+F(1,b)==F(7,12)]==[(3,4),(4,3)]
assert [22-7*k for k in range(2,7)]==[8,1,-6,-13,-20]
assert 2*22-2*20==4
assert (2*22-2*13)==18
print("PASS: no same-vertex minus-five wedge, residual Gram and 169-degree price, reciprocal 7/12, r8 split weights")
