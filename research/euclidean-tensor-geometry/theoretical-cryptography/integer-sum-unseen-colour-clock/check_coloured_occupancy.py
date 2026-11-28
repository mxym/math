"""Exact finite occupancy, colour clocks, and quotient orders."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod


def multinomial(parts):
    return factorial(sum(parts))//prod(factorial(v) for v in parts)


def colour_clock():
    cases=checks=0
    cells=((0,1),(2,),(3,4))
    labels=(0,0,1,2,3,4)
    for hits in product(range(1,5),repeat=len(labels)):
        last={a:max(t for t,b in zip(hits,labels) if b==a) for a in set(labels)}
        time=max((sorted([last[a] for a in C],reverse=True)[1] if len(C)>1 else 0)
                 for C in cells)
        for m in range(5):
            counts=Counter(a for a,t in zip(labels,hits) if t>m)
            size=prod(multinomial([counts[a] for a in C]) for C in cells)
            assert (size==1)==(m>=time)
            checks+=1
        cases+=1
    return cases,checks


def occupancy_thinning():
    panels=checks=0
    for n in range(1,15):
        for q0,q1 in ((Q(2,3),Q(1,5)),(Q(1,3),Q(1,9)),(Q(1,2),Q(1,2))):
            for kept in range(n+1):
                s=Q(0)
                for old in range(kept,n+1):
                    # Binomial survivors at the initial level, then thinning.
                    f=comb(n,old)*q0**old*(1-q0)**(n-old)
                    g=comb(old,kept)*(q1/q0)**kept*(1-q1/q0)**(old-kept)
                    s+=f*g
                    # Equivalently the exact three-category multinomial.
                    assert f*g==multinomial((kept,old-kept,n-old))*q1**kept*(q0-q1)**(old-kept)*(1-q0)**(n-old)
                    checks+=1
                assert s==comb(n,kept)*q1**kept*(1-q1)**(n-kept)
            panels+=1
    return panels,checks


def class_cdf():
    trials=0
    for sizes in product(range(5),repeat=3):
        for miss in (Q(1,2),Q(1,5),Q(1,11)):
            q=1-miss
            values=[[comb(k,i)*miss**i*q**(k-i) for i in range(k+1)] for k in sizes]
            exact=Q(0)
            for c in product(*[range(k+1) for k in sizes]):
                if multinomial(c)==1:
                    exact+=prod(v[i] for v,i in zip(values,c))
            assert exact==q**sum(sizes)*(1+sum(q**(-k)-1 for k in sizes))
            trials+=1
    return trials


if __name__ == "__main__":
    print("coloured first-hit vectors / quotient singleton tests:", *colour_clock())
    print("binomial thinning panels / exact subdivision identities:", *occupancy_thinning())
    print("within-class non-ambiguity probabilities:", class_cdf())
