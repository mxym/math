#!/usr/bin/env python3
"""Integer witnesses and exact finite probability accounting."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def pairs(P):
    return [(p,q) for p in P for q in P if p!=q]
def witnesses(H,P):
    # Two fixed valuation types of I=(x^2,y^3), zero third expenditure.
    W=[(p*q**3,p*q**2,1) for p,q in pairs(P)]
    weights=[prod(h//a for h,a in zip(H,A)) for A in W]
    assert all(c>0 for c in weights)
    total=sum(weights)
    hist={}
    for x,y,z in product(*(range(1,h+1) for h in H)):
        n=sum(all(u%a==0 for u,a in zip((x,y,z),A)) for A in W)
        if n:
            assert gcd(x*x,y**3)>50
        hist[n]=hist.get(n,0)+1
    assert sum(n*k for n,k in hist.items())==total
    assert max(hist)>=1
    assert sum(k for n,k in hist.items() if n)>=F(total,max(hist))
    assert sum(hist.values())==prod(H)
    return len(W),len(hist),sum(k for n,k in hist.items() if n),total

n=w=o=union=mass=0
for H,P in (((90,46,1),(2,3)),((380,81,1),(2,3,5)),
             ((460,140,1),(2,3,5)),((510,166,1),(2,3,5))):
    k,j,u,a=witnesses(H,P)
    n+=1
    w+=k
    o+=j
    union+=u
    mass+=a
assert mass>union
print("two-prime witness panels, words, occupancies, union and incidence:",n,w,o,union,mass)

panels=0
for T in (3,4,6,8,10,12):
    for d in (2,3,4):
        for cn,cd in ((1,1),(3,2),(7,4)):
            H=cn*T//cd
            assert sum(gcd(*x)>T for x in product(range(1,H+1),repeat=d))==H-T
            panels+=1
print("same exponent vectors, feasibility-boundary finite panels:",panels)
