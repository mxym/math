#!/usr/bin/env python3
"""Exact small divisor-transfer controls; geometric one-variable roots of unity."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def clean(D):
    return {x: v for x, v in D.items() if v}


def lin(*terms):
    D = defaultdict(int)
    for a, B in terms:
        for x, v in B.items():
            D[x] += a * v
    return clean(D)


def push(D, c, scale=1):
    R = defaultdict(int)
    for x, v in D.items():
        R[(c*x) % 1] += scale*v
    return clean(R)


def pull(D, c, scale=1):
    return {(x+j)/c: scale*v for x, v in D.items() for j in range(c) if v}


def restrict(D, S):
    return {x: v for x, v in D.items() if x in S}


def bound(E, c):
    L = len(E)
    if c-1 > L:
        return set()
    S, H, q = set(), set(E), c
    while True:
        H = {(x*c) % 1 for x in H}
        S.update(H)
        if q*(c-1) > L:
            break
        q *= c
    return S


def square(A, B):
    """Exact solve of a square matrix by elimination below each pivot."""
    n = len(A)
    M = [[F(a) for a in row] + [F(b)] for row, b in zip(A, B)]
    for j in range(n):
        i = next(i for i in range(j, n) if M[i][j])
        M[i], M[j] = M[j], M[i]
        for i in range(j+1, n):
            a = M[i][j] / M[j][j]
            if a:
                M[i][j:] = [u-a*v for u, v in zip(M[i][j:], M[j][j:])]
    x = [F(0)]*n
    for i in reversed(range(n)):
        x[i] = (M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1,n))) / M[i][i]
    return x


def independent_span(cols, B):
    """Sparse exact column reduction, used as an independent incidence test."""
    pivots = {}
    for C in cols + [B]:
        V = {x: F(v) for x, v in C.items() if v}
        while V:
            x = min(V)
            a = V[x]
            if x not in pivots:
                break
            V = lin((1, V), (-a, pivots[x]))
        if C is B:
            return not V
        if V:
            pivots[x] = {z: v/a for z, v in V.items()}
    raise AssertionError


def run():
    rng = Random(451231)
    atoms = sorted({F(i,j) for j in range(1,12) for i in range(j)})
    panels = combos = ok = rejected_projected = modular = fp_degree = stable = 0
    for c, tau, it in product((2,3,4,5,7),(1,2,3,7),range(3)):
        D = [clean({x:rng.randint(-2,2) for x in rng.sample(atoms,2+it)}) for j in range(2)]
        A = [lin((1,V),(-tau,pull(V,c))) for V in D]
        A.append({rng.choice(atoms):1})
        S = bound(set().union(*(set(Aj) for Aj in A)), c)
        assert all(set(V)<=S for V in D)
        X = sorted(S)
        inds = {x:i for i,x in enumerate(X)}
        M = [[0]*len(X) for x in X]
        for i,x in enumerate(X):
            M[i][i] -= tau*c
            y = (x*c)%1
            if y in S:
                M[inds[y]][i] += 1
        columns = [lin((1,{x:1}),(-tau,pull({x:1},c))) for x in X]
        for coef in ((0,0,0),(1,-2,0),(1,1,0),(2,0,1),(0,0,1),(0,1,-2)):
            rhs = lin(*zip(coef,A))
            v = restrict(push(rhs,c),S)
            R = clean(dict(zip(X,square(M,[v.get(x,0) for x in X]))))
            assert restrict(lin((1,push(R,c)),(-tau*c,R)),S) == v
            Y = lin((1,R),(-tau,pull(R,c)))
            isok = Y == rhs
            assert isok == independent_span(columns,rhs)
            if isok:
                assert all(e.denominator==1 for e in R.values())
                ok += 1
            else:
                rejected_projected += 1
            if not coef[-1]:
                assert R == lin(*zip(coef,D))
            # Power identities for weighted push also have the right scales
            # in the divisor-incidence abstraction before removing Frobenius.
            for a, s in ((1,1),(2,1),(3,2),(8,3)):
                R2 = push(pull(rhs,c,a), c, (a*c)**(s-1))
                assert R2 == lin(((a*c)**s,rhs))
                fp_degree += 1
            for q in (2,3,5,7,11):
                nonzero = clean({x:int(e)%q for x,e in rhs.items()})
                bad = clean({x:int(e)%q for x,e in
                             lin((1,nonzero),(-tau,pull(nonzero,c))).items()})
                assert bool(bad)==bool(nonzero)
                modular += 1
            combos += 1
        # The Krylov span already contains the rational inverse on each w_j.
        # Check independently via exact sparse column membership.
        rhs = restrict(push(A[0],c),S)
        trail = [rhs]
        for i in range(len(X)):
            trail.append(restrict(push(trail[-1],c),S))
        R = clean(dict(zip(X,square(M,[rhs.get(x,0) for x in X]))))
        assert independent_span(trail,R)
        stable += 1
        panels += 1
    print("Envelope panels / signed combinations / integral witnesses / projected-only false positives:",
          panels, combos, ok, rejected_projected)
    print("Prime saturation / scaled push-pull identities / Krylov inverse panels:",
          modular, fp_degree, stable)


if __name__ == "__main__":
    run()
