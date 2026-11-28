#!/usr/bin/env python3
"""Finite, non-targeted fixtures for the circuit compression paper."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, exp, factorial, log, log1p, pi, sqrt


def zero(A, u):
    return all(sum(x*y for x, y in zip(row, u)) == 0 for row in A)


def det(A):
    A = [list(map(Q,row)) for row in A]
    n = len(A)
    d = Q(1)
    for i in range(n):
        k = next((k for k in range(i,n) if A[k][i]), None)
        if k is None:
            return 0
        if k != i:
            A[k], A[i] = A[i], A[k]
            d = -d
        d *= A[i][i]
        for j in range(i+1,n):
            v = A[j][i] / A[i][i]
            for l in range(i+1,n):
                A[j][l] -= v*A[i][l]
    return d


def is_tu(A):
    return all(det([[A[i][j] for j in js] for i in ii]) in (-1,0,1)
               for k in range(1,min(len(A), len(A[0]))+1)
               for ii in combinations(range(len(A)), k)
               for js in combinations(range(len(A[0])), k))


def inc(edges):
    return tuple(tuple(int(v == b)-int(v == a) for a,b in edges)
                 for v in sorted({x for e in edges for x in e}))


def support(v):
    return frozenset(i for i,x in enumerate(v) if x)


def fixtures():
    yield "cactus", inc(((0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5)))
    yield "theta", inc(((0,1),(1,3),(0,2),(2,3),(0,3)))
    yield "K4", inc(tuple(combinations(range(4),2)))
    # Rows are the oriented 4 fundamental cycles after choosing the
    # five-edge double-star spanning tree in K3,3; its nullspace consists
    # of signed cuts of K3,3, a cographic non-graphic regular matroid.
    edges = tuple((u,v) for u in range(3) for v in range(3,6))
    yield "cographic K3,3", tuple(tuple(
        int(e==(0,3)) + int(e==(u,v)) - int(e==(u,3)) - int(e==(0,v))
        for e in edges) for u in (1,2) for v in (4,5))


def exact_fixture(name, A):
    n = len(A[0])
    assert is_tu(A)
    vsets = [(support(v),v) for v in product(range(-1,2), repeat=n)
             if any(v) and next(x for x in v if x)==1 and zero(A,v)]
    cir = [(C,v) for C,v in vsets if not any(D<C for D,u in vsets)]
    assert len({C for C,v in cir})==len(cir)
    common = [sum(1+(e%3) for e in C) for C,v in cir]
    retain = []
    for i,(C,v) in enumerate(cir):
        if all(C.isdisjoint(cir[j][0]) for j in retain):
            retain.append(i)
    q = Q(2,3)
    chosen = set(retain)
    gram = lambda u: sum((1+i%3)*x*x for i,x in enumerate(u))
    pd = Counter()
    slack = 0
    for u in product(range(-2,3), repeat=n):
        if not zero(A,u):
            continue
        v = list(u)
        m = [0]*len(cir)
        while any(v):
            ix, sg = next((ix,sg)
                     for ix,(C,c) in enumerate(cir)
                     for sg in (-1,1)
                     if all(v[e]*sg*c[e] >= 1 for e in C))
            assert not m[ix] or m[ix]*sg>0
            m[ix] += sg
            v = [x-sg*y for x,y in zip(v,cir[ix][1])]
        assert tuple(sum(m[i]*c[e] for i,(C,c) in enumerate(cir))
                     for e in range(n)) == u
        weight = sum(common[i]*(m[i]**2 if i in chosen else abs(m[i]))
                     for i in range(len(cir)))
        a = gram(u)
        assert a >= weight
        # Test genuine Fourier membership, independently of decomposition.
        mult = [u[min(cir[i][0])]*cir[i][1][min(cir[i][0])] for i in retain]
        fitted = tuple(sum(mul*cir[i][1][e] for mul,i in zip(mult,retain))
                       for e in range(n))
        if fitted != u:
            assert any(m[i] for i in range(len(cir)) if i not in chosen)
            pd[a] += 1
            slack += (a>weight)
        else:
            assert a==sum(common[i]*mul**2 for i,mul in zip(retain,mult))
    nrg = sum((cnt*q**(2*a) for a,cnt in pd.items()), Q(0))
    th, oth = Q(1), Q(1)
    for i,w in enumerate(common):
        s = q**(2*w)
        if i in chosen:
            th *= 1+2*sum((s**(j*j) for j in range(1,4)),Q(0))+2*s**16/(1-s**9)
        else:
            oth *= (1+s)/(1-s)
    assert nrg <= th*(oth-1)
    if len(retain)==len(cir):
        assert nrg==0
    return len(cir), len(retain), sum(pd.values()), slack


def pairing_ratios():
    cases = 0
    for d in range(3,10):
        for n in (10,12,20,44):
            ratio = Q(d*n, d*n-1)
            for j in range(1,n):
                ratio *= Q((n-j)*d,d*n-2*j-1)
                assert 0 < ratio <= Q(d*n,d*n-1)
                cases += 1
    return cases


def circle(a, n=4096):
    k = [1+2*sum(a**(j*j)*cos(2*pi*j*x/n) for j in range(1,14))
         for x in range(n)]
    h = [sqrt(x) for x in k]
    l = [log(x) for x in k]
    H = sum(h)/n
    mean = sum(x*y for x,y in zip(l,h))/sum(h)
    var = sum((x-mean)**2*y for x,y in zip(l,h))/sum(h)
    third = sum(abs(x-mean)**3*y for x,y in zip(l,h))/sum(h)
    return log(H)/a**2, mean/a**3, var/a**2, third/a**3


def constant_checks():
    for a in (.05,.025,.0125,.00625):
        hh,mm,vv,tt = circle(a)
        assert abs(hh+.25) < 2*a*a and abs(mm)<2*a
        assert abs(vv-2)<8*a*a and .5<tt<5
    for z in (.9,.99,.999,.9999):
        M=(-log1p(-z)-z-z*z/2)/2
        L=-log1p(-z)
        assert abs(M-L/2+.75) <= 1-z
        eps=1-z
        target=exp(3/16)*2*sqrt(2/pi)
        val=(2/sqrt(pi*M))*exp(-M/4)*sqrt(L)/eps**.125
        assert abs(val-target)<(3 if z==.9 else 1)
    # Direct integral of the unit-width overlap test on its two halves.
    integral=2*sum(exp(-(i+.5)*.001/2)*.001 for i in range(50000))
    assert abs(integral-4)<1e-7
    return 9


if __name__ == "__main__":
    for name,A in fixtures():
        print("PASS finite circuits/retained/tail/slack", name, exact_fixture(name,A))
    print("PASS pairing ratios", pairing_ratios())
    print("PASS tilt/normalization constants", constant_checks())
