#!/usr/bin/env python3
"""Exact public-matrix, finite-image and counting fixtures."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod


def field_rank_probability(Q,d,k,h):
    return Fraction(prod((Q**d-Q**i)*(Q**k-Q**i) for i in range(h)),
                    Q**(d*k)*prod(Q**h-Q**i for i in range(h)))


@lru_cache(None)
def F(e,Q,d,k):
    if e==0 or k==0:
        return Fraction(1)
    return sum(field_rank_probability(Q,d,k,h)*Fraction(1,Q**(k-h))*
               F(e-1,Q,d-h,k-h) for h in range(k+1))


def images(Q,e,d,k,dual=False):
    q=Q**e
    if dual:
        assert q==4 and Q==2
        def plus(x,y):
            return x^y
        def times(x,y):
            return ((x&1)*(y&1))|((((x>>1)*(y&1))^((y>>1)*(x&1)))<<1)
        def dot(a,b):
            val=0
            for x,y in zip(a,b):
                val=plus(val,times(x,y))
            return val
    else:
        def dot(a,b):
            return sum(x*y for x,y in zip(a,b))%q
    sources=list(product(range(q),repeat=d))
    total=count=0
    for cols in product(sources,repeat=k):
        total+=len({tuple(dot(c,s) for c in cols) for s in sources})
        count+=1
    assert Fraction(total,count*q**k)==F(e,Q,d,k)
    return count


def rank_bounds():
    count=0
    for Q in (2,3,4,5,7,8,9,11):
        for d in range(1,7):
            for k in range(1,d+1):
                a=d-k+1
                f=Fraction(Q**(d+1)-Q**(d+1-a),Q**(d+1)-1)
                assert sum(field_rank_probability(Q,d,k,h) for h in range(k+1))==1
                for e in range(1,9):
                    diff=F(e,Q,d,k)-f
                    rate=Fraction(1,Q**(a+(a+1)*e))
                    assert Fraction(9,64)*rate<=diff<=Fraction(32,9)*rate
                    assert F(e,Q,d,k)<F(e-1,Q,d,k)
                    if k==1:
                        assert diff==(1-f)*Fraction(1,Q**((d+1)*e))
                    count+=1
    return count


def forward_joint():
    # P=(2,2) over Z/4, G sends (b,c)->(b,b+c), so B=2.
    # The same augmented uniform input is used for both rows.
    q=4
    vals=range(q)
    raw=Counter()
    symbolic=Counter()
    ref=Counter()
    fair=Counter()
    for s,t,a,b,c,d in product(vals,repeat=6):
        for e in (0,1):  # a *shared* declared finite noise
            raw[(2*(s+t)%q,(a,b),(c,d),(a*s+b*t+e)%q,(c*s+d*t+e)%q)]+=1
            v=(a,(a+b)%q); w=(c,(c+d)%q)
            symbolic[(2*s%q,v,w,(a*s+b*t+e)%q,(c*s+d*t+e)%q)]+=1
    assert raw==symbolic
    for s,a,b,c,d,u,v in product(vals,repeat=7):
        ref[(2*s%q,(a,(a+b)%q),(c,(c+d)%q),(u+a*s)%q,(v+c*s)%q)]+=1
        fair[(s,(a,b),(c,d),u,v)]+=1
    denom=sum(fair.values())
    assert denom==sum(ref.values())
    TV=Fraction(sum(abs(ref[x]-fair[x]) for x in fair),2*denom)
    assert TV==Fraction(1,2)
    return sum(raw.values()), denom


def mixed_rank():
    # In Z/6, a split rank-one space with generator (2,3) contains
    # both columns of diag(2,3), even though neither raw column splits.
    assert (2*2-3*3)%6==1
    assert (4*2%6,4*3%6)==(2,0)
    assert (3*2%6,3*3%6)==(0,3)
    # In Z/4, 2I_2 has zero residual rank but its image has size four
    # and is not cyclic since every image element has order at most two.
    S={(2*a%4,2*b%4) for a,b in product(range(4),repeat=2)}
    assert len(S)==4 and all((2*a%4,2*b%4)==(0,0) for a,b in S)
    return 2


if __name__=="__main__":
    print("PASS exact local matrix image counts:",sum(images(*x) for x in
          ((2,1,2,2),(2,2,2,2),(2,2,3,2),(2,3,2,2),(3,2,2,2),
           (2,2,2,2,True),(2,2,3,2,True))))
    print("PASS uniform finite-level bounds:",rank_bounds())
    print("PASS joint forward/matched reference counts:",forward_joint())
    print("PASS mixed-rank obstructions:",mixed_rank())
