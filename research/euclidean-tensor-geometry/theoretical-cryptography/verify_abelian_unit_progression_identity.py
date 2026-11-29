#!/usr/bin/env python3
"""Finite and large-encoding checks for abelian-unit-progression-identity.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random

from sympy import Matrix, diag
from sympy.matrices.normalforms import hermite_normal_form


def add(x, y, ns):
    return tuple((a+b) % n for a, b, n in zip(x, y, ns))


def scale(t, x, ns):
    return tuple(t*a % n for a, n in zip(x, ns))


def order(v, ns):
    return lcm(*(n//gcd(a,n) for a,n in zip(v,ns)))


def hmat(M):
    return tuple(int(v) for v in M)


def signature(ns, A, pieces):
    D = diag(*ns)
    full, live = [], []
    for L, v in pieces:
        q = order(v, ns)
        if q == 1:
            continue
        if L % q == 0:
            full.append(Matrix(v))
        else:
            assert gcd(L,q) == 1
            live.append((L,v))
    M = hermite_normal_form(Matrix.hstack(D,*full))
    # Canonical entries in Q/Z are Fractions in [0,1).
    inv = M.inv()
    def lift(v):
        return tuple(F(x) % 1 for x in inv*Matrix(v))
    phase = list(lift(A))
    B, pp = Counter(), defaultdict(lambda: 1)
    for L,v in live:
        u = lift(v)
        if not any(u):
            continue
        C = hmat(hermite_normal_form(M.row_join(Matrix(v))))
        pp[C] *= L
        B[u] -= 1
        w = tuple((L*x) % 1 for x in u)
        assert any(w)
        B[w] += 1
    counts = {}
    reps = {min(u,tuple((-x)%1 for x in u)) for u in B}
    for r in sorted(reps):
        neg = tuple((-x)%1 for x in r)
        if r == neg:
            assert B[r] == 0
            continue
        if B[r]+B[neg]:
            counts[r] = B[r]+B[neg]
        phase = [(y-B[neg]*x) % 1 for x,y in zip(r,phase)]
    return (hmat(M), tuple(sorted((C,p) for C,p in pp.items() if p != 1)),
            tuple(sorted(counts.items())), tuple(phase))


def dense(ns, A, pieces):
    counts, denom = {A: 1}, 1
    for L,v in pieces:
        q = order(v,ns)
        new = defaultdict(int)
        div, rem = divmod(L,q)
        for k in range(q):
            multiplicity = div+int(k<rem)
            if multiplicity:
                s = scale(k,v,ns)
                for x,p in counts.items():
                    new[add(x,s,ns)] += multiplicity*p
        denom *= L
        counts = new
    assert sum(counts.values()) == denom
    return tuple(F(counts.get(x,0),denom) for x in product(*(range(n) for n in ns)))


def unit(rng, q):
    while True:
        x = rng.randrange(1,8*q+2)
        if gcd(x,q) == 1:
            return x


def finite_laws():
    rng = Random(260411)
    cases = 0
    for ns in ((2,), (6,), (8,), (12,), (15,), (4,6), (6,6), (2,8), (2,3,4), (3,15)):
        sig2law, law2sig = {}, {}
        vector = lambda: tuple(rng.randrange(n) for n in ns)
        def check(A,pieces):
            S = signature(ns,A,pieces)
            P = dense(ns,A,pieces)
            assert sig2law.setdefault(S,P) == P
            assert law2sig.setdefault(P,S) == S
        for _ in range(65):
            A = vector()
            pieces = []
            for j in range(rng.randrange(6)):
                v = vector()
                q = order(v,ns)
                L = q*rng.randrange(1,8) if rng.random()<.3 else unit(rng,q)
                pieces.append((L,v))
            # Append a unit-length two-radix block; compare split form.
            v = vector()
            a, b = unit(rng,order(v,ns)), unit(rng,order(v,ns))
            one = pieces+[(a*b,v)]
            two = pieces+[(a,v),(b,scale(a,v,ns))]
            check(A,one)
            check(A,two)
            # Reverse all progressions with the exact stride compensation.
            A2 = A
            reflected = []
            for L,w in one:
                A2 = add(A2,scale(L-1,w,ns),ns)
                reflected.append((L,scale(-1,w,ns)))
            check(A2,reflected)
            # Change one full-period length and add a shift inside its uniform subgroup.
            for i,(L,w) in enumerate(one):
                q = order(w,ns)
                if q > 1 and L % q == 0:
                    alt = one[:]
                    alt[i] = (L+q,w)
                    check(add(A,scale(2,w,ns),ns),alt)
                    cases += 1
                    break
            cases += 3
    return cases


def exhaustive_single_factors():
    # Exhaust small joint starts and strides, including 2-torsion and mixed orders.
    checked = 0
    for ns in ((6,), (8,), (2,4), (2,6), (3,4)):
        domain = list(product(*(range(n) for n in ns)))
        sig2law, law2sig = {}, {}
        for A,v,L in product(domain,domain,range(1,13)):
            q = order(v,ns)
            if gcd(q,L) != 1 and L%q:
                continue
            S, P = signature(ns,A,[(L,v)]), dense(ns,A,[(L,v)])
            assert sig2law.setdefault(S,P) == P
            assert law2sig.setdefault(P,S) == S
            checked += 1
    return checked


def primitive_only_fails():
    # Order-six primitive absolute factors are all one, but the full law sees
    # nonprimitive characters. On v=1, L=5, 1-zeta^5 has the reflection phase.
    ns=(6,)
    assert signature(ns,(0,),[(5,(1,))]) == signature(ns,(4,),[(5,(5,))])
    assert signature(ns,(0,),[(5,(1,))]) != signature(ns,(0,),[(5,(5,))])


def huge_codes():
    a = 2**400*3**45*5**35
    b = 2**320*(5**70+2)*7**31
    ns = (a,b,(2**199+1)*(3**155+4),2**2500-3)
    A = (13,192,12345,135)
    v = (1,37,3,7)
    w = (17,11,5,1)
    qv,qw = order(v,ns),order(w,ns)
    L = 1+qv*(1<<968)
    U = 1+qv*(1<<466)
    full = [(qw*71,w)]
    s = signature(ns,A,full+[(L*U,v)])
    assert s == signature(ns,add(A,w,ns),[(qw*19,w),(L,v),(U,scale(L,v,ns))])
    s2 = signature(ns,add(A,scale(L*U-1,v,ns),ns),
                   full+[(L*U,scale(-1,v,ns))])
    assert s == s2
    assert s != signature(ns,A,full+[(L*U+qv,v)])
    assert sum(n.bit_length() for n in ns)>4000


if __name__ == "__main__":
    x = finite_laws()
    y = exhaustive_single_factors()
    primitive_only_fails()
    huge_codes()
    print("PASS: dense/compact laws, exhaustive one-factor laws, long encodings",x,y,1)
