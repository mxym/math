#!/usr/bin/env python3
"""Exact finite deletion sums and first-term damping checks."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_weighted_quadratic_phase import (
    r, Z, I, plus, mul, sub, norm2, scale, prod, sum_, inv, poly,
    prepare, direct
)

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

PH=[I,(F(0),F(1)),r(-1),(F(0),F(-1))]

def verify(P,B,E):
    n=len(P)
    E={e:r(-1) for e in E}
    mu=sum(P[a]*P[b] for a,b in E)
    neighborhood=[F(0)]*n
    for a,b in E:
        neighborhood[a]+=P[b]
        neighborhood[b]+=P[a]
    tau=max(neighborhood,default=0)
    assert tau<=F(1,1<<20)
    affected={x for e in E for x in e}
    F0,U=prepare(P,B,E)
    if U is None:
        assert any(F0[i]==Z for i in range(n) if i not in affected)
        assert direct(P,B,E)==Z
        return False
    Y=(1<<n)-1
    v={W:sum_(poly(P,B,E,W=W)) for W in range(1<<n)}
    assert all(x!=Z for x in v.values())
    assert mul(prod(F0),v[Y])==direct(P,B,E)
    # The ordered deletion ratios quantify the linearization independently
    # of computing a logarithm.
    D=[]
    while Y:
        bit=Y&-Y
        j=bit.bit_length()-1
        q=sub(mul(v[Y],inv(v[Y^bit])),I)
        assert norm2(q)<=(128*tau*P[j])**2 if j in affected else q==Z
        D.append(q)
        Y^=bit
    lead=scale(sum_(mul(U[a],U[b]) for a,b in E),-2)
    err0=sub(sum_(D),lead)
    assert norm2(err0)<=(9216*tau*mu)**2
    assert sum(norm2(x) for x in D)<=7168*tau*mu
    x=direct(P,B,E)
    # In these tiny fixtures an even stronger upper bound holds:
    # e^(-mu) >= 1-mu.
    assert norm2(x)<=(1-mu)**2
    # Approximate exp(lead) by 1+lead with a rigorous uniform tail for
    # its tiny finite argument, to check the input-scale estimate.
    tail=F(1,1<<20)**2
    assert norm2(lead)<=F(1,1<<20)**2
    base=mul(prod(F0),plus(I,lead))
    assert norm2(sub(x,base))<=(16384*tau+tail)**2
    return True

if __name__=="__main__":
    rng=Random(709127)
    count=0
    for j in range(35):
        n=2+j%5
        E=[e for e in combinations(range(n),2) if rng.randrange(3)==0]
        P=[F(rng.randrange(0,5),1<<29) for i in range(n)]
        B=[rng.choice(PH) for i in range(n)]
        count+=verify(P,B,E)
    assert not verify([F(1,2),F(1,1<<26)],[r(-1),I],[])
    print("PASS",{"exact_weighted_graphs":count,"isolated_zero":True})
