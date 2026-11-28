#!/usr/bin/env python3
"""Exact shifted-binomial, digit lattice, and literal residual checks."""
from itertools import product
from math import comb


def choose(k,r):
    x=1
    for j in range(r):
        x=x*(k-j)//(j+1)
    return x


def sub(a,b):
    return tuple(u-v for u,v in zip(a,b))


def add(a,b):
    return tuple(u+v for u,v in zip(a,b))


def polynomial(c,j):
    return tuple(sum(choose(j,k)*a for k,a in enumerate(w)) for w in zip(*c))


def discrete_coeffs(points):
    out=[]
    while points:
        out.append(points[0])
        points=list(map(sub,points[1:],points[:-1]))
    return out


def finite_difference_suite():
    panels=relations=0
    for d in range(1,7):
        orig=[tuple(7*(i-k)+(-1)**(i+k)*(i+1) for i in range(d))
              for k in range(d)]
        for anchor in range(-13,14):
            at=[polynomial(orig,j) for j in range(anchor,anchor+d)]
            shifted=discrete_coeffs(at)
            # Translate back using negative binomial arguments as needed.
            exact=discrete_coeffs([polynomial(shifted,j-anchor) for j in range(d)])
            assert exact==orig
            panels+=1
            for j in range(-24,25):
                assert polynomial(shifted,j-anchor)==polynomial(orig,j)
                relations+=1
    return panels,relations


def step(x,sign):
    return tuple(sign*(v+(x[j+1] if j+1<len(x) else 0)) for j,v in enumerate(x))


def orbit(d,N,D,sign):
    zero=(0,)*d
    P=[zero]
    for _ in range(N):
        P=[add(step(x,sign),a) for x in P for a in D]
    return P


def iter_step(x,sign,m):
    for j in range(m):
        x=step(x,sign)
    return x


def read(x,rows):
    return tuple(sum(a*b for a,b in zip(x,r)) for r in rows)


def split_suite():
    classes=prefixes=reject_phases=0
    for d in (1,2,3):
        tail=(0,)*(d-1)
        cubes=[(tail+(-1,),tail+(1,))]
        if d>=2:
            cubes.append((tail+(-1,),tail+(1,),(2,)+(0,)*(d-2)+(3,)))
        full=tuple(tuple(int(i==j) for j in range(d)) for i in range(d))
        partial=[full,full[:1],full[-1:],()]
        for sign,D,rows,n,m in product((1,-1),cubes,partial,range(1,6),range(1,6)):
            P=orbit(d,n,D,sign);Q=orbit(d,m,D,sign)
            left=[read(iter_step(x,sign,m),rows) for x in P]
            right=[read(tuple(-a for a in y),rows) for y in Q]
            literal={tuple(j for j,b in enumerate(right) if b==a) for a in left}
            common=set(left)&set(right)
            assert len(literal)==len(common)+int(bool(set(left)-common))
            classes+=len(literal);prefixes+=len(P)
            # The chosen digit alphabets differ by 2Z^d on the full orbit.
            if rows==full:
                offsets=read(orbit(d,n+m,(D[0],),sign)[0],rows)
                if any(a%2 for a in offsets):
                    assert literal=={()}
                    reject_phases+=1
    return classes,prefixes,reject_phases


def parity_suite():
    cases=accept=0
    for d in range(1,15):
        pos=(0,)*d
        neg=(0,)*(d-1)+(-1,)
        T=1<<d.bit_length()
        for t in range(257):
            assert pos==tuple(-comb(t,d-j) if t>=d-j else 0 for j in range(d))
            ok=not any(v%2 for v in pos)
            assert ok==(t%T==0)
            cases+=1;accept+=ok
            pos=add(step(pos,1),neg)
    return cases,accept


print("shifted binomial panels and identities:",*finite_difference_suite())
print("literal residual classes, original prefixes, exact reject phases:",*split_suite())
print("binary carry congruence cases and compatible lengths:",*parity_suite())
