"""Exact elementary checks for opposite-face block arithmetic. No host search."""
from itertools import product
from math import comb
def outer_inner_min(size):
    # Two 24-site deviations, each balanced +/- with at most three per sign.
    return -size
for o in range(4):
    assert (36-(12-o))//5 <= (4 if o==0 else 5)
    for q in range(4):
        lower = 24 - 2*min(o,q)
        assert (72-lower)//5 <= 10
kinds = {}
for m,n,cap in ((1,2,5),(2,2,10)):
    vals=[p for p in product(range(4),repeat=m*n) if sum(p)<=cap]
    short=min(sum(3-e for e in p) for p in vals)
    assert short == (1 if m==1 else 2)
    assert all(p.count(2)>=short for p in vals if min(p)>=2)
    kinds[m,n]=(len(vals),short)
# Include both orientations of opposite receipts at e=2.
assert [e for e in range(4) if 3+2+e==6]==[1]
# Verify common-neighbor identity polynomials and convex 20-set cap at every e.
for j in range(15): assert comb(j,2)==j-1+(j-1)*(j-2)//2
for d in range(11): assert comb(d+4,2)==comb(d,2)+4*d+6
assert max(k for k in range(92) if 29-5*k>=0)==5
def convex(t,s):
    d,r=divmod(t,s)
    return (s-r)*comb(d,2)+r*comb(d+1,2)
allowed=[e for e in range(191) if convex(2*e,20)<=57+3*e]
assert max(allowed)==51 and convex(104,20)==220 and 57+3*52==213
assert all(comb(d,2)>=2*d-3 for d in range(21))
assert 5+3*5==20 and 10+2*21==52
assert 28*(9-((6-3+1)//2))==196
assert [(k//2)*(k-2) for k in (2,3,4)]==[0,1,4]
print("PASS blocks",kinds,"density",max(allowed),"Fano",196,"native028",20)
