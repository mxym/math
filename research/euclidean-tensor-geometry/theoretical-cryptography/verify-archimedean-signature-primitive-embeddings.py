#!/usr/bin/env python3
"""Exact finite fixtures for mixed real and complex metric restrictions."""
from itertools import combinations_with_replacement, product
from random import Random

F = 1009


def pivots(columns):
    rows = {}
    for v in columns:
        v = [a % F for a in v]
        for i in range(len(v)):
            a = v[i]
            if not a:
                continue
            if i in rows:
                u = rows[i]
                v = [(x-a*y) % F for x,y in zip(v,u)]
            else:
                rows[i] = [x*pow(a,-1,F) % F for x in v]
                break
    return len(rows)


def pullbacks(X):
    for A,B in X:
        r,d = len(A),len(A[0])
        C = list(combinations_with_replacement(range(d),2))
        for i in range(r):
            yield [A[i][s]*A[i][t]+B[i][s]*B[i][t] for s,t in C]
        for i in range(r):
            for k in range(i):
                yield [A[i][s]*A[k][t]+A[k][s]*A[i][t]+
                       B[i][s]*B[k][t]+B[k][s]*B[i][t] for s,t in C]
                yield [B[i][s]*A[k][t]+A[k][s]*B[i][t]-
                       A[i][s]*B[k][t]-B[k][s]*A[i][t] for s,t in C]


def real_columns(X):
    r,d = len(X),len(X[0])
    P = list(combinations_with_replacement(range(d),2))
    for i in range(r):
        yield [X[i][s]*X[i][t] for s,t in P]
    for i in range(r):
        for k in range(i):
            yield [X[i][s]*X[k][t]+X[k][s]*X[i][t] for s,t in P]


def predicted(a,b,r,d):
    N = a+2*b
    D = d*(d+1)//2
    P = a*r*(r+1)//2+b*r*r
    if N>=4:
        return min(D,P)
    if d<=r:
        return D
    if d>=2*r:
        return P
    k = d-r
    l = max(0,2*k-r)
    excess = {(1,0):D-P,(2,0):k*k,(0,1):k*(k+1),
              (3,0):l*(l-1)//2,(1,1):l*(l+1)//2}[(a,b)]
    return D-excess


def rank_table():
    rng = Random(680480)
    count = 0
    sig = [(a,b) for a,b in product(range(6),range(4))
           if 1<=a+2*b<=8]
    for (a,b),r in product(sig,range(1,5)):
        P = a*r*(r+1)//2+b*r*r
        z = 0
        while (z+1)*(z+2)//2<=P:
            z += 1
        for d in sorted({r,r+1,2*r-1,2*r,2*r+1,z,z+1}):
            def mat():
                return [[rng.randrange(F) for _ in range(d)] for _ in range(r)]
            X = [mat() for _ in range(a)]
            Y = [(mat(),mat()) for _ in range(b)]
            R = pivots([v for A in X for v in real_columns(A)]+list(pullbacks(Y)))
            assert R==predicted(a,b,r,d), (a,b,r,d,R)
            count += 1
    # Cubic exception: the two signatures have the same total real dimension
    # but genuinely different behavior at d-r=2, 2(d-r)-r=1.
    assert predicted(3,0,3,5)==15
    assert predicted(1,1,3,5)==14
    # A nominally overparameterized totally real quadratic case can fail.
    assert predicted(2,0,4,5)==14<15 and 2*(4*5//2)>=15
    return count


def codim(a,b,r,s):
    u = min(r,(s+1)//2)
    gam = r*u-u*(u-1)//2
    c = r*s-s*s//4 if s<=2*r else r*r
    return a*gam+b*c,gam,c


def incidence_arithmetic():
    n = 0
    for a,b,r in product(range(9),range(7),range(1,21)):
        N = a+2*b
        if N<4:
            continue
        P = a*r*(r+1)//2+b*r*r
        for d in range(2*r,70):
            D = d*(d+1)//2
            for s in range(1,d+1):
                C,_,_ = codim(a,b,r,s)
                H = s*(2*d-s+1)//2
                assert H-C <= max(D-P,0), (a,b,r,d,s)
                n += 1
    test = 0
    for r,s in product(range(1,30),range(1,40)):
        G = max(u*(s-u)-u*(u+1)//2+r*u
                for u in range(min(r,s//2)+1))
        C, gam, _ = codim(1,0,r,s)
        assert C==gam==r*s-G
        test += 1
    return n,test


if __name__=="__main__":
    print("PASS mixed exact modular witnesses:",rank_table())
    print("PASS all finite incidence inequalities / isotropic-block maxima:",
          incidence_arithmetic())
