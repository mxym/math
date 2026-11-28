#!/usr/bin/env python3
"""Exact local lattice indices and downset kernel corrections."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def gcd_minors(v):
    z = [a*d-b*c for (a,b),(c,d) in combinations(v,2)]
    assert all(x.denominator == 1 for x in z)
    return gcd(*map(int,z))


arithmetic = 0
for m,n in product(range(2, 8), range(2, 8)):
    # A=QxQ; opposite p=2 corners preserve a constant odd index of 3.
    v = [(F(2)**(i-j+n-1), F(2)**(j-i+m-1)) for i,j in product(range(m),range(n))]
    assert gcd_minors(v) == 3
    # A=Q[e]/e^2; p=2 and p=3, nilpotents retained, residual covolume 2.
    v = [(2**(m-1-i)*3**(n-1-j), (i+2*j)*2**(m-1-i)*3**(n-1-j))
         for i,j in product(range(m),range(n))]
    assert gcd_minors(v) == 2
    arithmetic += 2


def add(out, g, s):
    for alpha, x in g.items():
        assert alpha in out
        out[alpha] += s*x


def qshift(i, start):
    g = {}
    for j, c in enumerate([1, -2, 1]):
        a = list(start)
        a[i] += j
        g[tuple(a)] = c
    return g


def observe(f):
    return sum(f.values()), sum((i+j)*a for (i,j),a in f.items())


rng = Random(7129)
cases = 0
downsets = [{(i,j) for i,j in product(range(m+1),repeat=2) if
             i+j<=m} for m in range(2,7)]
downsets += [{(i,0) for i in range(9)} | {(0,j) for j in range(7)}]
for D in downsets:
    kernels = [{(1,0):1,(0,1):-1}]
    if (1,1) in D:
        kernels.append({(1,1):1,(0,1):-2,(0,0):1})
    shifts = []
    for i in range(2):
        for alpha in sorted(D):
            if alpha[i] >= 2:
                a = list(alpha)
                a[i] -= 2
                shifts.append(qshift(i, tuple(a)))
    for _ in range(12):
        c = {a:F(10) for a in D}
        f, f0 = dict(c), dict(c)
        for g in shifts + kernels:
            add(f,g,F(rng.randrange(-4,5),20))
            add(f0,g,rng.randrange(-20,21))
        assert min(f.values()) >= F(11,2) and max(f.values()) <= 20-F(11,2)
        assert observe(f) == observe(f0)
        w = {a:f[a]-f0[a] for a in D}
        cand = dict(f0)
        for i in range(2):
            for a in sorted(D,key=lambda a:a[i],reverse=True):
                if a[i] >= 2:
                    b = list(a)
                    b[i] -= 2
                    g = qshift(i,tuple(b))
                    v = w[a]
                    add(w,g,-v)
                    add(cand,g,(v+F(1,2))//1)
        for g, lead in zip(kernels, [(1,0),(1,1)]):
            v = w[lead]
            add(w,g,-v)
            add(cand,g,(v+F(1,2))//1)
        assert not any(w.values())
        assert all(a.denominator==1 and 0<=a<=20 for a in cand.values())
        assert max(abs(f[a]-cand[a]) for a in D) <= F(11,2)
        assert observe(cand)==observe(f)
        cases += 1

for H,N in [(10,30),(20,52),(100,200)]:
    f = [F(H-1,2), F(H,2), F(H+1,2)]
    y = sum(f), f[1]+N*f[2]
    assert all(x.denominator==1 for x in y)
    assert all(not 0<=y[1]-N*c<=H for c in range(H+1))

print(f"normalized lattice indices by gcds of minors: {arithmetic}")
print(f"exact lower-set inset witnesses: {cases}; arbitrary sparse failures: 3")
