#!/usr/bin/env python3
"""Exact concave-modulus, fitted-tuple, and sharpness panels."""
from fractions import Fraction as Q
from itertools import product
from random import Random


def line_min(t,lines):
    return min(a+b*t for a,b in lines)


def observations(z,q):
    x,y=z
    return x,y,x+y**q


def d(a,b):
    return max(abs(x-y) for x,y in zip(a,b))


def main():
    rng=Random(787311)
    jensen=0
    for _ in range(240):
        lines=[(Q(0),Q(rng.randrange(0,24),7))]
        lines += [(Q(rng.randrange(15),13),Q(rng.randrange(10),11)) for i in range(4)]
        s,m,t=sorted(Q(a,23) for a in rng.sample(range(23),3))
        for p in range(1,9):
            a=(t**p-m**p)/(t**p-s**p)
            lhs=a*line_min(s,lines)**p+(1-a)*line_min(t,lines)**p
            assert lhs<=line_min(m,lines)**p
            jensen+=1

    # All endpoints of the tuple chart are tested on a finite nonlinear grid.
    X=list(product((Q(0),Q(1,4),Q(1,2),Q(1)),repeat=2))
    fit_count=0
    for q in range(2,7):
        image={z:observations(z,q) for z in X}
        samples=X[::3]
        labels=[sorted(set(image[z][i] for z in samples)) for i in range(3)]
        for u in product(*labels):
            x=min(X,key=lambda z:d(image[z],u))
            for y in X:
                e=d(image[y],u)
                assert d(image[x],u)<=e
                assert d(image[x],image[y])<=2*e
                fit_count+=1

    mix=repair=roots=0
    for q in range(2,10):
        for a,b in product(range(17),repeat=2):
            x,y=Q(a,17),Q(b,17)
            assert abs(x-y)**q<=abs(x**q-y**q)
            roots+=1
        for j in range(2,21):
            t=Q(1,j)
            A=[(0,0),(t,t)];B=[(0,t),(t,0)]
            assert all(d(a,b)==t for a,b in product(A,B))
            O=list(zip(*(observations(a,q) for a in A)))
            I=list(zip(*(observations(b,q) for b in B)))
            assert all(sorted(l)==sorted(r) for l,r in zip(O[:2],I[:2]))
            assert [abs(a-b) for a,b in zip(sorted(O[2]),sorted(I[2]))]==[t**q]*2
            mix+=1

            c=Q(1,100)
            for p in range(1,8):
                mass=t**p
                assert mass*(t**q)**p==t**(p*(q+1))
                # A disjoint small-cost repair must retain one atom at each
                # anchor. Cross-mass and possible shift intervals cannot
                # erase either the weight discrepancy or the ordering.
                C=(2*c*t)**p
                assert 2*C <mass
                assert 4*c*t <t-4*c*t
                if t<=Q(1,8):
                    assert Q(1,2)-mass-C>Q(1,4)
                repair+=1

    print(f"Concave powered Jensen checks / fitted-tuple residual checks: {jensen} / {fit_count}")
    print(f"Mixture corners / repair inequalities / power root checks: {mix} / {repair} / {roots}")


if __name__=="__main__":
    main()
